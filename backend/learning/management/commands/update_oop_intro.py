"""Explicit owner-authorized replacement of lesson 41 only; other lessons preserved."""
import json
from pathlib import Path
from django.conf import settings
from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.db import transaction
from learning.models import Content, ContentTranslation, LessonBlock, BlockTranslation, Subject
from learning.content.oop.lesson41 import LESSON


class Command(BaseCommand):
    help = 'Apply the PDF-based first OOP lesson revision and its two tasks. Backs up existing lesson.'

    @transaction.atomic
    def handle(self, *args, **options):
        call_command('seed_subjects', stdout=self.stdout)
        subject=Subject.objects.get(slug='oop')
        item,created=Content.objects.get_or_create(slug=LESSON['slug'],defaults={'subject':subject,'kind':'lesson','position':41,'is_example':True,'published':True})
        # One durable local backup, excluded from Git; never touches credentials.
        folder=Path(settings.BASE_DIR)/'local-backups'
        folder.mkdir(exist_ok=True)
        backup=folder/'oop-lesson41-before-pdf.json'
        if not created and not backup.exists():
            backup.write_text(json.dumps({'content':{'slug':item.slug,'published':item.published},'translations':list(item.translations.values()),'blocks':[dict(key=b.key,kind=b.kind,position=b.position,code=b.code,config=b.config,visualization=b.visualization,correct_answer=b.correct_answer,translations=list(b.translations.values())) for b in item.blocks.all()]},ensure_ascii=False,indent=2))
        self.write(item,LESSON['blocks'],LESSON['ru'],LESSON['uz'])
        call_command('group_oop_tasks',stdout=self.stdout)
        self.stdout.write(self.style.SUCCESS(f"Updated lesson 41: {len(LESSON['blocks'])} blocks; five checks; one page with three Python tasks."))

    def write(self,item,blocks,ru,uz):
        for language,data in [('ru',ru),('uz',uz)]:
            ContentTranslation.objects.update_or_create(content=item,language=language,defaults=data)
        item.blocks.all().delete()
        for position,data in enumerate(blocks,1):
            b=LessonBlock(content=item,position=position,**{k:data[k] for k in ('key','kind','code','config','correct_answer','visualization')})
            b.full_clean();b.save()
            for language in ('ru','uz'):
                BlockTranslation.objects.create(block=b,language=language,text=data[language],hint=data['hint_'+language])
