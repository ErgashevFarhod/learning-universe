from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.db import transaction

from learning.content.bulma_course import CDN, LESSONS, REFERENCE, TASKS
from learning.models import (
    BlockTranslation, Content, ContentTranslation, LessonBlock, Subject, TeacherTaskSolution,
)


def block(item, position, key, kind, ru, uz, code="", config=None, hint_ru="", hint_uz="", **fields):
    record = LessonBlock(content=item, position=position, key=key, kind=kind, code=code, config=config or {}, **fields)
    record.full_clean()
    record.save()
    BlockTranslation.objects.create(block=record, language="ru", text=ru, hint=hint_ru)
    BlockTranslation.objects.create(block=record, language="uz", text=uz, hint=hint_uz)


class Command(BaseCommand):
    help = "Install both Bulma lessons, their reference, and exercises with private solutions."

    def add_arguments(self, parser):
        parser.add_argument("--publish", action="store_true")

    @transaction.atomic
    def handle(self, *args, **options):
        call_command("seed_subjects", stdout=self.stdout)
        subject = Subject.objects.get(slug="bulma")
        published = options["publish"]
        lessons = {}
        for source in LESSONS:
            slug = source["slug"]
            item, created = Content.objects.get_or_create(
                slug=slug, defaults=dict(subject=subject, kind="lesson", position=source["position"], published=published),
            )
            lessons[slug] = item
            if not created:
                self.stdout.write(f"Preserved {slug}")
                continue
            for language in ("ru", "uz"):
                ContentTranslation.objects.create(content=item, language=language, **source[language])
            for position, entry in enumerate(source["blocks"], 1):
                block(item, position, **entry)
            self.stdout.write(f"Created {slug}: {len(source['blocks'])} screens RU/UZ")

        reference, created = Content.objects.get_or_create(
            slug="bulma-reference", defaults=dict(subject=subject, kind="reference", published=published),
        )
        if created:
            reference.related.add(*lessons.values())
            ContentTranslation.objects.create(content=reference, language="ru", title="Справочник Bulma",
                summary="Раскладка, элементы, меню, карточки и формы. Откройте класс, чтобы увидеть код и результат.")
            ContentTranslation.objects.create(content=reference, language="uz", title="Bulma qo‘llanmasi",
                summary="Joylashuv, elementlar, menyu, kartalar va formalar. Kod va natijani ko‘rish uchun klassni oching.")
            for position, (key, title, ru, uz, code) in enumerate(REFERENCE, 1):
                block(reference, position, key, "code", f"{title}\n{ru}", f"{title}\n{uz}", code=code)
            self.stdout.write(f"Created bulma-reference: {len(REFERENCE)} entries RU/UZ")
        else:
            self.stdout.write("Preserved bulma-reference")

        for task in TASKS:
            self.install_task(subject, task, lessons[task["lesson"]], published)

    def install_task(self, subject, task, lesson, published):
        item, created = Content.objects.get_or_create(
            slug=task["slug"], defaults=dict(subject=subject, kind="exercise", position=task["number"], published=published),
        )
        if not created:
            self.stdout.write(f"Preserved {item.slug}")
            return
        item.related.add(lesson)
        for lang, title in (("ru", task["title"]), ("uz", task["uz_title"])):
            ContentTranslation.objects.create(content=item, language=lang, title=f"{task['number']:02} · {title}", summary=task[lang])
        block(item, 1, "starter", "code", "Начальный HTML", "Boshlang‘ich HTML", code=task["starter"])
        block(item, 2, "task-01-instructions", "theory", task["ru"], task["uz"],
              hint_ru=task["hint"], hint_uz=task["uz_hint"])
        block(item, 3, "criteria", "theory", "\n".join(task["criteria"]), "\n".join(task["uz_criteria"]))
        css = task["css"]
        stylesheet = '\n  <link rel="stylesheet" href="styles.css">' if css else ""
        body = "\n".join("  " + line if line else "" for line in task["solution"].splitlines())
        code = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="stylesheet" href="{CDN}">{stylesheet}
  <title>Study project</title>
</head>
<body>
{body}
</body>
</html>"""
        solution = TeacherTaskSolution(content=item, task_key="task-01", code=code,
            files=[{"name": "styles.css", "code": css}] if css else [])
        solution.full_clean()
        solution.save()
        self.stdout.write(f"Created {item.slug}: RU/UZ with a private solution")
