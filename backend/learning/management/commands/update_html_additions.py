"""Install the 2026-11-14 HTML additions into the local database.

Scoped: lessons 02/03/05 get their new screens, lesson 03 its new title, the
HTML reference its six new entries, and lesson 03 practice/homework two new
tasks each. Every other screen, task and teacher edit is left untouched.
A one-time JSON backup of the affected records is written first.
"""
from django.conf import settings
from django.core import serializers
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from learning.content.html_reference import ENTRIES, SLUG as REFERENCE
from learning.content.web.html_additions import FORMATTING, LINK_ADDITIONS, LOGIN, SEMANTIC, TEXT_ADDITIONS
from learning.content.web.html_homework import HOMEWORK
from learning.content.web.html_practice import PRACTICE
from learning.content.web.html_revision import HTML_LESSONS
from learning.models import BlockTranslation, Content, ContentTranslation, LessonBlock

LANGUAGES = ('ru', 'uz')
NEW_KEYS = {b['key'] for b in (*FORMATTING, *LINK_ADDITIONS, *LOGIN, *SEMANTIC, *(b for _, b in TEXT_ADDITIONS))}
LESSONS = ('html-text', 'html-paths', 'html-forms')
TASKS = {'html-task-paths': (3, 5), 'html-homework-paths': (3, 4)}


class Command(BaseCommand):
    help = 'Add text formatting, comments, target, semantic layout and login form to HTML lessons 02/03/05.'

    @transaction.atomic
    def handle(self, *args, **options):
        slugs = (*LESSONS, REFERENCE, *TASKS)
        items = {c.slug: c for c in Content.objects.select_for_update().filter(slug__in=slugs)}
        if set(items) != set(slugs):
            raise CommandError(f'Missing content: {sorted(set(slugs) - set(items))}')
        self.backup(items.values())
        changed = 0
        sources = {lesson['slug']: lesson for lesson in HTML_LESSONS}
        for slug in LESSONS:
            changed += self.lesson(items[slug], sources[slug])
        changed += self.reference(items[REFERENCE])
        for slug, numbers in TASKS.items():
            changed += self.tasks(items[slug], slug, numbers, sources['html-paths'])
        self.stdout.write(self.style.SUCCESS(f'HTML additions: {changed} records added or updated.'))

    def shift_from(self, item, position):
        for block in item.blocks.filter(position__gte=position).order_by('-position'):
            block.position += 1
            block.save(update_fields=['position'])

    def create(self, item, position, data, kind=None):
        self.shift_from(item, position)
        block = LessonBlock(content=item, position=position, key=data['key'], kind=kind or data['kind'],
                            code=data.get('code', ''), config=data.get('config', {}),
                            visualization=data.get('visualization', ''), correct_answer=data.get('correct_answer', ''))
        block.full_clean()
        block.save()
        for lang in LANGUAGES:
            BlockTranslation.objects.create(block=block, language=lang, text=data[lang], hint=data.get('hint_' + lang, ''))

    def lesson(self, item, source):
        changed = 0
        keys = [b['key'] for b in source['blocks']]
        for index, data in enumerate(source['blocks']):
            installed = {b.key: b for b in item.blocks.all()}
            if data['key'] in installed:
                if data['key'] in NEW_KEYS:
                    changed += self.sync(installed[data['key']], data)
                continue
            if data['key'] not in NEW_KEYS:
                raise CommandError(f'{item.slug}: unexpected missing screen {data["key"]}')
            previous = next((installed[k] for k in reversed(keys[:index]) if k in installed), None)
            self.create(item, previous.position + 1 if previous else 1, data)
            changed += 1
        if item.slug == 'html-paths':
            summary = next(b for b in source['blocks'] if b['key'] == 'summary')
            for tr in BlockTranslation.objects.filter(block__content=item, block__key='summary'):
                if tr.text != summary[tr.language]:
                    tr.text = summary[tr.language]
                    tr.save(update_fields=['text'])
                    changed += 1
            for tr in item.translations.all():
                fields = {k: source[tr.language][k] for k in ('title', 'summary', 'objectives')}
                if any(getattr(tr, k) != v for k, v in fields.items()):
                    for k, v in fields.items():
                        setattr(tr, k, v)
                    tr.save(update_fields=list(fields))
                    changed += 1
        return changed

    def sync(self, block, data):
        """Keep screens added by this change equal to their source."""
        changed = 0
        fields = ('kind', 'code', 'config', 'visualization', 'correct_answer')
        if any(getattr(block, f) != data.get(f, '' if f != 'config' else {}) for f in fields):
            for f in fields:
                setattr(block, f, data.get(f, '' if f != 'config' else {}))
            block.full_clean()
            block.save(update_fields=list(fields))
            changed += 1
        for tr in block.translations.all():
            hint = data.get('hint_' + tr.language, '')
            if tr.text != data[tr.language] or tr.hint != hint:
                tr.text, tr.hint = data[tr.language], hint
                tr.save(update_fields=['text', 'hint'])
                changed += 1
        return changed

    def reference(self, item):
        changed = 0
        keys = [e[0] for e in ENTRIES]
        for index, (key, title, ru, uz, code, note_ru, note_uz) in enumerate(ENTRIES):
            installed = {b.key: b for b in item.blocks.all()}
            if key in installed:
                continue
            previous = next(installed[k] for k in reversed(keys[:index]) if k in installed)
            self.create(item, previous.position + 1, dict(key=key, kind='code', code=code,
                        ru=title + '\n' + ru, uz=title + '\n' + uz, hint_ru=note_ru, hint_uz=note_uz))
            changed += 1
        return changed

    def tasks(self, item, slug, numbers, lesson):
        changed = 0
        tasks = dict(PRACTICE + HOMEWORK)[slug]
        for number in numbers:
            data = tasks[number - 1]
            prefix = f'task-{number:02}'
            target = item.blocks.get(key=prefix + '-target')
            config = {'css': data['css']} if data['css'] else {}
            texts = {'ru': data['ru'], 'uz': data['uz']}
            if target.code != data['html'] or target.config != config or any(
                    t.text != texts[t.language] for t in target.translations.all()):
                target.code, target.config = data['html'], config
                target.full_clean()
                target.save(update_fields=['code', 'config'])
                for tr in target.translations.all():
                    tr.text = texts[tr.language]
                    tr.save(update_fields=['text'])
                changed += 1
            steps = {'ru': '\n'.join(data['ru_steps']), 'uz': '\n'.join(data['uz_steps'])}
            for tr in BlockTranslation.objects.filter(block__content=item, block__key=prefix + '-instructions'):
                if tr.text != steps[tr.language]:
                    tr.text = steps[tr.language]
                    tr.save(update_fields=['text'])
                    changed += 1
        for tr in ContentTranslation.objects.filter(content=item):
            head, _ = tr.title.split('. ', 1)
            title = f"{head}. {lesson[tr.language]['title'].split(' · ', 1)[1]}"
            if tr.title != title:
                tr.title = title
                tr.save(update_fields=['title'])
                changed += 1
        return changed

    def backup(self, items):
        folder = settings.BASE_DIR / 'local-backups'
        folder.mkdir(exist_ok=True)
        records = []
        for item in items:
            records.extend([item, *item.translations.all()])
            for block in item.blocks.all():
                records.extend([block, *block.translations.all()])
        try:
            with (folder / 'html-before-text-semantic-additions.json').open('x', encoding='utf-8') as out:
                serializers.serialize('json', records, ensure_ascii=False, indent=2, stream=out)
        except FileExistsError:
            pass
