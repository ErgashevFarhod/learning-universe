from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.db import transaction
from learning.models import Subject, Content, ContentTranslation, LessonBlock, BlockTranslation
from learning.content.web_course import LESSONS

class Command(BaseCommand):
    help='Install missing lessons from the 16-session HTML/CSS course; preserve existing lessons.'
    def add_arguments(self,parser):
        parser.add_argument('--lesson',type=int,choices=range(1,17),help='Install only this lesson number.')
        parser.add_argument('--publish',action='store_true',help='Make review lessons visible to approved local users.')
    def handle(self,*args,**options):
        call_command('seed_subjects',stdout=self.stdout)
        for data in LESSONS:
            if options['lesson'] and data['position']!=options['lesson']:continue
            self.install(data,options)

    @transaction.atomic
    def install(self,data,options):
        if Content.objects.filter(slug=data['slug']).exists():
            self.stdout.write(f"Preserved {data['slug']}");return
        item=Content.objects.create(slug=data['slug'],subject=Subject.objects.get(slug=data['subject']),kind='lesson',position=data['position'],is_example=True,published=options['publish'])
        for language in ('ru','uz'):
            ContentTranslation.objects.create(content=item,language=language,**data[language])
        for position,source in enumerate(data['blocks'],1):
            block=LessonBlock(content=item,position=position,**{key:source[key] for key in ('key','kind','code','visualization','correct_answer','config')})
            block.full_clean();block.save()
            for language in ('ru','uz'):
                BlockTranslation.objects.create(block=block,language=language,text=source[language],hint=source['hint_'+language])
        if data['subject']=='html':
            reference=Content.objects.filter(slug='html-reference').first()
            if reference:item.related.add(reference)
        self.stdout.write(self.style.SUCCESS(f"Created {data['slug']}: {len(data['blocks'])} screens"))
