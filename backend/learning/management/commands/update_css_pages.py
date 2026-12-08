"""Install the 2026-11-25 CSS change (owner): every example as a full page, new lines green, CSS 02 specificity screen.

Existing screens keep their IDs: only code/config (and texts of changed screens) are updated, new screens are
created, positions follow the source. Idempotent; a one-time JSON backup is written first.
"""
from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand
from django.db import transaction

from learning.content.web_course import LESSONS
from learning.models import BlockTranslation, Content, LessonBlock

FIELDS = ('kind', 'code', 'config', 'visualization', 'correct_answer')


class Command(BaseCommand):
    help = 'CSS lessons 01–10: full-page examples with green new lines; CSS 02 specificity screen.'

    @transaction.atomic
    def handle(self, *args, **options):
        sources = [lesson for lesson in LESSONS if lesson['subject'] == 'css']
        items = {c.slug: c for c in Content.objects.select_for_update().filter(slug__in=[s['slug'] for s in sources])}
        self.backup(items.values())
        changed = 0
        for source in sources:
            item = items[source['slug']]
            existing = {b.key: b for b in item.blocks.all()}
            for data in source['blocks']:
                changed += self.sync(item, existing.get(data['key']), data)
            self.compact(item, [b['key'] for b in source['blocks']])
        self.stdout.write(self.style.SUCCESS(f'CSS pages: {changed} records changed.'))

    def sync(self, item, block, data):
        values = {f: data[f] for f in FIELDS}
        if block is None:
            block = LessonBlock(content=item, key=data['key'], position=item.blocks.count() + 1000, **values)
            block.full_clean()
            block.save()
            for lang in ('ru', 'uz'):
                BlockTranslation.objects.create(block=block, language=lang, text=data[lang], hint=data.get('hint_' + lang, ''))
            return 1
        changed = 0
        if any(getattr(block, f) != v for f, v in values.items()):
            for f, v in values.items():
                setattr(block, f, v)
            block.full_clean()
            block.save(update_fields=list(FIELDS))
            changed += 1
        for tr in block.translations.all():
            if tr.text != data[tr.language]:
                tr.text = data[tr.language]
                tr.save(update_fields=['text'])
                changed += 1
        return changed

    def compact(self, item, order):
        blocks = sorted(item.blocks.all(), key=lambda b: (order.index(b.key) if b.key in order else len(order), b.position))
        for block in blocks:
            block.position += 1000
            block.save(update_fields=['position'])
        for number, block in enumerate(blocks, 1):
            block.position = number
            block.save(update_fields=['position'])

    def backup(self, items):
        folder = settings.BASE_DIR / 'local-backups'
        folder.mkdir(exist_ok=True)
        records = []
        for item in items:
            records.extend([item, *item.translations.all()])
            for block in item.blocks.all():
                records.extend([block, *block.translations.all()])
        try:
            with (folder / 'css-before-2026-11-25-full-pages.json').open('x', encoding='utf-8') as out:
                serializers.serialize('json', records, ensure_ascii=False, indent=2, stream=out)
        except FileExistsError:
            pass
