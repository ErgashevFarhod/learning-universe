import json
from django.test import TestCase,Client
from django.contrib.auth.models import User
from .models import AccessRequest,Subject,Content,ContentTranslation

class AccessTests(TestCase):
    def setUp(self):
        self.user=User.objects.create_user('learner',password='Complex-learning-238!')
        self.access=AccessRequest.objects.create(user=self.user)
        subject=Subject.objects.create(slug='python',title_ru='Python',title_uz='Python',position=4)
        self.lesson=Content.objects.create(slug='lists',subject=subject,kind='lesson',published=True)
        ContentTranslation.objects.create(content=self.lesson,language='ru',title='Списки')
        ContentTranslation.objects.create(content=self.lesson,language='uz',title='Roʻyxatlar')
        self.url='/api/content/?subject=python&kind=lesson&lang=uz'
    def test_guest_pending_approved_revoked(self):
        self.assertEqual(self.client.get(self.url).status_code,403)
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(self.url).status_code,403)
        self.access.status='approved';self.access.save()
        self.assertEqual(self.client.get(self.url).json()['items'][0]['title'],'Roʻyxatlar')
        self.access.status='revoked';self.access.save()
        self.assertEqual(self.client.get(self.url).status_code,403)
    def test_drafts_hidden(self):
        self.access.status='approved';self.access.save();self.client.force_login(self.user)
        self.lesson.published=False;self.lesson.save()
        self.assertEqual(self.client.get(self.url).json()['items'],[])
    def test_open_registration_disabled(self):
        response=self.client.post('/api/register/',json.dumps({'username':'newlearner','password':'Learning-strong-382!','is_staff':'true'}),content_type='application/json')
        self.assertEqual(response.status_code,403)
        self.assertFalse(User.objects.filter(username='newlearner').exists())
        self.assertEqual(self.client.post('/api/auth/google/start/').status_code,404)
        self.assertEqual(self.client.get('/api/auth/google/callback/').status_code,404)
    def test_csrf_required_and_valid_token_works(self):
        client=Client(enforce_csrf_checks=True)
        self.assertEqual(client.post('/api/login/',{}).status_code,403)
        token=client.get('/api/session/').json()['csrfToken']
        response=client.post('/api/login/',json.dumps({'username':'learner','password':'Complex-learning-238!'}),content_type='application/json',HTTP_X_CSRFTOKEN=token)
        self.assertEqual(response.status_code,200)
    def test_invalid_json_and_rate_limit(self):
        self.assertEqual(self.client.post('/api/login/','[]',content_type='application/json').status_code,400)
        for _ in range(20): response=self.client.post('/api/login/','{}',content_type='application/json')
        self.assertEqual(response.status_code,429)
    def test_admin_forbidden_to_student(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.get('/admin/learning/accessrequest/').status_code,302)

from django.core.management import call_command
from django.core.exceptions import ValidationError
from io import StringIO
from contextlib import redirect_stdout
from .models import LessonBlock,BlockTranslation
from .content.list_index import BLOCKS,SLUG

class LessonTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_example_lesson',stdout=StringIO())
        cls.lesson=Content.objects.get(slug=SLUG)
        cls.lesson.published=True;cls.lesson.save()
        cls.user=User.objects.create_user('lesson-student',password='Learning-demo-428!')
        cls.access=AccessRequest.objects.create(user=cls.user,status='approved')
    def setUp(self):
        self.client.force_login(self.user)
        self.url=f'/api/content/{SLUG}/'
        self.answer=self.url+'answer/negative-index/'
    def test_detail_bilingual_ordered_and_no_answer_leak(self):
        ru=self.client.get(self.url+'?lang=ru')
        uz=self.client.get(self.url+'?lang=uz').json()
        self.assertEqual(ru.status_code,200)
        self.assertIn('no-store',ru.headers['Cache-Control'])
        data=ru.json()
        self.assertEqual(data['slug'],uz['slug'])
        self.assertNotEqual(data['title'],uz['title'])
        self.assertEqual(data['blocks'][0]['key'],'address')
        self.assertEqual(len(data['blocks']),10)
        self.assertTrue(data['is_example'])
        self.assertNotIn('correct_answer',ru.content.decode())
        self.assertEqual(data['blocks'][4]['code'],uz['blocks'][4]['code'])
    def test_detail_and_answers_recheck_access(self):
        for access in ['pending','rejected','revoked']:
            AccessRequest.objects.filter(user=self.user).update(status=access)
            self.assertEqual(self.client.get(self.url).status_code,403)
            self.assertEqual(self.client.post(self.answer,json.dumps({'answer':'-2'}),content_type='application/json').status_code,403)
        self.client.logout()
        self.assertEqual(self.client.get(self.url).status_code,403)
    def test_answer_validation_correct_wrong_and_unpublished(self):
        for value,expected in [('-2',True),('2',False),('-1',False)]:
            r=self.client.post(self.answer,json.dumps({'answer':value,'language':'uz'}),content_type='application/json')
            self.assertEqual(r.status_code,200);self.assertEqual(r.json()['correct'],expected)
            if not expected:self.assertIn('Lola',r.json()['hint'])
        for value in ['2.0','NaN','1+1','', '1234567']:
            self.assertEqual(self.client.post(self.answer,json.dumps({'answer':value}),content_type='application/json').status_code,400)
        self.lesson.published=False;self.lesson.save()
        self.assertEqual(self.client.get(self.url).status_code,404)
        self.assertEqual(self.client.post(self.answer,json.dumps({'answer':'-2'}),content_type='application/json').status_code,404)
    def test_missing_translation_fails_closed(self):
        BlockTranslation.objects.filter(block__content=self.lesson,language='uz').first().delete()
        self.assertEqual(self.client.get(self.url+'?lang=ru').status_code,404)
        self.assertEqual(self.client.get(self.url+'?lang=uz').status_code,404)
    def test_answer_csrf(self):
        client=Client(enforce_csrf_checks=True);client.force_login(self.user)
        self.assertEqual(client.post(self.answer,json.dumps({'answer':'-2'}),content_type='application/json').status_code,403)
        token=client.get('/api/session/').json()['csrfToken']
        self.assertTrue(client.post(self.answer,json.dumps({'answer':'-2'}),content_type='application/json',HTTP_X_CSRFTOKEN=token).json()['correct'])
    def test_invalid_language_unknown_block_and_visualization_config(self):
        self.assertEqual(self.client.get(self.url+'?lang=en').status_code,400)
        self.assertEqual(self.client.post(self.url+'answer/missing/',json.dumps({'answer':'0'}),content_type='application/json').status_code,404)
        block=self.lesson.blocks.get(key='list-explorer');block.config={'items':[]}
        with self.assertRaises(ValidationError):block.full_clean()
        block.visualization='arbitrary-script'
        with self.assertRaises(ValidationError):block.full_clean()
    def test_seed_preserves_edits(self):
        translation=self.lesson.translations.get(language='ru');translation.title='Edited by teacher';translation.save()
        call_command('seed_example_lesson',stdout=StringIO())
        translation.refresh_from_db();self.assertEqual(translation.title,'Edited by teacher')
        self.assertEqual(Content.objects.filter(slug=SLUG).count(),1)
    def test_original_code_examples_execute(self):
        output=StringIO()
        # Only known, repository-authored fixtures are executed; never user submissions.
        with redirect_stdout(output): exec(next(b['code'] for b in BLOCKS if b['key']=='code-read'),{})
        self.assertEqual(output.getvalue(),'Ali\nAziz\nLola\n4\n')
        with self.assertRaises(IndexError):exec(next(b['code'] for b in BLOCKS if b['key']=='code-error'),{})
    def test_draft_preview_requires_editor_permission(self):
        self.lesson.published=False;self.lesson.save()
        self.assertEqual(self.client.get(self.url+'?preview=1').status_code,403)
        self.assertEqual(self.client.post(self.answer,json.dumps({'answer':'-2','preview':'1'}),content_type='application/json').status_code,403)
        teacher=User.objects.create_superuser('review-teacher','review@example.com','Review-test-only-832!')
        self.client.force_login(teacher)
        self.assertEqual(self.client.get(self.url+'?preview=1').status_code,200)
        self.assertEqual(self.client.get(self.url).status_code,404)
        self.assertTrue(self.client.post(self.answer,json.dumps({'answer':'-2','preview':'1'}),content_type='application/json').json()['correct'])


class BrowserOriginTests(TestCase):
    def test_vite_origin_requires_valid_csrf_and_foreign_origin_is_rejected(self):
        User.objects.create_user('browser-user',password='Browser-secret-394!')
        client=Client(enforce_csrf_checks=True)
        token=client.get('/api/session/',HTTP_HOST='127.0.0.1:8000').json()['csrfToken']
        body=json.dumps({'username':'browser-user','password':'Browser-secret-394!'})
        for origin in ('http://127.0.0.1:5173','http://localhost:5173'):
            with self.settings(CSRF_TRUSTED_ORIGINS=['http://127.0.0.1:5173','http://localhost:5173']):
                missing=client.post('/api/login/',body,content_type='application/json',HTTP_HOST='127.0.0.1:8000',HTTP_ORIGIN=origin)
                self.assertEqual(missing.status_code,403)
                response=client.post('/api/login/',body,content_type='application/json',HTTP_HOST='127.0.0.1:8000',HTTP_ORIGIN=origin,HTTP_X_CSRFTOKEN=token)
                self.assertEqual(response.status_code,200)
                token=response.json()['csrfToken']
                foreign=client.post('/api/login/',body,content_type='application/json',HTTP_HOST='127.0.0.1:8000',HTTP_ORIGIN='https://untrusted.example',HTTP_X_CSRFTOKEN=token)
                self.assertEqual(foreign.status_code,403)

class OopLesson01RevisionTests(TestCase):
    def setUp(self):
        for name in ('update_oop_intro','update_oop_methods','update_oop_remaining','update_oop_revision'):
            call_command(name,stdout=StringIO())
        self.teacher=User.objects.create_superuser('oop-teacher','oop@example.com','Oop-test-only-551!')
        AccessRequest.objects.create(user=self.teacher,status='approved')
        self.client.force_login(self.teacher)
    def test_visuals_practice_and_teacher_solutions(self):
        lesson=self.client.get('/api/content/oop-class-instance/?lang=ru').json()
        visuals={b['config'].get('oop_visual') for b in lesson['blocks']}
        self.assertTrue({'objects','principles','class-object','vocab','init-steps','self','courier'}<=visuals)
        self.assertFalse(any(b['key']=='identity' or 'pdf_page' in b['config'] for b in lesson['blocks']))
        self.assertNotIn('документ',json.dumps(lesson,ensure_ascii=False).lower())
        listing=self.client.get('/api/content/?subject=oop&kind=exercise&lang=ru').json()['items']
        self.assertNotIn('oop-practice-01',[i['slug'] for i in listing])
        tasks=self.client.get('/api/content/oop-lesson-41-tasks/?lang=ru').json()
        self.assertTrue(tasks['can_view_teacher_answers'])
        for key in ('movie','card','pizza'):
            self.assertEqual(self.client.get(f'/api/content/oop-lesson-41-tasks/teacher-solution/{key}/').status_code,200)
        self.assertEqual(self.client.get('/api/content/oop-practice-01/teacher-solution/book/').status_code,200)
    def test_lessons_02_05_revised(self):
        for slug,practice,homework,keys in [('oop-methods-state','oop-practice-02','oop-lesson-42-tasks',('elevator','account','shopping')),
                ('oop-encapsulation-composition','oop-practice-03','oop-lesson-43-tasks',('phonebook','order','thermostat')),
                ('oop-inheritance','oop-practice-04','oop-lesson-44-tasks',('staff','notify','zoo')),
                ('oop-shop-project','oop-practice-05','oop-lesson-45-tasks',('book','readers','library'))]:
            lesson=self.client.get(f'/api/content/{slug}/?lang=uz').json()
            text=json.dumps(lesson,ensure_ascii=False)
            self.assertTrue(any(b['config'].get('oop_visual') for b in lesson['blocks']),slug)
            self.assertTrue(any(b['config'].get('task_slug')==practice and b['config'].get('practice_tab') for b in lesson['blocks']),slug)
            for word in ('hujjat','Hujjat','PDF','@property'):
                self.assertNotIn(word,text,slug)
            for key in keys:
                self.assertEqual(self.client.get(f'/api/content/{homework}/teacher-solution/{key}/').status_code,200,key)
