"""Install/update only the Python reference. Lessons and exercises remain untouched."""
from django.core.management.base import BaseCommand
from django.db import transaction
from django.db.models import F,Max
from learning.models import Subject,Content,ContentTranslation,LessonBlock,BlockTranslation
from learning.content.python.reference import ENTRIES

class Command(BaseCommand):
    help='Install the grouped RU/UZ Python reference with runnable author examples.'
    @transaction.atomic
    def handle(self,*args,**options):
        item,_=Content.objects.get_or_create(slug='python-reference',defaults={'subject':Subject.objects.get(slug='python'),'kind':'reference','published':True,'is_example':True,'position':1})
        for lang,title,summary in [
            ('ru','Python · Справочник','Короткие объяснения, код и проверенный вывод по 23 урокам Python. Выберите тему или найдите нужное понятие.'),
            ('uz','Python · Qo‘llanma','23 ta Python darsi bo‘yicha qisqa izoh, kod va tekshirilgan natija. Mavzuni tanlang yoki kerakli tushunchani qidiring.')]:
            ContentTranslation.objects.update_or_create(content=item,language=lang,defaults={'title':title,'summary':summary})
        # Reserve a disjoint position range before inserting/reordering, preserving IDs.
        highest=item.blocks.aggregate(highest=Max('position'))['highest'] or 0
        item.blocks.update(position=F('position')+highest+len(ENTRIES)+1)
        for position,data in enumerate(ENTRIES,1):
            b,_=LessonBlock.objects.get_or_create(content=item,key=data['key'],defaults={'position':position,'kind':'theory'})
            # Position is stable; updates preserve block identities.
            for key in ('kind','code','config','visualization','correct_answer'):setattr(b,key,data[key])
            b.position=position;b.full_clean();b.save()
            for lang in ('ru','uz'):
                BlockTranslation.objects.update_or_create(block=b,language=lang,defaults={'text':data[lang],'hint':data['hint_'+lang]})
        item.related.set(Content.objects.filter(subject__slug='python',kind='lesson',slug__in={b['config']['lesson_slug'] for b in ENTRIES}))
        self.stdout.write(self.style.SUCCESS(f'Python reference: {len(ENTRIES)} entries, RU/UZ. Lessons/tasks preserved.'))
