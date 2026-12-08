"""Replace one rewritten CSS lesson (07–16) with its current source.

Usage: manage.py update_css_lesson --lesson 9
Used for the 2026-11-14 rewrite in the owner's style. Writes a one-time JSON
backup of the lesson first, then replaces its screens and RU/UZ lesson texts.
Other lessons, tasks and references are untouched.
"""
from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from learning.content.web_course import LESSONS
from learning.models import BlockTranslation, Content, LessonBlock


class Command(BaseCommand):
    help = 'Install the rewritten source of one CSS lesson (7–16).'

    def add_arguments(self, parser):
        parser.add_argument('--lesson', type=int, required=True)

    @transaction.atomic
    def handle(self, *args, lesson, **options):
        source = next((x for x in LESSONS if x['position'] == lesson and x['subject'] == 'css'), None)
        if source is None:
            raise CommandError('Lesson must be a CSS lesson 7–16.')
        item = Content.objects.select_for_update().get(slug=source['slug'])
        current = [(b.key, b.code, b.config, {t.language: t.text for t in b.translations.all()}) for b in item.blocks.all()]
        wanted = [(d['key'], d['code'], d['config'], {'ru': d['ru'], 'uz': d['uz']}) for d in source['blocks']]
        if current == wanted:
            self.stdout.write(f'{item.slug} already current.')
            return
        self.backup(item)
        item.blocks.all().delete()
        for position, data in enumerate(source['blocks'], 1):
            block = LessonBlock(content=item, position=position, key=data['key'], kind=data['kind'], code=data['code'],
                                config=data['config'], visualization=data['visualization'], correct_answer=data['correct_answer'])
            block.full_clean()
            block.save()
            for lang in ('ru', 'uz'):
                BlockTranslation.objects.create(block=block, language=lang, text=data[lang], hint=data.get('hint_' + lang, ''))
        for tr in item.translations.all():
            for field, value in source[tr.language].items():
                setattr(tr, field, value)
            tr.save()
        self.stdout.write(self.style.SUCCESS(f'{item.slug}: {len(source["blocks"])} screens installed (RU/UZ).'))

    def backup(self, item):
        folder = settings.BASE_DIR / 'local-backups'
        folder.mkdir(exist_ok=True)
        records = [item, *item.translations.all()]
        for block in item.blocks.all():
            records.extend([block, *block.translations.all()])
        try:
            with (folder / f'{item.slug}-before-rewrite.json').open('x', encoding='utf-8') as out:
                serializers.serialize('json', records, ensure_ascii=False, indent=2, stream=out)
        except FileExistsError:
            pass
