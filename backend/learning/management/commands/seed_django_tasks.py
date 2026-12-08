from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from learning.content.django.tasks import tasks
from learning.models import BlockTranslation, Content, ContentTranslation, LessonBlock, Subject, TeacherTaskSolution


class Command(BaseCommand):
    help = "Install missing Django tasks and their separate teacher solutions."

    def add_arguments(self, parser):
        parser.add_argument("--lesson", type=int, choices=range(1, 48))

    def handle(self, *args, **options):
        subject = Subject.objects.get(slug="django")
        for source in tasks():
            if options["lesson"] in (None, source["number"]):
                self.install(subject, source)

    @transaction.atomic
    def install(self, subject, source):
        number = source["number"]
        slug = f"django-lesson-{number:02}-tasks"
        if Content.objects.filter(slug=slug).exists():
            self.stdout.write(f"Preserved {slug}")
            return
        lesson = Content.objects.filter(subject=subject, slug=source["lesson"]["slug"], published=True).first()
        if not lesson:
            raise CommandError("Publish the matching lesson with seed_django_lessons first.")
        item = Content.objects.create(slug=slug, subject=subject, kind="exercise", position=number, published=True)
        item.related.add(lesson)
        primary, *additional = source["files"]
        key = "task-01"
        block = LessonBlock(content=item, position=1, key=f"{key}-instructions", kind="theory", config={"file": primary["name"]})
        block.full_clean()
        block.save()
        for lang, summary in (
            ("ru", "Решите задачу в отдельной копии проекта этого занятия. Проверяйте результат своим браузером или Django-тестом."),
            ("uz", "Masalani shu dars loyihasining alohida nusxasida yeching. Natijani brauzerda yoki Django testi bilan tekshiring."),
        ):
            ContentTranslation.objects.create(content=item, language=lang, title=source["lesson"][lang]["title"], summary=summary)
            BlockTranslation.objects.create(block=block, language=lang, text=source[lang])
        solution = TeacherTaskSolution(content=item, task_key=key, code=primary["code"], files=additional)
        solution.full_clean()
        solution.save()
        self.stdout.write(f"Created {slug}, RU/UZ with a private solution")
