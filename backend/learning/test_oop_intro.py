import json
import subprocess
import sys
from io import StringIO
from django.test import TestCase
from django.core.management import call_command
from django.contrib.auth.models import User
from .models import Content,AccessRequest
from .content.oop.intro_tasks import TASKS,GROUP_SLUG

class OopIntroTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_oop_lessons',publish=True,stdout=StringIO())
        call_command('update_oop_intro',stdout=StringIO())
        cls.user=User.objects.create_user('intro-reader')
        AccessRequest.objects.create(user=cls.user,status='approved')
    def setUp(self):self.client.force_login(self.user)
    def test_pdf_pages_five_checks_and_no_video(self):
        for lang in ('ru','uz'):
            data=self.client.get('/api/content/oop-class-instance/?lang='+lang).json()
            self.assertEqual({b['config']['pdf_page'] for b in data['blocks'] if 'pdf_page' in b['config']},set(range(6,16)))
            self.assertEqual(sum(b['kind']=='practice' for b in data['blocks']),5)
            self.assertFalse(any('video' in b['config'] for b in data['blocks']))
            self.assertTrue(any(b['config'].get('table')=='objects' for b in data['blocks']))
    def test_tasks_are_private_linked_and_solutions_actually_run(self):
        items=self.client.get('/api/content/?subject=oop&kind=exercise').json()['items']
        self.assertEqual([i['slug'] for i in items],[GROUP_SLUG])
        for language in ('ru','uz'):
            response=self.client.get('/api/content/'+GROUP_SLUG+'/?lang='+language)
            self.assertEqual(response.status_code,200)
            self.assertEqual(response.json()['related'][0]['slug'],'oop-class-instance')
            blocks={b['key']:b for b in response.json()['blocks']}
            self.assertTrue(blocks['book-instructions']['hint'])
            self.assertTrue(blocks['book-starter']['code'])
            for key in ('phone','errors'):
                self.assertEqual(blocks[key+'-instructions']['hint'],'')
                self.assertEqual(blocks[key+'-starter']['code'],'')
            self.assertIn('class Car',blocks['errors-source']['code'])
            self.assertIn('b1 = Book(',blocks['book-check']['code'])
            self.assertIn('p2 = Phone(',blocks['phone-check']['code'])
            self.assertNotIn('class Book',blocks['book-check']['code'])
            self.assertNotIn('class Phone',blocks['phone-check']['code'])
            self.assertNotIn('errors-check',blocks)
        for data in TASKS:
            result=subprocess.run([sys.executable,'-I','-c',data['solution']],capture_output=True,text=True,timeout=5)
            self.assertEqual(result.returncode,0,result.stderr)
            self.assertEqual(result.stdout,data['output'])
        # Previous individual pages are no longer catalog entries or readable APIs.
        self.assertEqual(self.client.get('/api/content/oop-task-book/').status_code,404)
        AccessRequest.objects.filter(user=self.user).update(status='revoked')
        self.assertEqual(self.client.get('/api/content/'+GROUP_SLUG+'/').status_code,403)
    def test_explicit_update_preserves_other_lessons(self):
        other=Content.objects.get(slug='oop-methods-state')
        before=list(other.blocks.values('key','code','config'))
        call_command('update_oop_intro',stdout=StringIO())
        self.assertEqual(list(other.blocks.values('key','code','config')),before)
        self.assertEqual(Content.objects.filter(slug='oop-class-instance').count(),1)
        self.assertEqual(Content.objects.get(slug='oop-class-instance').blocks.filter(kind='practice').count(),5)

    def test_reading_order_is_explicit_bilingual_and_metadata_only(self):
        item=Content.objects.get(slug='oop-class-instance')
        before=list(item.blocks.values('key','code'))
        call_command('update_oop_reading_order',stdout=StringIO())
        self.assertEqual(list(item.blocks.values('key','code')),before)
        for language in ('ru','uz'):
            data=self.client.get('/api/content/oop-class-instance/?lang='+language).json()
            config={b['key']:b['config'] for b in data['blocks']}
            self.assertEqual(config['why-dictionaries']['code_after'],0)
            self.assertNotIn('code_after',config['why-variables'])
            self.assertEqual(config['defaults']['code_after'],1)
        from .oop_content import validate_config
        from django.core.exceptions import ValidationError
        for value in (-1,21,True,'0',None):
            with self.assertRaises(ValidationError):validate_config({'code_after':value})

    def test_group_command_preserves_lesson_content_and_is_idempotent(self):
        item=Content.objects.get(slug='oop-class-instance')
        before=list(item.blocks.values('key','code','config'))
        call_command('group_oop_tasks',stdout=StringIO())
        self.assertEqual(list(item.blocks.values('key','code','config')),before)
        self.assertEqual(Content.objects.filter(slug=GROUP_SLUG).count(),1)
        self.assertEqual(Content.objects.get(slug=GROUP_SLUG).blocks.filter(key__endswith='-instructions').count(),3)

    def test_provided_checks_work_after_student_class_definitions(self):
        for data in TASKS[:2]:
            delimiter='\nb1 = ' if data['slug']=='oop-task-book' else '\np = '
            class_definition=data['solution'].split(delimiter,1)[0]
            result=subprocess.run([sys.executable,'-I','-c',class_definition+'\n'+data['check']],capture_output=True,text=True,timeout=5)
            self.assertEqual(result.returncode,0,result.stderr)
            self.assertEqual(result.stdout,data['output'])
