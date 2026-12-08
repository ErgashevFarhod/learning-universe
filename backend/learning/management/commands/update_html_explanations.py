"""Install the short RU/UZ explanations on the existing HTML lessons."""

from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from learning.content.web.html_revision import HTML_LESSONS
from learning.content.web_intro import LESSON as ORIENTATION
from learning.models import BlockTranslation, Content, LessonBlock

LANGUAGES = ('ru', 'uz')


class Command(BaseCommand):
    help = 'Update HTML lesson 00–06 explanations and their visual examples.'

    @transaction.atomic
    def handle(self, *args, **options):
        sources = {lesson['slug']: lesson for lesson in (ORIENTATION, *HTML_LESSONS)}
        lessons = Content.objects.select_for_update().filter(
            subject__slug='html', kind='lesson', slug__in=sources,
        ).prefetch_related('translations', 'blocks__translations')
        pending = []
        for item in lessons:
            source = sources[item.slug]
            installed = {block.key: block for block in item.blocks.all()}
            source_keys = {block['key'] for block in source['blocks']}
            missing = source_keys - installed.keys()
            if missing - {'lists'}:
                raise CommandError(f'{item.slug} is missing {sorted(missing)}. Apply update_html_course first.')
            for data in source['blocks']:
                block = installed.get(data['key'])
                translations = {t.language: t for t in block.translations.all()} if block else {}
                if block is None or any(getattr(block, field) != data[field] for field in ('code', 'config')) or any(
                    lang not in translations or translations[lang].text != data[lang] for lang in LANGUAGES
                ):
                    pending.append((item, block, translations, data))
        if not pending:
            self.stdout.write('HTML explanations already current.')
            return

        self.backup(lessons)
        for item, block, translations, source in pending:
            if block is None:
                self.insert_lists(item, source)
                continue
            if block.code != source['code'] or block.config != source['config']:
                block.code = source['code']
                block.config = source['config']
                block.full_clean()
                block.save(update_fields=['code', 'config'])
            for lang in LANGUAGES:
                if lang not in translations:
                    BlockTranslation.objects.create(block=block, language=lang, text=source[lang], hint=source['hint_'+lang])
                elif translations[lang].text != source[lang]:
                    translations[lang].text = source[lang]
                    translations[lang].save(update_fields=['text'])
        for item in lessons:
            if item.slug == ORIENTATION['slug']:
                for translation in item.translations.all():
                    fields = ORIENTATION[translation.language]
                    for key, value in fields.items():
                        setattr(translation, key, value)
                    translation.save(update_fields=list(fields))
        self.stdout.write(self.style.SUCCESS(f'Updated {len(pending)} HTML screens RU/UZ.'))

    def insert_lists(self, item, source):
        position = item.blocks.get(key='unordered').position
        for block in item.blocks.filter(position__gte=position).order_by('-position'):
            block.position += 1
            block.save(update_fields=['position'])
        block = LessonBlock(content=item, key='lists', position=position, **{
            field: source[field] for field in ('kind', 'code', 'config', 'visualization', 'correct_answer')
        })
        block.full_clean()
        block.save()
        for lang in LANGUAGES:
            BlockTranslation.objects.create(block=block, language=lang, text=source[lang])

    def backup(self, lessons):
        folder = settings.BASE_DIR / 'local-backups'
        folder.mkdir(exist_ok=True)
        records = []
        for lesson in lessons:
            records.extend([lesson, *lesson.translations.all()])
            for block in lesson.blocks.all():
                records.extend([block, *block.translations.all()])
        try:
            with (folder / 'html-before-short-explanations.json').open('x', encoding='utf-8') as backup:
                serializers.serialize('json', records, stream=backup, ensure_ascii=False, indent=2)
        except FileExistsError:
            pass
