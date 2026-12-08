"""Explicit scoped update authorized by owner: lesson42 and its PDF tasks only."""
import json
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import transaction
from learning.models import Content,ContentTranslation,LessonBlock,BlockTranslation,Subject
from learning.content.oop.lesson42 import LESSON
from learning.content.oop.lesson42_tasks import GROUP_SLUG,grouped_task_blocks

class Command(BaseCommand):
    help='Replace lesson42 with PDF chapters4–5 and install its four tasks. Preserve41/43–45.'

    @transaction.atomic
    def handle(self,*args,**options):
        subject=Subject.objects.get(slug='oop')
        item,_=Content.objects.get_or_create(slug=LESSON['slug'],defaults={'subject':subject,'kind':'lesson','position':42,'published':True,'is_example':True})
        folder=Path(settings.BASE_DIR)/'local-backups';folder.mkdir(exist_ok=True)
        backup=folder/'oop-lesson42-before-pdf.json'
        if not backup.exists():
            backup.write_text(json.dumps({'translations':list(item.translations.values()),'blocks':[dict(key=b.key,kind=b.kind,code=b.code,position=b.position,config=b.config,visualization=b.visualization,correct_answer=b.correct_answer,translations=list(b.translations.values())) for b in item.blocks.all()]},ensure_ascii=False,indent=2))
        self.write(item,LESSON['blocks'],{lang:LESSON[lang] for lang in ('ru','uz')})
        tasks,_=Content.objects.get_or_create(slug=GROUP_SLUG,defaults={'subject':subject,'kind':'exercise','position':42,'published':True,'is_example':True})
        self.write(tasks,grouped_task_blocks(),{
            'ru':{'title':'42 урок — задачи','summary':'Четыре задачи документа: Car, Team, Counter, Student. Подсказка только у первой.'},
            'uz':{'title':'42-dars — masalalar','summary':'Hujjatning to‘rtta masalasi: Car, Team, Counter, Student. Maslahat faqat birinchisida.'}})
        tasks.related.add(item)
        self.stdout.write(self.style.SUCCESS(f'Updated42: {len(LESSON["blocks"])} blocks, four tasks, RU/UZ. Other lessons preserved.'))

    def write(self,item,blocks,translations):
        for lang,data in translations.items():
            ContentTranslation.objects.update_or_create(content=item,language=lang,defaults=data)
        item.blocks.all().delete()
        for position,data in enumerate(blocks,1):
            b=LessonBlock(content=item,position=position,**{k:data[k] for k in ('key','kind','code','config','visualization','correct_answer')})
            b.full_clean();b.save()
            for lang in ('ru','uz'):
                BlockTranslation.objects.create(block=b,language=lang,text=data[lang],hint=data['hint_'+lang])
