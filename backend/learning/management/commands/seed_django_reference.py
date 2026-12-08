from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from learning.content.django.lessons import LESSONS
from learning.models import BlockTranslation, Content, ContentTranslation, LessonBlock, Subject


class Command(BaseCommand):
    help = "Install the bilingual Django reference, preserving existing edits."

    @transaction.atomic
    def handle(self, *args, **options):
        slug = "django-reference"
        if Content.objects.filter(slug=slug).exists():
            self.stdout.write(f"Preserved {slug}")
            return
        subject = Subject.objects.get(slug="django")
        item = Content.objects.create(slug=slug, subject=subject, kind="reference", published=True)
        for lang, title, summary in (
            ("ru", "Справочник Django", "Команды, шаблоны, запросы, формы, доступ и тесты. В каждом примере есть ссылка на занятие с полным проектом."),
            ("uz", "Django qo‘llanmasi", "Buyruqlar, shablonlar, so‘rovlar, formalar, huquqlar va testlar. Har namunada to‘liq loyihali dars havolasi bor."),
        ):
            ContentTranslation.objects.create(content=item, language=lang, title=title, summary=summary)
        entries = (Path(__file__).parents[2] / "content/django/reference.txt").read_text(encoding="utf-8").splitlines()
        linked = set()
        for position, entry in enumerate(entries, 1):
            key, number, title, ru, uz, code = entry.split("¦")
            lesson_slug = LESSONS[int(number) - 1]["slug"]
            if lesson_slug not in linked:
                lesson = Content.objects.filter(subject=subject, slug=lesson_slug, published=True).first()
                if not lesson:
                    raise CommandError("Publish the Django lessons before installing the reference.")
                item.related.add(lesson)
                linked.add(lesson_slug)
            block = LessonBlock(
                content=item, key=key, kind="code", position=position,
                code=code.replace("\\n", "\n"), config={"lesson_slug": lesson_slug},
            )
            block.full_clean()
            block.save()
            for language, explanation in (("ru", ru), ("uz", uz)):
                BlockTranslation.objects.create(block=block, language=language, text=f"{title}\n\n{explanation}")
        self.stdout.write(f"Created {slug}: {len(entries)} entries, RU/UZ")
