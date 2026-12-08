"""Install Django lesson 02 rewritten 2026-11-15 (notes format, by UZ deck it1-02).

Usage: manage.py update_django_lesson02
- replaces screens and texts of django-02-project-app (JSON backup first);
- creates/refreshes django-practice-02: «Практика» (session 1, task-NN) and «Практикум» (session 2, work-NN);
- replaces the homework of django-lesson-02-tasks and its teacher solution (commands + files).
Source: learning/content/django/lesson02_v2.py. Idempotent.
"""
from django.core.management.base import BaseCommand
from django.db import transaction

from learning.content.django import lesson02_v2 as L
from learning.management.commands.update_django_lesson01 import Command as Lesson01, add_block
from learning.models import Content, ContentTranslation, TeacherTaskSolution


def install_practice(practice, lesson, tasks, number, info):
    for lang, label in (('ru', 'Практика'), ('uz', 'Amaliyot')):
        title = info[lang]['title'].split(' · ', 1)[1]
        summary = ('Занятие 1 — задачи вместе с учителем. Занятие 2 — практикум: то же самое сами в новом проекте.' if lang == 'ru'
                   else '1-mashg‘ulot — o‘qituvchi bilan birga masalalar. 2-mashg‘ulot — praktikum: xuddi shuni yangi loyihada mustaqil.')
        ContentTranslation.objects.update_or_create(content=practice, language=lang, defaults=dict(
            title=f'{number:02} · {label}. {title}', summary=summary, prerequisites='', objectives=summary))
    practice.blocks.all().delete()
    position, counters = 0, {'task': 0, 'work': 0}
    for d in tasks:
        prefix = 'work' if d['workshop'] else 'task'
        counters[prefix] += 1
        key = f'{prefix}-{counters[prefix]:02}'
        position += 1
        add_block(practice, position, key + '-instructions', 'theory',
                  {'ru': d['ru'] + '\n' + '\n'.join(d['ru_steps']), 'uz': d['uz'] + '\n' + '\n'.join(d['uz_steps'])},
                  hints={'ru': d['check_ru'], 'uz': d['check_uz']})
        for n, (label, code) in enumerate(d['files'], 1):
            position += 1
            add_block(practice, position, key + '-solution' + (f'-{n}' if n > 1 else ''), 'code',
                      {'ru': 'Решение', 'uz': 'Yechim'}, code, {'file': label})
    practice.related.set([lesson])


class Command(BaseCommand):
    help = 'Install the owner-style Django lesson 02 with practice, workshop and homework.'

    @transaction.atomic
    def handle(self, *args, **options):
        lesson = Content.objects.get(slug=L.SLUG)
        homework = Content.objects.get(slug=L.HOMEWORK_SLUG)
        for item in (lesson, homework):
            Lesson01.backup(self, item)

        lesson.blocks.all().delete()
        for position, d in enumerate(L.BLOCKS, 1):
            add_block(lesson, position, d['key'], d['kind'], {'ru': d['ru'], 'uz': d['uz']}, d['code'], d['config'],
                      {'ru': d['hint_ru'], 'uz': d['hint_uz']}, visualization='', correct_answer=d['correct_answer'])
        for tr in lesson.translations.all():
            for field, value in L.INFO[tr.language].items():
                setattr(tr, field, value)
            tr.save()
        self.stdout.write(f'{L.SLUG}: {len(L.BLOCKS)} screens')

        practice, _ = Content.objects.get_or_create(slug=L.PRACTICE_SLUG, defaults=dict(
            subject=lesson.subject, kind='exercise', position=2, published=True))
        install_practice(practice, lesson, L.PRACTICE + L.WORKSHOP, 2, L.INFO)
        self.stdout.write(f'{L.PRACTICE_SLUG}: {len(L.PRACTICE)} tasks + {len(L.WORKSHOP)} workshop tasks')

        H = L.HOMEWORK
        for lang in ('ru', 'uz'):
            tr = homework.translations.get(language=lang)
            tr.title, tr.summary = H['title_' + lang], H['summary_' + lang]
            tr.save()
        homework.blocks.exclude(key='task-01-instructions').delete()
        block = homework.blocks.get(key='task-01-instructions')
        block.config = {'file': 'Терминал'}
        block.full_clean()
        block.save()
        for tr in block.translations.all():
            tr.text, tr.hint = H[tr.language], ''
            tr.save()
        solution, _ = TeacherTaskSolution.objects.get_or_create(content=homework, task_key='task-01')
        solution.code = H['solution']
        solution.files = [{'name': name, 'code': code} for name, code in H['files']]
        solution.full_clean()
        solution.save()
        self.stdout.write(self.style.SUCCESS(f'{L.HOMEWORK_SLUG}: homework and teacher solution replaced'))
