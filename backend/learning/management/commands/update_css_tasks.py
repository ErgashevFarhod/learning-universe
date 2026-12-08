"""Install CSS practice (css-practice-NN) and homework (css-homework-NN) collections.

Source: learning/content/web/css_tasks.py (3 + 3 tasks per CSS lesson 7–16).
Creates missing collections, refreshes the tasks of existing ones from source,
links each to its lesson and the CSS reference, and unpublishes the old single
css-task-* exercises (kept in the database, not deleted).
"""
from django.core.management.base import BaseCommand
from django.db import transaction

from learning.content.web.css_tasks import HOMEWORK, PRACTICE
from learning.content.web_course import LESSONS
from learning.models import BlockTranslation, Content, ContentTranslation, LessonBlock, Subject

COPY = {
    'practice': {'ru': ('Практика', 'Напишите CSS и сравните свой результат с образцом.'),
                 'uz': ('Amaliyot', 'CSS yozing va natijangizni namuna bilan solishtiring.')},
    'homework': {'ru': ('Домашнее задание', 'Выполните три задачи после урока и сравните результат с образцом.'),
                 'uz': ('Uy vazifasi', 'Darsdan keyin uchta masalani yeching va natijani namuna bilan solishtiring.')},
}


def slug_for(kind, position):
    return f'css-{kind}-{position - 6:02}'


class Command(BaseCommand):
    help = 'Install CSS practice and homework task collections (3 + 3 per lesson).'

    @transaction.atomic
    def handle(self, *args, **options):
        css = Subject.objects.get(slug='css')
        lessons = {x['position']: x for x in LESSONS if x['subject'] == 'css'}
        reference = Content.objects.filter(slug='css-reference').first()
        for kind, source in (('practice', PRACTICE), ('homework', HOMEWORK)):
            for position, tasks in source.items():
                lesson = lessons[position]
                item, created = Content.objects.get_or_create(
                    slug=slug_for(kind, position),
                    defaults=dict(subject=css, kind='exercise', position=position, published=True))
                for lang in ('ru', 'uz'):
                    label, summary = COPY[kind][lang]
                    topic = lesson[lang]['title'].split(' · ', 1)[1]
                    ContentTranslation.objects.update_or_create(content=item, language=lang, defaults=dict(
                        title=f'{position:02} · {label}. {topic}', summary=summary,
                        prerequisites=lesson[lang]['prerequisites'], objectives=summary))
                item.blocks.all().delete()
                for number, data in enumerate(tasks, 1):
                    key = f'task-{number:02}'
                    config = {'css': data['css']}
                    if data['starter_css']:
                        config['starter_css'] = data['starter_css']
                    self.block(item, number * 2 - 1, key + '-target', 'code', data['html'], config,
                               {'ru': data['ru'], 'uz': data['uz']}, '')
                    self.block(item, number * 2, key + '-instructions', 'theory', '', {},
                               {'ru': '\n'.join(data['ru_steps']), 'uz': '\n'.join(data['uz_steps'])}, data['tags'])
                item.related.set([x for x in (Content.objects.filter(slug=lesson['slug']).first(), reference) if x])
                self.stdout.write(f'{"Created" if created else "Updated"} {item.slug}: {len(tasks)} tasks')
        old = Content.objects.filter(subject__slug='css', kind='exercise', slug__startswith='css-task-', published=True)
        count = old.update(published=False)
        self.stdout.write(self.style.SUCCESS(f'CSS tasks installed. Old single tasks unpublished: {count}'))

    def block(self, item, position, key, kind, code, config, texts, hint):
        block = LessonBlock(content=item, position=position, key=key, kind=kind, code=code, config=config)
        block.full_clean()
        block.save()
        for lang, text in texts.items():
            BlockTranslation.objects.create(block=block, language=lang, text=text, hint=hint)
