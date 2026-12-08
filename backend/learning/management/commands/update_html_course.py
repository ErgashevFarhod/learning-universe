"""Update existing HTML lessons and practice, with a one-time local backup."""

from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.db.models import F

from learning.content.web.html_practice import PRACTICE
from learning.content.web.html_revision import HTML_LESSONS, PREVIOUS_HTML_LESSONS
from learning.models import BlockTranslation, Content, ContentTranslation, LessonBlock, Subject
from .seed_web_lessons import Command as LessonSeeder
from .seed_web_resources import Command as ResourceSeeder


class Command(BaseCommand):
    help = 'Apply the six-session HTML plan and five bilingual tasks per lesson.'

    def add_arguments(self, parser):
        parser.add_argument('--refresh-practice', action='store_true',
                            help='Replace existing HTML practice with the current author fixtures.')

    @transaction.atomic
    def handle(self, *args, **options):
        if not Subject.objects.filter(slug='html').exists():
            raise CommandError('Install subjects before updating HTML.')
        slugs = [lesson['slug'] for lesson in HTML_LESSONS] + [slug for slug, _ in PRACTICE]
        items = {item.slug: item for item in Content.objects.select_for_update().filter(
            subject__slug='html', slug__in=[*slugs, 'html-links', 'html-task-navigation'],
        )}
        legacy = [items[key] for key in ('html-links', 'html-task-navigation') if key in items and items[key].published]
        needs_lessons = bool(legacy) or any(
            data['slug'] not in items or items[data['slug']].position != data['position']
            or not items[data['slug']].blocks.filter(key=data['blocks'][-2]['key']).exists()
            for data in HTML_LESSONS
        )
        pending_tasks = [(number, slug, tasks, lesson) for number, ((slug, tasks), lesson) in
                         enumerate(zip(PRACTICE, HTML_LESSONS), 1)
                         if options['refresh_practice'] or slug not in items
                         or not items[slug].blocks.filter(key='task-05-target').exists()]
        if not (needs_lessons or pending_tasks):
            self.stdout.write('Preserved the revised HTML course.')
            return

        self.backup(items.values())
        if needs_lessons:
            seeder = LessonSeeder(stdout=self.stdout)
            for data in HTML_LESSONS:
                item = items.get(data['slug'])
                if item is None:
                    seeder.install(data, {'publish': True})
                else:
                    self.update_lesson(item, data)
            for item in legacy:
                item.published = False
                item.save(update_fields=['published'])

        resource_seeder = ResourceSeeder(stdout=self.stdout)
        for number, slug, tasks, lesson in pending_tasks:
            item = items.get(slug)
            if item:
                item.blocks.all().delete()
            resource_seeder.html_practice(slug, tasks, lesson, number, True, item=item)
        self.stdout.write(self.style.SUCCESS('Updated the six HTML lessons and their practice.'))

    def update_lesson(self, item, data):
        item.position = data['position']
        item.save(update_fields=['position'])
        previous = PREVIOUS_HTML_LESSONS.get(item.slug, data)
        for language in ('ru', 'uz'):
            translation, created = ContentTranslation.objects.get_or_create(
                content=item, language=language, defaults=data[language],
            )
            if not created:
                updates = {field: value for field, value in data[language].items()
                           if value != previous[language][field]}
                for field, value in updates.items():
                    setattr(translation, field, value)
                if updates:
                    translation.save(update_fields=list(updates))
        old_blocks = {block['key']: block for block in previous['blocks']}
        new_keys = {block['key'] for block in data['blocks']}
        existing = {block.key: block for block in item.blocks.all()}
        item.blocks.all().update(position=F('position') + 1000)
        position = 0
        for source in data['blocks']:
            if source['config']['slide_type'] == 'summary':
                custom = [block for key, block in existing.items() if key not in old_blocks and key not in new_keys]
                for block in custom:
                    position += 1
                    block.position = position
                    block.save(update_fields=['position'])
            position += 1
            self.update_screen(item, position, source, existing.get(source['key']), old_blocks.get(source['key']))
        item.blocks.filter(position__gte=1000).delete()
        item.related.add(*Content.objects.filter(slug='html-reference'))

    def update_screen(self, item, position, source, block, previous):
        fields = ('kind', 'code', 'visualization', 'correct_answer', 'config')
        if block is None:
            block = LessonBlock(content=item, key=source['key'])
            previous = None
        block.position = position
        for field in fields:
            if previous is None or source[field] != previous[field]:
                setattr(block, field, source[field])
        block.full_clean()
        block.save()
        for language in ('ru', 'uz'):
            hint = f'hint_{language}'
            translation, created = BlockTranslation.objects.get_or_create(
                block=block, language=language, defaults={'text': source[language], 'hint': source[hint]},
            )
            if not created:
                if previous is None or source[language] != previous[language]:
                    translation.text = source[language]
                if previous is None or source[hint] != previous[hint]:
                    translation.hint = source[hint]
                translation.save(update_fields=['text', 'hint'])

    def backup(self, items):
        folder = settings.BASE_DIR / 'local-backups'
        folder.mkdir(exist_ok=True)
        records = []
        for item in items:
            records.extend([item, *item.translations.all()])
            for block in item.blocks.prefetch_related('translations'):
                records.extend([block, *block.translations.all()])
        try:
            with (folder / 'html-before-classroom-revision.json').open('x', encoding='utf-8') as backup:
                serializers.serialize('json', records, stream=backup, ensure_ascii=False, indent=2)
        except FileExistsError:
            pass
