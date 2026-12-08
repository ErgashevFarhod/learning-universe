from django.core.management.base import BaseCommand,CommandError
from django.db import transaction
from learning.models import Subject,Content,ContentTranslation,LessonBlock,BlockTranslation
from learning.content.django.lessons import LESSONS

class Command(BaseCommand):
    help='Install completed Django lessons only; preserve all existing content.'
    def add_arguments(self,parser):
        parser.add_argument('--lesson',type=int)
        parser.add_argument('--publish',action='store_true')
    def handle(self,*args,**options):
        if options['lesson'] and options['lesson'] not in {x['number'] for x in LESSONS}:
            raise CommandError('This lesson is not implemented; no placeholder was created.')
        subject=Subject.objects.get(slug='django')
        for source in LESSONS:
            if options['lesson'] and options['lesson']!=source['number']:continue
            self.install(subject,source,options['publish'])
    @transaction.atomic
    def install(self,subject,data,publish):
        if Content.objects.filter(slug=data['slug']).exists():
            self.stdout.write('Preserved '+data['slug']);return
        item=Content.objects.create(slug=data['slug'],subject=subject,kind='lesson',position=data['number'],published=publish,is_example=False)
        for lang in ('ru','uz'):ContentTranslation.objects.create(content=item,language=lang,**data[lang])
        for position,source in enumerate(data['blocks'],1):
            b=LessonBlock(content=item,position=position,**{key:source[key] for key in ('key','kind','code','config','visualization','correct_answer')})
            b.full_clean();b.save()
            for lang in ('ru','uz'):BlockTranslation.objects.create(block=b,language=lang,text=source[lang],hint=source['hint_'+lang])
        self.stdout.write(f'Created {item.slug}: {len(data["blocks"])} blocks, RU/UZ')
