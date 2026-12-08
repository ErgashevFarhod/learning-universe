"""Owner-authorized PDF revision of43–45. Never modifies41/42 or their tasks."""
import json
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import transaction
from learning.models import Subject,Content,ContentTranslation,LessonBlock,BlockTranslation
from learning.content.oop_course import LESSONS
from learning.content.oop.remaining_tasks import grouped_task_blocks,TASKS

class Command(BaseCommand):
    help='Install revised OOP43–45 and their grouped Python tasks, with one-time backups.'
    def add_arguments(self,parser):parser.add_argument('--lesson',type=int,choices=[43,44,45])
    def handle(self,*args,**options):
        for data in LESSONS[2:]:
            if options['lesson'] and data['number']!=options['lesson']:continue
            self.install(data)

    @transaction.atomic
    def install(self,data):
        n=data['number'];subject=Subject.objects.get(slug='oop')
        item,_=Content.objects.get_or_create(slug=data['slug'],defaults={'subject':subject,'kind':'lesson','position':n,'is_example':True,'published':True})
        folder=Path(settings.BASE_DIR)/'local-backups';folder.mkdir(exist_ok=True)
        backup=folder/f'oop-lesson{n}-before-simplified-pdf.json'
        if not backup.exists():
            backup.write_text(json.dumps({'slug':item.slug,'published':item.published,'translations':list(item.translations.values()),'blocks':[dict(key=b.key,kind=b.kind,position=b.position,code=b.code,config=b.config,visualization=b.visualization,correct_answer=b.correct_answer,translations=list(b.translations.values())) for b in item.blocks.all()]},ensure_ascii=False,indent=2))
        self.write(item,data['blocks'],{lang:data[lang] for lang in ('ru','uz')})
        tasks,_=Content.objects.get_or_create(slug=f'oop-lesson-{n}-tasks',defaults={'subject':subject,'kind':'exercise','position':n,'is_example':True,'published':True})
        self.write(tasks,grouped_task_blocks(n),{
            'ru':{'title':f'{n} урок — задачи','summary':'Три последовательных задания. Каркас и подсказка только у первого; код проверки у каждого.'},
            'uz':{'title':f'{n}-dars — masalalar','summary':'Uchta ketma-ket masala. Karkas va maslahat faqat birinchisida, har birida tekshiruv kodi.'}})
        tasks.related.add(item)
        self.stdout.write(self.style.SUCCESS(f'Updated{n}: {len(data["blocks"])} blocks, RU/UZ, {len(TASKS[n])} tasks.41/42 preserved.'))

    def write(self,item,blocks,translations):
        for lang,data in translations.items():
            ContentTranslation.objects.update_or_create(content=item,language=lang,defaults=data)
        item.blocks.all().delete()
        for position,data in enumerate(blocks,1):
            b=LessonBlock(content=item,position=position,**{key:data[key] for key in ('key','kind','code','config','visualization','correct_answer')})
            b.full_clean();b.save()
            for lang in ('ru','uz'):
                BlockTranslation.objects.create(block=b,language=lang,text=data[lang],hint=data['hint_'+lang])
