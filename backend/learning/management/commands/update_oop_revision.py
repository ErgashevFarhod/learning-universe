"""OOP revision 2026-11-14 for lessons 01–05: lesson texts/visuals, class practice, new homework.

Usage: manage.py update_oop_revision --lesson 2   (or without --lesson: all ready lessons)
Idempotent. Writes a JSON backup of the lesson and its homework first.
Run AFTER the old installers (update_oop_intro, update_oop_methods, update_oop_remaining, group_oop_tasks).
"""
import importlib
import json
from datetime import datetime
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import transaction
from learning.models import Content, ContentTranslation, LessonBlock, BlockTranslation, Subject, TeacherTaskSolution
from learning.content.oop.revision_common import collection_blocks

MODULES = {1: 'lesson01_revision', 2: 'lesson02_revision', 3: 'lesson03_revision', 4: 'lesson04_revision', 5: 'lesson05_revision'}


def dump(item):
    return {'slug': item.slug, 'translations': list(item.translations.values('language', 'title', 'summary')),
            'blocks': [dict(key=b.key, kind=b.kind, position=b.position, code=b.code, config=b.config,
                            correct_answer=b.correct_answer, visualization=b.visualization,
                            translations=list(b.translations.values('language', 'text', 'hint'))) for b in item.blocks.all()],
            'solutions': list(item.teacher_solutions.values('task_key', 'code'))}


def write_blocks(item, blocks):
    item.blocks.all().delete()
    for position, data in enumerate(blocks, 1):
        b = LessonBlock(content=item, position=position, **{k: data[k] for k in ('key', 'kind', 'code', 'config', 'correct_answer', 'visualization')})
        b.full_clean(); b.save()
        for language in ('ru', 'uz'):
            BlockTranslation.objects.create(block=b, language=language, text=data[language], hint=data['hint_' + language])


class Command(BaseCommand):
    help = 'Install the revised OOP lessons 01–05 with class practice and new homework.'

    def add_arguments(self, parser):
        parser.add_argument('--lesson', type=int, choices=sorted(MODULES))

    def handle(self, *args, **options):
        numbers = [options['lesson']] if options['lesson'] else sorted(MODULES)
        for n in numbers:
            try:
                rev = importlib.import_module(f'learning.content.oop.{MODULES[n]}')
            except ModuleNotFoundError:
                self.stdout.write(f'OOP {n:02d}: revision not ready, skipped')
                continue
            self.install(n, rev)

    @transaction.atomic
    def install(self, n, rev):
        subject = Subject.objects.get(slug='oop')
        lesson = Content.objects.get(slug=rev.LESSON['slug'])
        homework, _ = Content.objects.get_or_create(slug=rev.HOMEWORK_SLUG, defaults={
            'subject': subject, 'kind': 'exercise', 'position': lesson.position, 'published': True, 'is_example': True})
        folder = Path(settings.BASE_DIR) / 'local-backups'; folder.mkdir(exist_ok=True)
        stamp = datetime.now().strftime('%Y%m%d-%H%M%S-%f')
        (folder / f'oop-lesson{n:02d}-before-revision-{stamp}.json').write_text(
            json.dumps({'lesson': dump(lesson), 'homework': dump(homework)}, ensure_ascii=False, indent=2))

        for language in ('ru', 'uz'):
            ContentTranslation.objects.update_or_create(content=lesson, language=language, defaults=rev.LESSON[language])
        write_blocks(lesson, rev.LESSON['blocks'])

        practice, _ = Content.objects.get_or_create(slug=rev.PRACTICE_SLUG, defaults={
            'subject': subject, 'kind': 'exercise', 'position': lesson.position, 'published': True, 'is_example': True})
        for item, title, summary, tasks in ((practice, rev.PRACTICE_TITLE, rev.PRACTICE_SUMMARY, rev.PRACTICE),
                                            (homework, rev.HOMEWORK_TITLE, rev.HOMEWORK_SUMMARY, rev.HOMEWORK)):
            for i, language in enumerate(('ru', 'uz')):
                ContentTranslation.objects.update_or_create(content=item, language=language,
                                                            defaults={'title': title[i], 'summary': summary[i]})
            write_blocks(item, collection_blocks(tasks))
            item.related.add(lesson)
            item.teacher_solutions.all().delete()
            for t in tasks:
                s = TeacherTaskSolution(content=item, task_key=t['key'], code=t['solution'], files=[])
                s.full_clean(); s.save()
        self.stdout.write(self.style.SUCCESS(
            f"OOP {n:02d} {rev.LESSON['slug']}: {len(rev.LESSON['blocks'])} blocks; {rev.PRACTICE_SLUG}: {len(rev.PRACTICE)} tasks; "
            f"{rev.HOMEWORK_SLUG}: {len(rev.HOMEWORK)} tasks"))
