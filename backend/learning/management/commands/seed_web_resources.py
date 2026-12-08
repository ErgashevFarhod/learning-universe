from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.db import transaction
from learning.models import Content, ContentTranslation, LessonBlock, BlockTranslation, Subject
from learning.content.css_reference import ENTRIES
from learning.content.web_exercises import TASKS
from learning.content.web_course import LESSONS
from learning.content.web.html_homework import HOMEWORK
from learning.content.web.html_practice import PRACTICE
from learning.content.web.html_revision import HTML_LESSONS


class Command(BaseCommand):
    help = 'Install missing CSS reference and HTML/CSS practice; preserve all editor changes.'

    def add_arguments(self, parser):
        parser.add_argument('--publish', action='store_true', help='Publish newly installed resources to approved accounts.')

    def handle(self, *args, **options):
        call_command('seed_subjects', stdout=self.stdout)
        self.reference(options)
        for position, ((slug, tasks), lesson) in enumerate(zip(PRACTICE, HTML_LESSONS), 1):
            if not Content.objects.filter(slug=slug).exists():
                self.html_practice(slug, tasks, lesson, position, options['publish'])
        self.install_html_homework(options['publish'])
        for task in TASKS:
            if task['subject'] == 'css':
                self.exercise(task, options)

    @transaction.atomic
    def install_html_homework(self, publish):
        lesson_slugs = [lesson['slug'] for lesson in HTML_LESSONS]
        installed = set(Content.objects.filter(subject__slug='html', kind='lesson', slug__in=lesson_slugs)
                        .values_list('slug', flat=True))
        for position, ((slug, tasks), lesson) in enumerate(zip(HOMEWORK, HTML_LESSONS, strict=True), 1):
            if lesson['slug'] not in installed or Content.objects.filter(slug=slug).exists():
                continue
            self.html_practice(slug, tasks, lesson, position, publish, homework=True)

    def block(self, item, position, key, kind, ru, uz, html='', css='', hint_ru='', hint_uz=''):
        block = LessonBlock(content=item, position=position, key=key, kind=kind, code=html, config={'css': css} if css else {})
        block.full_clean()
        block.save()
        for lang, text, hint in [('ru', ru, hint_ru), ('uz', uz, hint_uz)]:
            BlockTranslation.objects.create(block=block, language=lang, text=text, hint=hint)

    @transaction.atomic
    def html_practice(self, slug, tasks, lesson, position, publish, item=None, *, homework=False):
        if item is None:
            item = Content.objects.create(slug=slug, subject=Subject.objects.get(slug='html'),
                                          kind='exercise', position=position, published=publish)
        item.position = position
        item.save(update_fields=['position'])
        copy = [
            ('ru', 'Домашнее задание', 'Выполните пять задач после урока и сравните результат с образцом.'),
            ('uz', 'Uy vazifasi', 'Darsdan keyin beshta masalani yeching va natijani namuna bilan solishtiring.'),
        ] if homework else [
            ('ru', 'Практика', 'Напишите HTML и сравните свой результат с образцом.'),
            ('uz', 'Amaliyot', 'HTML yozing va natijangizni namuna bilan solishtiring.'),
        ]
        for lang, label, summary in copy:
            topic = lesson[lang]['title'].split(' · ', 1)[1]
            ContentTranslation.objects.update_or_create(content=item, language=lang, defaults={
                'title': f'{position:02} · {label}. {topic}', 'summary': summary,
                'prerequisites': lesson[lang]['prerequisites'], 'objectives': summary,
            })
        for number, data in enumerate(tasks, 1):
            key = f'task-{number:02}'
            position = (number - 1) * 2
            self.block(item, position + 1, key + '-target', 'code', data['ru'], data['uz'], data['html'], data['css'])
            self.block(item, position + 2, key + '-instructions', 'theory',
                       '\n'.join(data['ru_steps']), '\n'.join(data['uz_steps']),
                       hint_ru=data.get('tags', ''), hint_uz=data.get('tags', ''))
        item.related.remove(*item.related.filter(subject__slug='html', kind='lesson'))
        item.related.add(*Content.objects.filter(slug__in=(lesson['slug'], 'html-reference')))
        self.stdout.write(self.style.SUCCESS(f'Installed {slug}: {len(tasks)} exercises RU/UZ'))

    @transaction.atomic
    def reference(self, options):
        if Content.objects.filter(slug='css-reference').exists():
            self.stdout.write('Preserved css-reference')
            return
        item = Content.objects.create(slug='css-reference', subject=Subject.objects.get(slug='css'), kind='reference', position=1, published=options['publish'])
        for lang, title, summary in [
            ('ru', 'CSS · Справочник', 'Свойства из пяти презентаций и дополнения занятий 7–16: объяснение, HTML, CSS и работающий результат.'),
            ('uz', 'CSS · Qo‘llanma', 'Beshta taqdimot xossalari va 7–16-dars qo‘shimchalari: tushuntirish, HTML, CSS va ishlaydigan natija.')]:
            ContentTranslation.objects.create(content=item, language=lang, title=title, summary=summary)
        for n, source in enumerate(ENTRIES, 1):
            self.block(item, n, source['key'], 'code', source['title']+'\n'+source['ru'], source['title']+'\n'+source['uz'], source['html'], source['css'], source['note_ru'], source['note_uz'])
        self.stdout.write(self.style.SUCCESS(f'Created css-reference: {len(ENTRIES)} entries RU/UZ'))

    @transaction.atomic
    def exercise(self, source, options):
        if Content.objects.filter(slug=source['slug']).exists():
            self.stdout.write(f"Preserved {source['slug']}")
            return
        item = Content.objects.create(slug=source['slug'], subject=Subject.objects.get(slug=source['subject']), kind='exercise', position=source['number'], published=options['publish'])
        for lang in ('ru', 'uz'):
            ContentTranslation.objects.create(content=item, language=lang, title=f"{source['number']:02} · {source['title_'+lang]}", summary=source[lang],
                prerequisites='После соответствующего занятия HTML/CSS.' if lang=='ru' else 'Tegishli HTML/CSS darsidan keyin.',
                objectives='Повторить образец и проверить результат по критериям.' if lang=='ru' else 'Namunani takrorlash va natijani mezonlar bilan tekshirish.')
        self.block(item, 1, 'target', 'code', 'Образец для повторения', 'Takrorlash uchun namuna', source['html'], source['css'])
        self.block(item, 2, 'starter', 'code', 'Начальный код', 'Boshlang‘ich kod', source['starter'], source['starter_css'])
        self.block(item, 3, 'instructions', 'theory', source['ru'], source['uz'], hint_ru=source['hint_ru'], hint_uz=source['hint_uz'])
        self.block(item, 4, 'criteria', 'theory', '\n'.join(source['criteria_ru']), '\n'.join(source['criteria_uz']))
        lesson = Content.objects.filter(slug=LESSONS[source['number']-1]['slug'], kind='lesson').first()
        if lesson:
            item.related.add(lesson)
        reference = Content.objects.filter(slug=source['subject']+'-reference').first()
        if reference:
            item.related.add(reference)
        self.stdout.write(self.style.SUCCESS(f"Created {source['slug']}: target, starter, instructions, criteria RU/UZ"))
