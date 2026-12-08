"""Remove small details the owner dropped from HTML/CSS (backend course, not frontend).

2026-11-16: special characters (&lt; &gt; &copy;), table scope, background-attachment,
text-indent, text-transform, :active. HTML tables use border="1" instead of CSS.
sub/sup, u and ol start STAY in their own lessons (HTML 02/03) and tasks, but later
lessons don't use them. Syncs edited reference entries, practice html-task-table
and lesson 04 prerequisites. Idempotent; a JSON backup of removed blocks is written.
CSS lessons: update_css_lesson --lesson 9/10/12; homework: update_html_homework.
"""
from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand
from django.db import transaction

from learning.content.css_reference import ENTRIES as CSS_ENTRIES
from learning.content.html_reference import ENTRIES as HTML_ENTRIES
from learning.content.web.html_practice import PRACTICE
from learning.content.web.html_revision import HTML_LESSONS
from learning.models import Content

SYNCED = {
    'html-reference': {k: (c, {}, t, r, u, a, b) for k, t, r, u, c, a, b in HTML_ENTRIES
                       if k in ('text-format', 'text-small', 'links-lists', 'links-ul', 'links-ol', 'links-li') or k.startswith('table-')},
    'css-reference': {e['key']: (e['html'], {'css': e['css']}, e['title'], e['ru'], e['uz'], e['note_ru'], e['note_uz'])
                      for e in CSS_ENTRIES if e['key'] in ('text-decoration', 'states-hover')},
}

REMOVED = {
    'html-paths': ('entities', 'small'),
    'html-tables': ('scope',),
    'html-reference': ('text-entities',),
}


class Command(BaseCommand):
    help = 'Delete HTML/CSS screens and reference entries the owner removed; close position gaps.'

    @transaction.atomic
    def handle(self, *args, **options):
        removed = 0
        folder = settings.BASE_DIR / 'local-backups'
        folder.mkdir(exist_ok=True)
        for slug, keys in REMOVED.items():
            item = Content.objects.select_for_update().get(slug=slug)
            blocks = list(item.blocks.filter(key__in=keys))
            if not blocks:
                continue
            records = [x for b in blocks for x in (b, *b.translations.all())]
            with (folder / f'{slug}-removed-{"-".join(b.key for b in blocks)}.json').open('w', encoding='utf-8') as out:
                serializers.serialize('json', records, ensure_ascii=False, indent=2, stream=out)
            for b in blocks:
                b.delete()
                removed += 1
            for position, b in enumerate(item.blocks.order_by('position'), 1):
                if b.position != position:
                    b.position = position
                    b.save(update_fields=['position'])
        synced = 0
        for slug, entries in SYNCED.items():
            item = Content.objects.select_for_update().get(slug=slug)
            for key, (code, config, title, ru, uz, note_ru, note_uz) in entries.items():
                block = item.blocks.get(key=key)
                if (block.code, block.config) != (code, config):
                    block.code, block.config = code, config
                    block.full_clean()
                    block.save(update_fields=['code', 'config'])
                    synced += 1
                for tr in block.translations.all():
                    text, hint = (title + '\n' + ru, note_ru) if tr.language == 'ru' else (title + '\n' + uz, note_uz)
                    if (tr.text, tr.hint) != (text, hint):
                        tr.text, tr.hint = text, hint
                        tr.save(update_fields=['text', 'hint'])
                        synced += 1
        item = Content.objects.select_for_update().get(slug='html-task-table')
        for number, data in enumerate(dict(PRACTICE)['html-task-table'], 1):
            block = item.blocks.get(key=f'task-{number:02}-target')
            config = {'css': data['css']} if data['css'] else {}
            if (block.code, block.config) != (data['html'], config):
                block.code, block.config = data['html'], config
                block.full_clean()
                block.save(update_fields=['code', 'config'])
                synced += 1
            steps = {'ru': '\n'.join(data['ru_steps']), 'uz': '\n'.join(data['uz_steps'])}
            for tr in item.blocks.get(key=f'task-{number:02}-instructions').translations.all():
                if tr.text != steps[tr.language]:
                    tr.text = steps[tr.language]
                    tr.save(update_fields=['text'])
                    synced += 1
        source = next(x for x in HTML_LESSONS if x['slug'] == 'html-tables')
        for tr in Content.objects.get(slug='html-tables').translations.all():
            if tr.prerequisites != source[tr.language]['prerequisites']:
                tr.prerequisites = source[tr.language]['prerequisites']
                tr.save(update_fields=['prerequisites'])
                synced += 1
        self.stdout.write(self.style.SUCCESS(f'Removed {removed} blocks, synced {synced} records.'))
