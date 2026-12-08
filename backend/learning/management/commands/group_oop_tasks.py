"""One task page per lesson; retain old task records as unpublished history."""
from django.core.management.base import BaseCommand
from django.core.management import call_command
from django.db import transaction
from learning.models import Content,ContentTranslation,LessonBlock,BlockTranslation,Subject
from learning.content.oop.intro_tasks import GROUP_SLUG,TASKS,grouped_task_blocks

class Command(BaseCommand):
    help='Install lesson41 task collection: Book, Phone, Find errors. Preserve other lessons.'
    @transaction.atomic
    def handle(self,*args,**options):
        call_command('seed_subjects',stdout=self.stdout)
        item,_=Content.objects.get_or_create(slug=GROUP_SLUG,defaults={
            'subject':Subject.objects.get(slug='oop'),'kind':'exercise','position':41,'published':True,'is_example':True})
        for language,title,summary in [
            ('ru','41 урок — задачи','Три задания документа по порядку: книга, телефон, поиск ошибок. Подсказка только в первом.'),
            ('uz','41-dars — masalalar','Hujjatdagi uchta masala tartib bilan: kitob, telefon, xatolarni topish. Maslahat faqat birinchisida.')]:
            ContentTranslation.objects.update_or_create(content=item,language=language,defaults={'title':title,'summary':summary})
        item.blocks.all().delete()
        for position,data in enumerate(grouped_task_blocks(),1):
            block=LessonBlock(content=item,position=position,**{k:data[k] for k in ('key','kind','code','config','visualization','correct_answer')})
            block.full_clean();block.save()
            for language in ('ru','uz'):
                BlockTranslation.objects.create(block=block,language=language,text=data[language],hint=data['hint_'+language])
        lesson=Content.objects.filter(slug='oop-class-instance').first()
        if lesson:
            item.related.add(lesson)
            for block in lesson.blocks.filter(key__in=['oop-task-book','oop-task-phone']):
                block.config={**block.config,'task_slug':GROUP_SLUG};block.save(update_fields=['config'])
        # Old individual URLs are frontend aliases to the collection. Never delete their content.
        Content.objects.filter(subject__slug='oop',kind='exercise',slug__in=[d['slug'] for d in TASKS]).update(published=False)
        self.stdout.write(self.style.SUCCESS('One task page: lesson41, three tasks. Only Book has a hint/starter.'))
