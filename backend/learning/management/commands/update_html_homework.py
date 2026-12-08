"""Replace one HTML homework set with its Evol-style redesign.

Usage: manage.py update_html_homework --lesson 1
Only the chosen html-homework-* collection changes: all five tasks get the new
sample, statement and «Помощь» tag list. A one-time JSON backup is written.
"""
from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from learning.content.web.html_homework import HOMEWORK
from learning.content.web.html_homework_v2 import REDESIGNED
from learning.models import BlockTranslation, Content


class Command(BaseCommand):
    help = 'Install the redesigned homework of one HTML lesson (1–6).'

    def add_arguments(self, parser):
        parser.add_argument('--lesson', type=int, required=True)

    @transaction.atomic
    def handle(self, *args, lesson, **options):
        if not 1 <= lesson <= len(HOMEWORK):
            raise CommandError('Lesson must be 1–6.')
        slug, tasks = HOMEWORK[lesson - 1]
        if slug not in REDESIGNED:
            raise CommandError(f'{slug} has no redesign yet.')
        item = Content.objects.select_for_update().get(slug=slug)
        self.backup(item)
        changed = 0
        for number, data in enumerate(tasks, 1):
            prefix = f'task-{number:02}'
            target = item.blocks.get(key=prefix + '-target')
            instructions = item.blocks.get(key=prefix + '-instructions')
            config = {'css': data['css']} if data['css'] else {}
            if target.code != data['html'] or target.config != config:
                target.code, target.config = data['html'], config
                target.full_clean()
                target.save(update_fields=['code', 'config'])
                changed += 1
            for block, texts, hint in (
                (target, {'ru': data['ru'], 'uz': data['uz']}, ''),
                (instructions, {'ru': '\n'.join(data['ru_steps']), 'uz': '\n'.join(data['uz_steps'])}, data['tags']),
            ):
                for tr in BlockTranslation.objects.filter(block=block):
                    if tr.text != texts[tr.language] or tr.hint != hint:
                        tr.text, tr.hint = texts[tr.language], hint
                        tr.save(update_fields=['text', 'hint'])
                        changed += 1
        self.stdout.write(self.style.SUCCESS(f'{slug}: {changed} records updated.'))

    def backup(self, item):
        folder = settings.BASE_DIR / 'local-backups'
        folder.mkdir(exist_ok=True)
        records = [item, *item.translations.all()]
        for block in item.blocks.all():
            records.extend([block, *block.translations.all()])
        try:
            with (folder / f'{item.slug}-before-redesign.json').open('x', encoding='utf-8') as out:
                serializers.serialize('json', records, ensure_ascii=False, indent=2, stream=out)
        except FileExistsError:
            pass
