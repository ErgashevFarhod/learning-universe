"""Apply the first HTML lesson revision to an existing installation."""

from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from learning.content.web_lessons import HTML
from learning.models import BlockTranslation, Content, LessonBlock


class Command(BaseCommand):
    help = "Update the HTML 01 setup walkthrough and add the encoding and Live Server screens."

    @transaction.atomic
    def handle(self, *args, **options):
        lesson = Content.objects.select_for_update().filter(
            slug=HTML['slug'], subject__slug='html', kind='lesson',
        ).first()
        if lesson is None:
            raise CommandError('Install HTML 01 with seed_web_lessons --lesson 1 first.')

        source = {block['key']: block for block in HTML['blocks']}
        blocks = {block.key: block for block in lesson.blocks.all()}
        additions = ('encoding', 'live-server')
        present = blocks.keys() & set(additions)
        if present == set(additions):
            self.stdout.write('Preserved the revised HTML 01.')
            return

        text_keys = ('file', 'skeleton', 'build', 'summary')
        if present or not set((*text_keys, 'head-body')).issubset(blocks):
            raise CommandError('HTML 01 has an unexpected screen layout. Review it before applying this update.')

        self.save_backup(lesson, blocks)
        for translation in lesson.translations.all():
            translation.prerequisites = HTML[translation.language]['prerequisites']
            translation.save(update_fields=['prerequisites'])
        for key in text_keys:
            for translation in blocks[key].translations.all():
                translation.text = source[key][translation.language]
                translation.save(update_fields=['text'])
        for key in ('skeleton', 'head-body'):
            block = blocks[key]
            block.code = source[key]['code']
            block.full_clean()
            block.save(update_fields=['code'])

        anchor = blocks['skeleton'].position
        for block in lesson.blocks.filter(position__gt=anchor).order_by('-position'):
            block.position += len(additions)
            block.save(update_fields=['position'])
        for position, key in enumerate(additions, anchor + 1):
            data = source[key]
            block = LessonBlock(content=lesson, key=key, position=position, **{
                field: data[field]
                for field in ('kind', 'code', 'visualization', 'correct_answer', 'config')
            })
            block.full_clean()
            block.save()
            for language in ('ru', 'uz'):
                BlockTranslation.objects.create(
                    block=block, language=language, text=data[language], hint=data['hint_' + language],
                )
        self.stdout.write(self.style.SUCCESS('Updated HTML 01 with two new RU/UZ screens.'))

    def save_backup(self, lesson, blocks):
        folder = settings.BASE_DIR / 'local-backups'
        folder.mkdir(exist_ok=True)
        path = folder / 'html-01-before-vscode-walkthrough.json'
        records = [*lesson.translations.all(), *blocks.values()]
        records.extend(BlockTranslation.objects.filter(block__content=lesson))
        try:
            with path.open('x', encoding='utf-8') as backup:
                serializers.serialize('json', records, stream=backup, ensure_ascii=False, indent=2)
        except FileExistsError:
            pass
