"""Install/update only the OOP reference. Lessons and exercises remain untouched."""
from django.core.management.base import BaseCommand
from django.db import transaction
from learning.models import Subject,Content,ContentTranslation,LessonBlock,BlockTranslation
from learning.content.oop.reference import ENTRIES

class Command(BaseCommand):
    help='Install the grouped RU/UZ OOP reference with runnable author examples.'
    @transaction.atomic
    def handle(self,*args,**options):
        item,_=Content.objects.get_or_create(slug='oop-reference',defaults={'subject':Subject.objects.get(slug='oop'),'kind':'reference','published':True,'is_example':True,'position':1})
        for lang,title,summary in [
            ('ru','ООП · Справочник','Короткие объяснения, код и проверенный вывод по пяти урокам ООП. Выберите тему или найдите нужное понятие.'),
            ('uz','OOP · Qo‘llanma','Beshta OOP darsi bo‘yicha qisqa izoh, kod va tekshirilgan natija. Mavzuni tanlang yoki kerakli tushunchani qidiring.')]:
            ContentTranslation.objects.update_or_create(content=item,language=lang,defaults={'title':title,'summary':summary})
        # entries removed from the reference (e.g. @property) are deleted, kept ones keep their ids
        item.blocks.exclude(key__in=[d['key'] for d in ENTRIES]).delete()
        for position,data in enumerate(ENTRIES,1):
            b,_=LessonBlock.objects.get_or_create(content=item,key=data['key'],defaults={'position':position,'kind':'theory'})
            # Position is stable; updates preserve block identities.
            for key in ('kind','code','config','visualization','correct_answer'):setattr(b,key,data[key])
            b.position=position;b.full_clean();b.save()
            for lang in ('ru','uz'):
                BlockTranslation.objects.update_or_create(block=b,language=lang,defaults={'text':data[lang],'hint':data['hint_'+lang]})
        item.related.set(Content.objects.filter(subject__slug='oop',kind='lesson',slug__in={b['config']['lesson_slug'] for b in ENTRIES}))
        self.stdout.write(self.style.SUCCESS(f'OOP reference: {len(ENTRIES)} entries, RU/UZ. Lessons/tasks preserved.'))
