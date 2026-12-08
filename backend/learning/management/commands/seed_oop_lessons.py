from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.db import transaction
from learning.models import Subject, Content, ContentTranslation, LessonBlock, BlockTranslation
from learning.content.oop_course import LESSONS


class Command(BaseCommand):
    help = 'Install missing OOP lessons 41–45, preserving every existing lesson.'

    def add_arguments(self, parser):
        parser.add_argument('--lesson', type=int, choices=range(41, 46))
        parser.add_argument('--publish', action='store_true', help='Visible to approved users; new lessons only.')

    def handle(self, *args, **options):
        call_command('seed_subjects', stdout=self.stdout)
        for data in LESSONS:
            if options['lesson'] and data['number'] != options['lesson']:
                continue
            self.install(data, options['publish'])

    @transaction.atomic
    def install(self, data, published):
        if Content.objects.filter(slug=data['slug']).exists():
            self.stdout.write(f"Preserved {data['slug']}")
            return
        item = Content.objects.create(
            slug=data['slug'], subject=Subject.objects.get(slug='oop'), kind='lesson',
            position=data['number'], is_example=True, published=published,
        )
        for language in ('ru', 'uz'):
            ContentTranslation.objects.create(content=item, language=language, **data[language])
        for position, source in enumerate(data['blocks'], 1):
            block = LessonBlock(content=item, position=position, **{
                key: source[key] for key in ('key', 'kind', 'code', 'visualization', 'correct_answer', 'config')
            })
            block.full_clean()
            block.save()
            for language in ('ru', 'uz'):
                BlockTranslation.objects.create(
                    block=block, language=language, text=source[language], hint=source['hint_' + language],
                )
        self.stdout.write(self.style.SUCCESS(f"Created {data['slug']}: {len(data['blocks'])} blocks, RU/UZ"))
