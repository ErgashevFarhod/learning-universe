"""Install the 2026-11-14 Bulma revision on an existing database.

Usage: manage.py update_bulma
- replaces the screens and texts of Bulma lessons 01–02 (JSON backup first);
- creates/refreshes practice collections bulma-practice-01/02 (Практика tab);
- rewrites statements/criteria of the six bulma-task-* homework tasks
  (teacher solutions kept; only `-tablet` suffixes removed in room-layout);
- replaces the Bulma reference entries.
Source: learning/content/bulma_revision.py. Idempotent.
"""
from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand
from django.db import transaction

from learning.content.bulma_revision import HOMEWORK, LESSONS, PRACTICE, REFERENCE
from learning.models import BlockTranslation, Content, ContentTranslation, LessonBlock, Subject, TeacherTaskSolution

COPY = {'ru': ('Практика', 'Добавьте классы Bulma в HTML и сравните результат с образцом.'),
        'uz': ('Amaliyot', 'HTML ga Bulma klasslarini qo‘shing va natijani namuna bilan solishtiring.')}


def add_block(item, position, key, kind, texts, code='', config=None, hints=None, **fields):
    block = LessonBlock(content=item, position=position, key=key, kind=kind, code=code, config=config or {}, **fields)
    block.full_clean()
    block.save()
    for lang in ('ru', 'uz'):
        BlockTranslation.objects.create(block=block, language=lang, text=texts[lang], hint=(hints or {}).get(lang, ''))


class Command(BaseCommand):
    help = 'Install the owner-style Bulma revision (lessons, practice, homework texts, reference).'

    @transaction.atomic
    def handle(self, *args, **options):
        subject = Subject.objects.get(slug='bulma')
        lessons = {}
        for source in LESSONS:
            item = Content.objects.get(slug=source['slug'])
            lessons[source['position']] = item
            self.backup(item)
            item.blocks.all().delete()
            for position, d in enumerate(source['blocks'], 1):
                add_block(item, position, d['key'], d['kind'], {'ru': d['ru'], 'uz': d['uz']}, d['code'], d['config'],
                          {'ru': d.get('hint_ru', ''), 'uz': d.get('hint_uz', '')},
                          visualization=d['visualization'], correct_answer=d['correct_answer'])
            for tr in item.translations.all():
                for field, value in source[tr.language].items():
                    setattr(tr, field, value)
                tr.save()
            self.stdout.write(f'{item.slug}: {len(source["blocks"])} screens')

        reference = Content.objects.get(slug='bulma-reference')
        self.backup(reference)
        reference.blocks.all().delete()
        for position, (key, title, ru, uz, code) in enumerate(REFERENCE, 1):
            add_block(reference, position, key, 'code', {'ru': f'{title}\n{ru}', 'uz': f'{title}\n{uz}'}, code)
        reference.related.set(lessons.values())
        self.stdout.write(f'bulma-reference: {len(REFERENCE)} entries')

        for position, tasks in PRACTICE.items():
            lesson = lessons[position]
            item, _ = Content.objects.get_or_create(slug=f'bulma-practice-{position - 16:02}', defaults=dict(
                subject=subject, kind='exercise', position=position, published=True))
            for lang in ('ru', 'uz'):
                label, summary = COPY[lang]
                topic = lesson.translations.get(language=lang).title.split(' · ', 1)[1]
                ContentTranslation.objects.update_or_create(content=item, language=lang, defaults=dict(
                    title=f'{position:02} · {label}. {topic}', summary=summary, prerequisites='', objectives=summary))
            item.blocks.all().delete()
            for n, d in enumerate(tasks, 1):
                key = f'task-{n:02}'
                add_block(item, n * 2 - 1, key + '-target', 'code', {'ru': d['ru'], 'uz': d['uz']}, d['html'],
                          {'starter_html': d['starter']})
                add_block(item, n * 2, key + '-instructions', 'theory',
                          {'ru': '\n'.join(d['ru_steps']), 'uz': '\n'.join(d['uz_steps'])},
                          hints={'ru': d['classes'], 'uz': d['classes']})
            item.related.set([lesson, reference])
            self.stdout.write(f'{item.slug}: {len(tasks)} tasks')

        for slug, d in HOMEWORK.items():
            item = Content.objects.get(slug=slug)
            for lang, title in (('ru', d['title']), ('uz', d['uz_title'])):
                tr = item.translations.get(language=lang)
                tr.title = f'{tr.title.split(" · ", 1)[0]} · {title}'
                tr.summary = d[lang]
                tr.save()
            for key, texts, hints in (('task-01-instructions', {'ru': d['ru'], 'uz': d['uz']}, {'ru': d['hint'], 'uz': d['uz_hint']}),
                                      ('criteria', {'ru': '\n'.join(d['criteria']), 'uz': '\n'.join(d['uz_criteria'])}, None)):
                block = item.blocks.get(key=key)
                for tr in block.translations.all():
                    tr.text = texts[tr.language]
                    if hints:
                        tr.hint = hints[tr.language]
                    tr.save()
            for solution in TeacherTaskSolution.objects.filter(content=item, code__contains='-tablet'):
                solution.code = solution.code.replace('-tablet', '')
                solution.save()
        self.stdout.write(self.style.SUCCESS(f'Homework statements updated: {len(HOMEWORK)}'))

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
