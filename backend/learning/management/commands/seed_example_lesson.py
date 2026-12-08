from django.core.management import call_command
from django.core.management.base import BaseCommand,CommandError
from django.db import transaction
from learning.models import Content,ContentTranslation,LessonBlock,BlockTranslation,Subject
from learning.content.list_index import SLUG,TRANSLATIONS,BLOCKS

class Command(BaseCommand):
    help='Create the original RU/UZ example lesson as a draft. Never overwrite editor changes.'
    @transaction.atomic
    def handle(self,*args,**options):
        call_command('seed_subjects',stdout=self.stdout)
        if Content.objects.filter(slug=SLUG).exists():
            self.stdout.write('Example already exists; editor changes preserved.');return
        lesson=Content.objects.create(slug=SLUG,subject=Subject.objects.get(slug='python'),kind='lesson',position=30,is_example=True)
        for language,fields in TRANSLATIONS.items():
            ContentTranslation.objects.create(content=lesson,language=language,**fields)
        for position,data in enumerate(BLOCKS,1):
            block=LessonBlock(content=lesson,position=position,**{key:data[key] for key in ['key','kind','code','visualization','config','correct_answer'] if key in data})
            block.full_clean();block.save()
            for language in ('ru','uz'):
                BlockTranslation.objects.create(block=block,language=language,text=data[language],hint=data.get('hint_'+language,''))
        self.stdout.write(self.style.SUCCESS('Draft example created. Review in admin, then use Publish.'))
