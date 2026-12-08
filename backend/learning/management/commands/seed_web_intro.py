"""Install just the approved public orientation; preserve every existing lesson."""
from django.core.management.base import BaseCommand
from django.db import transaction
from learning.models import Content,ContentTranslation,Subject,LessonBlock,BlockTranslation
from learning.content.web_intro import LESSON

class Command(BaseCommand):
    help='Install the public HTML00 orientation. Existing content is always preserved.'
    def add_arguments(self,parser):parser.add_argument('--publish',action='store_true')
    @transaction.atomic
    def handle(self,*args,**options):
        if Content.objects.filter(slug=LESSON['slug']).exists():
            self.stdout.write('Preserved '+LESSON['slug']);return
        item=Content.objects.create(subject=Subject.objects.get(slug='html'),slug=LESSON['slug'],kind='lesson',position=0,published=options['publish'],is_example=True)
        for lang in ('ru','uz'):ContentTranslation.objects.create(content=item,language=lang,**LESSON[lang])
        for position,data in enumerate(LESSON['blocks'],1):
            b=LessonBlock(content=item,position=position,**{k:data[k] for k in ('key','kind','code','config','visualization','correct_answer')})
            b.full_clean();b.save()
            for lang in ('ru','uz'):BlockTranslation.objects.create(block=b,language=lang,text=data[lang])
        self.stdout.write(self.style.SUCCESS(f'Installed public HTML00: {len(LESSON["blocks"])} screens, RU/UZ.'))
