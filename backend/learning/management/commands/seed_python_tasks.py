from django.core.management.base import BaseCommand,CommandError
from django.db import transaction
from learning.models import Content,ContentTranslation,LessonBlock,BlockTranslation,Subject,TeacherTaskSolution
from learning.content.python_tasks import COLLECTIONS,task_blocks

class Command(BaseCommand):
    help='Install23 Python task collections with7 tasks each. Preserve existing records and solutions.'
    def add_arguments(self,parser):parser.add_argument('--lesson',type=int)
    def handle(self,*args,**options):
        number=options['lesson'];selected=[c for c in COLLECTIONS if number is None or c['number']==number]
        if not selected:raise CommandError('Unknown lesson.')
        subject=Subject.objects.get(slug='python')
        for source in selected:self.install(subject,source)
    @transaction.atomic
    def install(self,subject,source):
        if Content.objects.filter(slug=source['slug']).exists():
            self.stdout.write('Preserved '+source['slug']);return
        lesson=Content.objects.get(slug=source['lesson_slug'],subject=subject,kind='lesson')
        item=Content.objects.create(slug=source['slug'],subject=subject,kind='exercise',position=source['number'],published=True,is_example=False)
        item.related.add(lesson)
        for lang in ('ru','uz'):
            ContentTranslation.objects.create(content=item,language=lang,title=source[lang+'_title'],summary='7 последовательных задач. Пять на повторение, две на применение темы. Запуск помогает сравнить вывод, но не оценивает решение автоматически.' if lang=='ru' else '7 ta ketma-ket masala: 5 tasi takrorlash, 2 tasi mavzuni qo‘llash uchun. Natijani o‘zingiz solishtirasiz; yechim avtomatik baholanmaydi.')
        for position,data in enumerate(task_blocks(source),1):
            b=LessonBlock(content=item,key=data['key'],kind=data['kind'],code=data['code'],config=data['config'],position=position)
            b.full_clean();b.save()
            for lang in ('ru','uz'):BlockTranslation.objects.create(block=b,language=lang,text=data[lang])
        for task in source['tasks']:
            solution=TeacherTaskSolution(content=item,task_key=task['key'],code=task['solution'],files=task['solution_files'])
            solution.full_clean();solution.save()
        self.stdout.write(f'Created {source["slug"]}:7tasks, private solutions, RU/UZ')
