from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from learning.models import Content, ContentTranslation, LessonBlock, BlockTranslation, Subject
from learning.content.html_reference import SLUG, ENTRIES, LEGACY_ENTRIES

class Command(BaseCommand):
    help = 'Install original bilingual HTML reference for local review; preserve editor changes.'
    def add_arguments(self, parser):
        parser.add_argument('--upgrade', action='store_true', help='Replace only unchanged revision-1 fixture blocks with revision 2.')
        parser.add_argument('--publish', action='store_true', help='Make the new reference available to approved users.')
    @transaction.atomic
    def handle(self, *args, **options):
        call_command('seed_subjects', stdout=self.stdout)
        existing = Content.objects.filter(slug=SLUG).first()
        if existing:
            if not options['upgrade']:
                self.stdout.write('Reference exists; editor changes and publication status preserved.'); return
            expected = {e[0]: e for e in LEGACY_ENTRIES}
            if set(existing.blocks.values_list('key', flat=True)) != set(expected):
                raise CommandError('Not an unchanged revision-1 reference. No changes made.')
            for block in existing.blocks.prefetch_related('translations'):
                key, title, ru, uz, code, note_ru, note_uz = expected[block.key]
                translations = {t.language:(t.text,t.hint) for t in block.translations.all()}
                if block.code != code or translations != {'ru':(title+'\n'+ru,note_ru),'uz':(title+'\n'+uz,note_uz)}:
                    raise CommandError('Editor changes detected. No changes made.')
            existing.blocks.all().delete()
            self.install_blocks(existing)
            self.stdout.write(self.style.SUCCESS(f'Updated to {len(ENTRIES)} separate entries.')); return
        item = Content.objects.create(slug=SLUG, subject=Subject.objects.get(slug='html'), kind='reference', position=1, published=options['publish'])
        for lang, title, summary in [
            ('ru', 'HTML · Справочник', 'От структуры страницы до формы. Основное из шести презентаций — с объяснением, кодом и результатом.'),
            ('uz', 'HTML · Qoʻllanma', 'Sahifa tuzilishidan formagacha. Oltita taqdimotdagi asosiy mavzular — tushuntirish, kod va natija bilan.')]:
            ContentTranslation.objects.create(content=item, language=lang, title=title, summary=summary)
        self.install_blocks(item)
        self.stdout.write(self.style.SUCCESS(f'Created HTML reference: {len(ENTRIES)} entries, RU/UZ.'))

    def install_blocks(self, item):
        for position, (key, title, ru, uz, code, note_ru, note_uz) in enumerate(ENTRIES, 1):
            block = LessonBlock(content=item, key=key, kind='code', position=position, code=code)
            block.full_clean(); block.save()
            for lang, text, hint in [('ru', ru, note_ru), ('uz', uz, note_uz)]:
                BlockTranslation.objects.create(block=block, language=lang, text=title+'\n'+text, hint=hint)

