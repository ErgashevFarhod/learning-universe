"""Replace Python homework tasks 1–5 (old copies of in-lesson exercises) with the new ones.

Source: learning/content/python_tasks/homework.py via COLLECTIONS. Only blocks
task-01…task-05 (instructions + starter) and their private TeacherTaskSolution
records change; tasks 6–7, other content and access rules are untouched.
A one-time JSON backup of every changed collection is written first.
"""
from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand
from django.db import transaction

from learning.content.python_tasks import COLLECTIONS, task_blocks
from learning.models import BlockTranslation, Content, ContentTranslation, TeacherTaskSolution

KEYS = {f'task-{n:02}' for n in range(1, 6)}


class Command(BaseCommand):
    help = 'Install the new Python homework tasks 1–5 in every lesson collection.'

    @transaction.atomic
    def handle(self, *args, **options):
        changed = 0
        for source in COLLECTIONS:
            item = Content.objects.filter(slug=source['slug']).first()
            if item is None:
                continue
            wanted = {b['key']: b for b in task_blocks(source) if b['key'].rsplit('-', 1)[0] in KEYS}
            blocks = {b.key: b for b in item.blocks.filter(key__in=wanted)}
            solutions = {s.task_key: s for s in TeacherTaskSolution.objects.filter(content=item, task_key__in=KEYS)}
            tasks = {t['key']: t for t in source['tasks'] if t['key'] in KEYS}
            stale = any(blocks[k].code != d['code'] or blocks[k].config != d['config'] or
                        any(t.text != d[t.language] for t in blocks[k].translations.all()) for k, d in wanted.items()) or \
                any(solutions[k].code != t['solution'] for k, t in tasks.items())
            if not stale:
                continue
            self.backup(item, solutions.values())
            for key, data in wanted.items():
                block = blocks[key]
                block.code, block.config = data['code'], data['config']
                block.full_clean()
                block.save(update_fields=['code', 'config'])
                for tr in block.translations.all():
                    tr.text = data[tr.language]
                    tr.save(update_fields=['text'])
            for key, task in tasks.items():
                solution = solutions[key]
                solution.code, solution.files = task['solution'], task['solution_files']
                solution.full_clean()
                solution.save()
            for tr in ContentTranslation.objects.filter(content=item):
                tr.summary = ('7 задач: пять на закрепление темы урока и две на применение. Запуск помогает себя проверить.'
                              if tr.language == 'ru' else
                              '7 ta masala: beshtasi dars mavzusini mustahkamlash, ikkitasi qo‘llash uchun. Ishga tushirish o‘zingizni tekshirishga yordam beradi.')
                tr.save(update_fields=['summary'])
            changed += 1
        self.stdout.write(self.style.SUCCESS(f'Python homework updated in {changed} collections (tasks 1–5).'))

    def backup(self, item, solutions):
        folder = settings.BASE_DIR / 'local-backups'
        folder.mkdir(exist_ok=True)
        records = [item, *item.translations.all(), *solutions]
        for block in item.blocks.all():
            records.extend([block, *block.translations.all()])
        try:
            with (folder / f'{item.slug}-before-homework.json').open('x', encoding='utf-8') as out:
                serializers.serialize('json', records, ensure_ascii=False, indent=2, stream=out)
        except FileExistsError:
            pass
