"""Change only authored code placement, preserving all text/code/student task data."""
from django.core.management.base import BaseCommand
from django.db import transaction
from learning.models import Content
from learning.content.oop.lesson41 import CODE_AFTER

class Command(BaseCommand):
    help='Apply the reviewed reading order to existing OOP lesson 41 metadata only.'
    @transaction.atomic
    def handle(self,*args,**options):
        item=Content.objects.get(slug='oop-class-instance')
        count=0
        for block in item.blocks.filter(key__in=CODE_AFTER):
            block.config={**block.config,'code_after':CODE_AFTER[block.key]}
            block.full_clean();block.save(update_fields=['config']);count+=1
        self.stdout.write(self.style.SUCCESS(f'Updated reading order of {count} blocks. Text/code unchanged.'))
