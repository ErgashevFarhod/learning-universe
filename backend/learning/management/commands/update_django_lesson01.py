"""Install Django lesson 01 rewritten 2026-11-14 (notes format, uv, two ways).

Usage: manage.py update_django_lesson01
- replaces screens and texts of django-01-request (JSON backup first);
- creates/refreshes the practice collection django-practice-01 (Практика tab);
- replaces the homework of django-lesson-01-tasks and its teacher solution.
Source: learning/content/django/lesson01_v2.py. Idempotent.
"""
from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand
from django.db import transaction

from learning.content.django.lesson01_v2 import BLOCKS, HOMEWORK, INFO, PRACTICE, SLUG
from learning.models import BlockTranslation, Content, ContentTranslation, LessonBlock, TeacherTaskSolution


def add_block(item, position, key, kind, texts, code='', config=None, hints=None, **fields):
    block = LessonBlock(content=item, position=position, key=key, kind=kind, code=code, config=config or {}, **fields)
    block.full_clean()
    block.save()
    for lang in ('ru', 'uz'):
        BlockTranslation.objects.create(block=block, language=lang, text=texts[lang], hint=(hints or {}).get(lang, ''))


class Command(BaseCommand):
    help = 'Install the owner-style Django lesson 01 with practice and homework.'

    @transaction.atomic
    def handle(self, *args, **options):
        lesson = Content.objects.get(slug=SLUG)
        homework = Content.objects.get(slug='django-lesson-01-tasks')
        for item in (lesson, homework):
            self.backup(item)

        lesson.blocks.all().delete()
        for position, d in enumerate(BLOCKS, 1):
            add_block(lesson, position, d['key'], d['kind'], {'ru': d['ru'], 'uz': d['uz']}, d['code'], d['config'],
                      {'ru': d['hint_ru'], 'uz': d['hint_uz']}, visualization='', correct_answer=d['correct_answer'])
        for tr in lesson.translations.all():
            for field, value in INFO[tr.language].items():
                setattr(tr, field, value)
            tr.save()
        self.stdout.write(f'{SLUG}: {len(BLOCKS)} screens')

        practice, _ = Content.objects.get_or_create(slug='django-practice-01', defaults=dict(
            subject=lesson.subject, kind='exercise', position=1, published=True))
        for lang, label in (('ru', 'Практика'), ('uz', 'Amaliyot')):
            title = INFO[lang]['title'].split(' · ', 1)[1]
            summary = ('Выполните задачи на своём компьютере и сверьтесь с проверкой.' if lang == 'ru'
                       else 'Masalalarni o‘z kompyuteringizda bajaring va tekshiruv bilan solishtiring.')
            ContentTranslation.objects.update_or_create(content=practice, language=lang, defaults=dict(
                title=f'01 · {label}. {title}', summary=summary, prerequisites='', objectives=summary))
        practice.blocks.all().delete()
        for n, d in enumerate(PRACTICE, 1):
            key = f'task-{n:02}'
            add_block(practice, n * 2 - 1, key + '-instructions', 'theory',
                      {'ru': d['ru'] + '\n' + '\n'.join(d['ru_steps']), 'uz': d['uz'] + '\n' + '\n'.join(d['uz_steps'])},
                      hints={'ru': d['check_ru'], 'uz': d['check_uz']})
            add_block(practice, n * 2, key + '-solution', 'code', {'ru': 'Решение', 'uz': 'Yechim'}, d['code'],
                      {'file': 'config/settings.py' if n == 3 else 'Терминал'})
        practice.related.set([lesson])
        self.stdout.write(f'django-practice-01: {len(PRACTICE)} tasks')

        for lang in ('ru', 'uz'):
            tr = homework.translations.get(language=lang)
            tr.title, tr.summary = HOMEWORK['title_' + lang], HOMEWORK['summary_' + lang]
            tr.save()
        block = homework.blocks.get(key='task-01-instructions')
        block.config = {'file': 'Терминал'}
        block.full_clean()
        block.save()
        for tr in block.translations.all():
            tr.text = HOMEWORK[tr.language]
            tr.save()
        solution = TeacherTaskSolution.objects.get(content=homework, task_key='task-01')
        solution.code, solution.files = HOMEWORK['solution'], []
        solution.full_clean()
        solution.save()
        self.stdout.write(self.style.SUCCESS('django-lesson-01-tasks: homework and teacher solution replaced'))

    def backup(self, item):
        folder = settings.BASE_DIR / 'local-backups'
        folder.mkdir(exist_ok=True)
        records = [item, *item.translations.all()]
        for block in item.blocks.all():
            records.extend([block, *block.translations.all()])
        records.extend(TeacherTaskSolution.objects.filter(content=item))
        try:
            with (folder / f'{item.slug}-before-rewrite.json').open('x', encoding='utf-8') as out:
                serializers.serialize('json', records, ensure_ascii=False, indent=2, stream=out)
        except FileExistsError:
            pass
