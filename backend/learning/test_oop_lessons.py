import json
import subprocess
import sys
from io import StringIO
from copy import deepcopy
from django.test import TestCase, SimpleTestCase
from django.contrib.auth.models import User
from django.core.management import call_command
from django.core.exceptions import ValidationError
from .models import Content, AccessRequest
from .content.oop_course import LESSONS
from .content.oop.shop import SHOP_CLASSES
from .oop_content import validate_config


class OopExampleTests(SimpleTestCase):
    def test_all_trusted_author_examples_run_and_match_output(self):
        # Only repository-authored fixtures are executed, never DB or learner input.
        count = 0
        for lesson in LESSONS:
            for block in lesson['blocks']:
                if not block['code'] or block['config'].get('task_slug'):
                    continue
                with self.subTest(lesson=lesson['number'], block=block['key']):
                    result = subprocess.run([sys.executable, '-I', '-c', block['code']], capture_output=True, text=True, timeout=5)
                    if block['config'].get('expected_error'):
                        self.assertNotEqual(result.returncode,0)
                        self.assertIn(block['config']['expected_error'],result.stderr)
                        count += 1
                        continue
                    self.assertEqual(result.returncode, 0, result.stderr)
                    if 'output' in block['config']:
                        self.assertEqual(result.stdout, block['config']['output'])
                    count += 1
        self.assertGreaterEqual(count, 20)

    def test_shop_validation_independence_snapshot_and_no_partial_changes(self):
        assertions = '''
book = PhysicalProduct("Book", 15000)
course = DigitalProduct("Course", 50000)
for value in (-1, "15", True, 1.5):
    try:
        book.price = value
    except (TypeError, ValueError):
        pass
    else:
        raise AssertionError("invalid price accepted")
    assert book.price == 15000
free = Product("Free", 0)
assert free.price == 0
first, second = Cart(), Cart()
for qty in (0, -2, True, "2", 1.5):
    try:
        first.add(book, qty)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid quantity accepted")
    assert first.items == []
first.add(book, 2)
first.add(course, 1)
assert first.total() == 90000 and second.items == []
assert first.total() == 90000 and len(first.items) == 2
order = first.checkout()
assert first.items == [] and order.total() == 90000
book.price = 17000
book.name = "Updated"
assert order.total() == 90000 and order.lines[0]["name"] == "Book"
try:
    first.checkout()
except ValueError:
    pass
else:
    raise AssertionError("empty checkout accepted")
# An order owns copied primitive values rather than the caller's dictionaries.
lines = [{"name":"X", "unit_price":10, "quantity":2, "unit_shipping":0}]
other = Order(lines)
lines[0]["unit_price"] = 50
assert other.total() == 20
# Repeated add intentionally keeps two rows; totals still add correctly.
second.add(book, 1)
second.add(book, 2)
assert len(second.items) == 2 and second.total() == 66000
'''
        result = subprocess.run([sys.executable, '-I', '-c', SHOP_CLASSES + '\n' + assertions], capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_trace_schema_rejects_malformed_or_missing_translations(self):
        trace = next(b['config'] for b in LESSONS[1]['blocks'] if b['key']=='trace')
        validate_config(trace)
        for invalid in ([], {'output':42}, {'steps':[]}, {'steps':[{},{}]}):
            with self.assertRaises(ValidationError):
                validate_config(invalid)
        malformed = deepcopy(trace)
        malformed['steps'][0]['label_uz'] = ''
        with self.assertRaises(ValidationError):
            validate_config(malformed)


class OopLessonTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_oop_lessons', publish=True, stdout=StringIO())
        cls.user = User.objects.create_user('oop-learner')
        AccessRequest.objects.create(user=cls.user, status='approved')

    def setUp(self):
        self.client.force_login(self.user)

    def test_five_bilingual_lessons_four_tabs_and_private_answers(self):
        self.assertEqual([d['number'] for d in LESSONS], list(range(41,46)))
        items = self.client.get('/api/content/?subject=oop&kind=lesson&lang=uz').json()['items']
        self.assertEqual([d['slug'] for d in items], [d['slug'] for d in LESSONS])
        for lesson in LESSONS:
            url = f"/api/content/{lesson['slug']}/"
            ru = self.client.get(url+'?lang=ru')
            uz = self.client.get(url+'?lang=uz')
            self.assertEqual(ru.status_code,200)
            self.assertEqual(uz.status_code,200)
            self.assertIn('no-store', ru.headers['Cache-Control'])
            self.assertNotIn('correct_answer', ru.content.decode())
            self.assertNotEqual(ru.json()['title'],uz.json()['title'])
            self.assertEqual([b['code'] for b in ru.json()['blocks']], [b['code'] for b in uz.json()['blocks']])
            self.assertEqual(len(ru.json()['blocks']),len(lesson['blocks']))
            self.assertIn('theory',{b['kind'] for b in ru.json()['blocks']})
            self.assertIn('practice',{b['kind'] for b in ru.json()['blocks']})
            for language in ('ru','uz'):
                self.assertTrue(all(b[language].strip() for b in lesson['blocks']))
                for block in lesson['blocks']:
                    if block['kind'] == 'practice':
                        response = self.client.post(url+f"answer/{block['key']}/",json.dumps({'answer':block['correct_answer'],'language':language}),content_type='application/json')
                        self.assertEqual(response.status_code,200)
                        self.assertTrue(response.json()['correct'])
            check_key=next(b['key'] for b in lesson['blocks'] if b['kind']=='practice')
            wrong = self.client.post(url+f'answer/{check_key}/',json.dumps({'answer':'999999'}),content_type='application/json')
            self.assertFalse(wrong.json()['correct'])

    def test_guest_revocation_and_draft_rechecked(self):
        url = '/api/content/oop-class-instance/'
        answer = url+'answer/workshop/'
        self.client.logout()
        self.assertEqual(self.client.get(url).status_code,403)
        self.client.force_login(self.user)
        AccessRequest.objects.filter(user=self.user).update(status='revoked')
        self.assertEqual(self.client.get(url).status_code,403)
        self.assertEqual(self.client.post(answer,json.dumps({'answer':'3'}),content_type='application/json').status_code,403)
        AccessRequest.objects.filter(user=self.user).update(status='approved')
        Content.objects.filter(slug='oop-class-instance').update(published=False)
        self.assertEqual(self.client.get(url).status_code,404)

    def test_bad_trace_or_incomplete_translation_fails_closed(self):
        item = Content.objects.get(slug='oop-methods-state')
        trace = item.blocks.get(key='trace')
        trace.config={'steps':[]}
        with self.assertRaises(ValidationError): trace.full_clean()
        trace.save()
        self.assertEqual(self.client.get('/api/content/oop-methods-state/').status_code,404)
        other = Content.objects.get(slug='oop-methods-state')
        other.blocks.first().translations.filter(language='uz').delete()
        self.assertEqual(self.client.get('/api/content/oop-methods-state/?lang=uz').status_code,404)

    def test_resume_preserves_edits_and_default_new_lessons_are_drafts(self):
        item = Content.objects.get(slug='oop-methods-state')
        translation = item.translations.get(language='ru')
        translation.title = 'Teacher revision'
        translation.save()
        before = list(item.blocks.values('key','code','config'))
        call_command('seed_oop_lessons',lesson=42,publish=True,stdout=StringIO())
        translation.refresh_from_db()
        self.assertEqual(translation.title,'Teacher revision')
        self.assertEqual(list(item.blocks.values('key','code','config')),before)
        Content.objects.get(slug='oop-inheritance').delete()
        call_command('seed_oop_lessons',lesson=44,stdout=StringIO())
        self.assertFalse(Content.objects.get(slug='oop-inheritance').published)
        self.assertEqual(Content.objects.filter(subject__slug='oop').count(),5)

    def test_config_public_allowlist_and_subject_boundary(self):
        item = Content.objects.get(slug='oop-methods-state')
        trace = item.blocks.get(key='trace')
        trace.config['correct_answer']='private'
        trace.save()
        self.assertNotIn('private',self.client.get('/api/content/oop-methods-state/').content.decode())
        from .models import Subject
        item.subject = Subject.objects.get(slug='python')
        item.save()
        with self.assertRaises(ValidationError): trace.full_clean()
