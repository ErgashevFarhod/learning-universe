"""Insert only missing classroom details; never rewrite existing lesson/reference text."""
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from learning.models import Content, LessonBlock, BlockTranslation
from learning.content.python_course import LESSONS
from learning.content.python.details import ADDITIONS
from learning.content.python.reference import ENTRIES


def insert_after(content, after, source):
    if content.blocks.filter(key=source['key']).exists():
        return False
    anchor = content.blocks.get(key=after)
    for block in content.blocks.filter(position__gt=anchor.position).order_by('-position'):
        block.position += 1
        block.save(update_fields=['position'])
    block = LessonBlock(content=content, position=anchor.position + 1,
        **{k:source[k] for k in ('key','kind','code','config','visualization','correct_answer')})
    block.full_clean()
    block.save()
    for language in ('ru','uz'):
        translation = BlockTranslation(block=block, language=language,
            text=source[language], hint=source['hint_'+language])
        translation.full_clean()
        translation.save()
    return True


class Command(BaseCommand):
    help = 'Add missing Python details and matching reference examples, preserving all existing records.'

    @transaction.atomic
    def handle(self, *args, **options):
        added = reference_added = 0
        for lesson in LESSONS:
            if lesson['number'] not in ADDITIONS:
                continue
            try:
                content = Content.objects.get(slug=lesson['slug'])
            except Content.DoesNotExist as error:
                raise CommandError('Install the Python course first with seed_python_lessons.') from error
            for after, source in ADDITIONS[lesson['number']]:
                added += insert_after(content, after, source)
        reference = Content.objects.filter(slug='python-reference').first()
        if reference:
            for i, source in enumerate(ENTRIES):
                if '-detail-' in source['key']:
                    reference_added += insert_after(reference, ENTRIES[i-1]['key'], source)
        self.stdout.write(self.style.SUCCESS(
            f'Added {added} lesson blocks / {reference_added} reference examples, RU/UZ. Existing content preserved.'))
