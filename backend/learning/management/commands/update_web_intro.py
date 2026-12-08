"""Replace the screens of the public HTML00 orientation (owner 2026-12-05: 13 short screens)."""
from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from learning.content.web_intro import LESSON
from learning.models import BlockTranslation, Content, LessonBlock

LANGUAGES = ('ru', 'uz')


class Command(BaseCommand):
    help = 'Rebuild the HTML00 orientation screens from content/web_intro.py. Other lessons are untouched.'

    @transaction.atomic
    def handle(self, *args, **options):
        item = Content.objects.select_for_update().get(slug=LESSON['slug'])
        installed = list(item.blocks.order_by('position'))
        current = [(b.key, b.config, b.code, {t.language: t.text for t in b.translations.all()}) for b in installed]
        wanted = [(d['key'], d['config'], d['code'], {lang: d[lang] for lang in LANGUAGES}) for d in LESSON['blocks']]
        if current == wanted:
            self.stdout.write('HTML00 already current.')
            return
        self.backup(item, installed)
        item.blocks.all().delete()
        for position, data in enumerate(LESSON['blocks'], 1):
            block = LessonBlock(content=item, position=position, **{
                field: data[field] for field in ('key', 'kind', 'code', 'config', 'visualization', 'correct_answer')
            })
            block.full_clean()
            block.save()
            for lang in LANGUAGES:
                BlockTranslation.objects.create(block=block, language=lang, text=data[lang])
        for translation in item.translations.all():
            fields = LESSON[translation.language]
            for key, value in fields.items():
                setattr(translation, key, value)
            translation.save(update_fields=list(fields))
        self.stdout.write(self.style.SUCCESS(f'HTML00: {len(LESSON["blocks"])} screens RU/UZ.'))

    def backup(self, item, blocks):
        folder = settings.BASE_DIR / 'local-backups'
        folder.mkdir(exist_ok=True)
        records = [item, *item.translations.all()]
        for block in blocks:
            records.extend([block, *block.translations.all()])
        name = f'before-html00-{timezone.now():%Y%m%d-%H%M%S}.json'
        with (folder / name).open('x', encoding='utf-8') as out:
            serializers.serialize('json', records, stream=out, ensure_ascii=False, indent=2)
