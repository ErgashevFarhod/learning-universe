from io import StringIO
from django.test import TestCase
from django.core.management import call_command
from django.contrib.auth.models import User
from .models import Content, AccessRequest
from .content.css_reference import ENTRIES
from .content.web_exercises import TASKS
from .content.web.html_homework import HOMEWORK
from .content.web.html_practice import PRACTICE
from .content.web.html_revision import HTML_LESSONS


class WebResourceTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_html_reference', publish=True, stdout=StringIO())
        call_command('seed_web_lessons', publish=True, stdout=StringIO())
        call_command('seed_web_resources', publish=True, stdout=StringIO())
        cls.user = User.objects.create_user('resource-reader')
        AccessRequest.objects.create(user=cls.user, status='approved')

    def setUp(self):
        self.client.force_login(self.user)

    def test_all_resources_have_bilingual_content_and_examples(self):
        self.assertEqual(len(ENTRIES), 41)
        for source in (task for task in TASKS if task['subject'] == 'css'):
            for language in ('ru', 'uz'):
                with self.subTest(task=source['slug'], language=language):
                    response = self.client.get(f"/api/content/{source['slug']}/?lang={language}")
                    self.assertEqual(response.status_code, 200)
                    data = response.json()
                    blocks = {b['key']: b for b in data['blocks']}
                    self.assertEqual(set(blocks), {'target', 'starter', 'instructions', 'criteria'})
                    self.assertTrue(blocks['target']['code'])
                    self.assertEqual(blocks['instructions']['text'], source[language])
                    self.assertGreaterEqual(len(blocks['criteria']['text'].splitlines()), 3)
                    self.assertTrue(data['related'])
                    self.assertNotIn('correct_answer', response.content.decode())
        for language in ('ru', 'uz'):
            data = self.client.get(f'/api/content/css-reference/?lang={language}').json()
            self.assertEqual(len(data['blocks']), len(ENTRIES))
            self.assertTrue(all(b['config']['css'] and b['code'] and b['hint'] for b in data['blocks']))
        for subject, count in [('html', 6), ('css', 10)]:
            self.assertEqual(len(self.client.get(f'/api/content/?subject={subject}&kind=exercise&lang=uz').json()['items']), count)

    def test_html_practice_contains_five_localized_targets_and_one_lesson(self):
        for (slug, tasks), lesson in zip(PRACTICE, HTML_LESSONS):
            for language in ('ru', 'uz'):
                with self.subTest(slug=slug, language=language):
                    data = self.client.get(f'/api/content/{slug}/?lang={language}').json()
                    self.assertEqual([item['slug'] for item in data['related']], [lesson['slug']])
                    self.assertEqual(len(data['blocks']), 10)
                    for number, task in enumerate(tasks, 1):
                        target, instructions = data['blocks'][(number - 1) * 2:number * 2]
                        self.assertEqual(target['key'], f'task-{number:02}-target')
                        self.assertEqual(target['code'], task['html'])
                        self.assertEqual(instructions['text'].splitlines(), list(task[f'{language}_steps']))

    def test_html_catalog_shows_only_homework_and_each_lesson_has_distinct_practice(self):
        practice_codes = {task['html'] for _, tasks in PRACTICE for task in tasks}
        for language, label in [('ru', 'Домашнее задание'), ('uz', 'Uy vazifasi')]:
            listing = self.client.get(f'/api/content/?subject=html&kind=exercise&lang={language}').json()
            self.assertEqual([entry['slug'] for entry in listing['items']], [slug for slug, _ in HOMEWORK])
            for (slug, tasks), lesson in zip(HOMEWORK, HTML_LESSONS, strict=True):
                with self.subTest(slug=slug, language=language):
                    response = self.client.get(f'/api/content/{slug}/?lang={language}')
                    self.assertEqual(response.status_code, 200)
                    data = response.json()
                    self.assertIn(label, data['title'])
                    self.assertEqual([item['slug'] for item in data['related']], [lesson['slug']])
                    self.assertEqual(len(tasks), 5)
                    self.assertEqual(len(data['blocks']), 10)
                    for task, target, instructions in zip(tasks, data['blocks'][::2], data['blocks'][1::2], strict=True):
                        self.assertNotIn(target['code'], practice_codes)
                        self.assertEqual(target['text'], task[language])
                        self.assertEqual(target['code'], task['html'])
                        self.assertEqual(instructions['text'].splitlines(), list(task[f'{language}_steps']))

    def test_repeat_install_preserves_teacher_changes_and_lessons(self):
        item = Content.objects.get(slug='css-reference')
        title = item.translations.get(language='ru')
        title.title = 'Teacher reference'; title.save()
        block = Content.objects.get(slug='html-task-table').blocks.get(key='task-01-target')
        block.code = '<p>Teacher edit</p>'; block.save()
        homework = Content.objects.get(slug='html-homework-tables').blocks.get(key='task-01-target')
        homework.code = '<p>Edited homework</p>'; homework.save()
        call_command('seed_html_homework', publish=True, stdout=StringIO())
        homework.refresh_from_db()
        self.assertEqual(homework.code, '<p>Edited homework</p>')
        before = list(Content.objects.filter(kind='lesson').values('slug', 'updated_at'))
        call_command('seed_web_resources', publish=True, stdout=StringIO())
        title.refresh_from_db(); block.refresh_from_db()
        self.assertEqual(title.title, 'Teacher reference')
        self.assertEqual(block.code, '<p>Teacher edit</p>')
        self.assertEqual(Content.objects.filter(kind='exercise').count(), 22)
        self.assertEqual(list(Content.objects.filter(kind='lesson').values('slug', 'updated_at')), before)

    def test_private_resources_and_revocation(self):
        urls = ['/api/content/css-reference/', '/api/content/html-task-form/', '/api/content/html-homework-fields/', '/api/content/?subject=html&kind=exercise', '/api/content/?subject=css&kind=exercise']
        AccessRequest.objects.filter(user=self.user).update(status='revoked')
        for url in urls:
            self.assertEqual(self.client.get(url).status_code, 403)
        self.client.logout()
        for url in urls:
            self.assertEqual(self.client.get(url).status_code, 403)

    def test_drafts_and_missing_translation_fail_closed(self):
        item = Content.objects.get(slug='css-task-flex')
        item.published = False; item.save()
        self.assertEqual(self.client.get('/api/content/css-task-flex/').status_code, 404)
        item = Content.objects.get(slug='css-reference')
        item.blocks.first().translations.filter(language='uz').delete()
        self.assertEqual(self.client.get('/api/content/css-reference/?lang=ru').status_code, 404)
