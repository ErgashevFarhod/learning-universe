"""Install the 2026-11-20 rework of the HTML form lessons (owner's RU slides «Урок 6. Формы»).

HTML 05: list of input types (two screens after the type lab), first screen in the login-form style.
HTML 06: checkbox/radio and textarea in the login-form style, textarea attributes as a list,
simpler select value; upload: enctype = «packing in parts», hidden = {% csrf_token %}; fieldset screen and the readonly/disabled count question removed.
Practice html-task-form-choices 1–2 without fieldset; all form tasks in the login-form style (html_form_tasks.py), no hidden field. Homework task 3 (registration form)
is installed with `update_html_homework --lesson 6`. Idempotent; a one-time JSON backup is written.
"""
from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand
from django.db import transaction

from learning.content.html_reference import ENTRIES as REFERENCE_ENTRIES
from learning.content.web.html_practice import PRACTICE
from learning.content.web.html_revision import HTML_LESSONS
from learning.models import BlockTranslation, Content, LessonBlock

LANGUAGES = ('ru', 'uz')
SYNCED = {
    'html-forms': ('journey', 'input-types', 'input-types-more'),
    'html-form-choices': ('choices', 'select', 'textarea', 'upload'),
}
REMOVED = {'html-form-choices': ('group', 'successful-fields')}
from learning.content.web.html_form_tasks import PRACTICE_FORMS  # noqa: E402
PRACTICE_TASKS = {('html-task-form-choices', 1), ('html-task-form-choices', 2), *PRACTICE_FORMS}


class Command(BaseCommand):
    help = 'Rework HTML 05/06 form screens and lesson 06 practice tasks 1–2.'

    @transaction.atomic
    def handle(self, *args, **options):
        slugs = (*SYNCED, *{slug for slug, _ in PRACTICE_TASKS})
        items = {c.slug: c for c in Content.objects.select_for_update().filter(slug__in=slugs)}
        self.backup(items.values())
        changed = 0
        sources = {lesson['slug']: lesson for lesson in HTML_LESSONS}
        for slug, keys in REMOVED.items():
            deleted, _ = LessonBlock.objects.filter(content=items[slug], key__in=keys).delete()
            changed += deleted
        for slug, keys in SYNCED.items():
            item, source = items[slug], sources[slug]
            order = [b['key'] for b in source['blocks']]
            for data in source['blocks']:
                if data['key'] in keys:
                    changed += self.sync(item, data, order)
            self.compact(item, order)
        for slug, number in sorted(PRACTICE_TASKS):
            changed += self.practice(items[slug], slug, number)
        changed += self.reference()
        self.stdout.write(self.style.SUCCESS(f'HTML forms: {changed} records changed.'))

    def sync(self, item, data, order):
        block = item.blocks.filter(key=data['key']).first()
        fields = {'kind': data['kind'], 'code': data.get('code', ''), 'config': data.get('config', {}),
                  'visualization': data.get('visualization', ''), 'correct_answer': data.get('correct_answer', '')}
        changed = 0
        if block is None:
            block = LessonBlock(content=item, key=data['key'], position=item.blocks.count() + 100, **fields)
            block.full_clean()
            block.save()
            changed += 1
        elif any(getattr(block, k) != v for k, v in fields.items()):
            for k, v in fields.items():
                setattr(block, k, v)
            block.full_clean()
            block.save(update_fields=list(fields))
            changed += 1
        for lang in LANGUAGES:
            tr, created = BlockTranslation.objects.get_or_create(block=block, language=lang, defaults={'text': data[lang]})
            if not created and tr.text != data[lang]:
                tr.text = data[lang]
                tr.save(update_fields=['text'])
                changed += 1
            changed += created
        return changed

    def compact(self, item, order):
        """Positions follow the source order; installed screens missing from the source keep their relative place at the end."""
        blocks = sorted(item.blocks.all(), key=lambda b: (order.index(b.key) if b.key in order else len(order), b.position))
        for block in blocks:
            block.position += 1000
            block.save(update_fields=['position'])
        for number, block in enumerate(blocks, 1):
            block.position = number
            block.save(update_fields=['position'])

    def practice(self, item, slug, number):
        changed = 0
        data, prefix = dict(PRACTICE)[slug][number - 1], f'task-{number:02}'
        target = item.blocks.get(key=prefix + '-target')
        if target.code != data['html']:
            target.code = data['html']
            target.full_clean()
            target.save(update_fields=['code'])
            changed += 1
        for block, texts in ((target, {'ru': data['ru'], 'uz': data['uz']}),
                             (item.blocks.get(key=prefix + '-instructions'),
                              {'ru': '\n'.join(data['ru_steps']), 'uz': '\n'.join(data['uz_steps'])})):
            for tr in block.translations.all():
                if tr.text != texts[tr.language]:
                    tr.text = texts[tr.language]
                    tr.save(update_fields=['text'])
                    changed += 1
        return changed

    def reference(self):
        """Reference entry form-upload without the hidden field."""
        key, title, ru, uz, code, note_ru, note_uz = next(e for e in REFERENCE_ENTRIES if e[0] == 'form-upload')
        block = LessonBlock.objects.get(content__slug='html-reference', key=key)
        changed = 0
        if block.code != code:
            block.code = code
            block.full_clean()
            block.save(update_fields=['code'])
            changed += 1
        for tr in block.translations.all():
            text, hint = (title + '\n' + (ru if tr.language == 'ru' else uz)), (note_ru if tr.language == 'ru' else note_uz)
            if tr.text != text or tr.hint != hint:
                tr.text, tr.hint = text, hint
                tr.save(update_fields=['text', 'hint'])
                changed += 1
        return changed

    def backup(self, items):
        folder = settings.BASE_DIR / 'local-backups'
        folder.mkdir(exist_ok=True)
        records = []
        for item in items:
            records.extend([item, *item.translations.all()])
            for block in item.blocks.all():
                records.extend([block, *block.translations.all()])
        try:
            with (folder / 'html-forms-before-2026-11-20-rework.json').open('x', encoding='utf-8') as out:
                serializers.serialize('json', records, ensure_ascii=False, indent=2, stream=out)
        except FileExistsError:
            pass
