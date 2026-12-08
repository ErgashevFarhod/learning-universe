"""Apply the reviewed HTML/CSS screen changes to existing lessons."""

from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from learning.content.web_course import LESSONS
from learning.models import Content


SCREENS = {
    'html-document': {'element': ()},
    'html-text': {'anchor': ('code',)},
    'html-paths': {'folders': ()},
    'html-tables': {'borders': ()},
    'css-start': {'external': ('kind', 'code', 'slide_type', 'css')},
    'css-selectors': {'cascade': ()},
    'css-flexbox': {'wrap': ('code', 'slide_type', 'css', 'comparison_html', 'comparison_css')},
}


class Command(BaseCommand):
    help = "Sync only the seven HTML/CSS screens revised on 2026-11-10."

    @transaction.atomic
    def handle(self, *args, **options):
        pending = []
        for lesson in LESSONS:
            slug = lesson['slug']
            if slug not in SCREENS:
                continue
            item = Content.objects.select_for_update().filter(
                slug=slug, subject__slug=lesson['subject'], kind='lesson',
            ).first()
            if item is None:
                raise CommandError(f'Install {slug} before updating its slides.')
            sources = {block['key']: block for block in lesson['blocks']}
            for key, fields in SCREENS[slug].items():
                block = item.blocks.filter(key=key).first()
                if block is None and slug == 'html-text' and key == 'anchor':
                    block = Content.objects.filter(slug='html-links', subject__slug='html', kind='lesson').first()
                    block = block.blocks.filter(key=key).first() if block else None
                if block is None:
                    raise CommandError(f'Missing screen {slug}:{key}.')
                source = sources[key]
                translations = {entry.language: entry for entry in block.translations.all()}
                if not {'ru', 'uz'}.issubset(translations):
                    raise CommandError(f'Missing translation for {slug}:{key}.')
                pending.append((block, translations, source, fields))

        folder = settings.BASE_DIR / 'local-backups'
        folder.mkdir(exist_ok=True)
        try:
            with (folder / 'web-teaching-examples-2026-11-10.json').open('x', encoding='utf-8') as backup:
                records = [record for block, translations, _, _ in pending for record in (block, *translations.values())]
                serializers.serialize('json', records, stream=backup, ensure_ascii=False, indent=2)
        except FileExistsError:
            pass

        for block, translations, source, fields in pending:
            changed = []
            config = dict(block.config)
            for field in fields:
                if field in ('kind', 'code'):
                    if getattr(block, field) != source[field]:
                        setattr(block, field, source[field])
                        changed.append(field)
                else:
                    config[field] = source['config'][field]
            if config != block.config:
                block.config = config
                changed.append('config')
            if changed:
                block.full_clean()
                block.save(update_fields=changed)
            for language, entry in translations.items():
                if entry.text != source[language]:
                    entry.text = source[language]
                    entry.save(update_fields=['text'])
        self.stdout.write(self.style.SUCCESS(f'Synced {len(pending)} reviewed screens.'))
