import copy
import subprocess
import sys
import tempfile
from io import StringIO
from django.test import TestCase,SimpleTestCase,override_settings
from django.core.management import call_command,CommandError
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from .models import Content,ContentTranslation,LessonBlock,BlockTranslation,AccessRequest
from .python_content import validate_config
from .content.python_course import LESSONS
from .content.python.lesson01 import LESSON,PAIRS,SOLUTIONS,_original_blocks

class PythonExamplesTests(SimpleTestCase):
    def run_code(self,code):
        return subprocess.run([sys.executable,'-I','-c',code],text=True,capture_output=True,timeout=5)
    def test_all_published_examples_and_exercise_solutions(self):
        self.assertEqual(len(LESSON['blocks']),32)
        self.assertEqual(sum(len(p) for p in PAIRS.values()),18)
        for b in LESSON['blocks']:
            self.assertTrue(b['ru'] and b['uz'])
            validate_config(b['config'])
            if b['kind']=='theory' and b['code']:
                with self.subTest(block=b['key']):
                    r=self.run_code(b['code']);self.assertEqual(r.stdout,b['config']['output'])
                    if b['config'].get('expected_error'):
                        self.assertNotEqual(r.returncode,0);self.assertIn(b['config']['expected_error'],r.stderr)
                    else:self.assertEqual(r.returncode,0,r.stderr)
        for pair in PAIRS.values():
            for data,code in pair:
                with self.subTest(task=data['id']):
                    r=self.run_code(code);self.assertEqual(r.returncode,0,r.stderr);self.assertEqual(r.stdout,data['expected_output'])
    def test_visual_allowlist_and_original_content_retained(self):
        self.assertEqual(len(_original_blocks),18)
        by_key={b['key']:b for b in LESSON['blocks']}
        for b in _original_blocks:self.assertIs(by_key[b['key']],b)
        self.assertEqual(sum('python_visual' in b['config'] for b in LESSON['blocks']),8)
        with self.assertRaises(ValidationError):validate_config({'lesson_format':'python-notes','python_visual':'<script>'})
    def test_bad_inline_metadata_is_rejected(self):
        config=copy.deepcopy(next(b for b in LESSON['blocks'] if b['key']=='first-print')['config'])
        for mutate in (lambda c:c['inline_practice'].pop(),lambda c:c['inline_practice'][0].update(solution='secret'),lambda c:c['inline_practice'][0].update(prompt_uz=''),lambda c:c.update(lesson_format='execute-anything')):
            bad=copy.deepcopy(config);mutate(bad)
            with self.assertRaises(ValidationError):validate_config(bad)

class PythonCourseTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_subjects',stdout=StringIO())
        call_command('seed_python_lessons',lesson=1,publish=True,stdout=StringIO())
        cls.user=User.objects.create_user('python-reader')
        AccessRequest.objects.create(user=cls.user,status='approved')
    def test_seed_preserves_edited_records_and_does_not_create_placeholders(self):
        item=Content.objects.get(slug=LESSON['slug'])
        tr=item.translations.get(language='ru');tr.summary='Teacher edit';tr.save()
        b=item.blocks.first();b.code='# teacher';b.save()
        before=(list(Content.objects.values()),list(ContentTranslation.objects.values()),list(LessonBlock.objects.values()),list(BlockTranslation.objects.values()))
        call_command('seed_python_lessons',lesson=1,publish=True,stdout=StringIO())
        after=(list(Content.objects.values()),list(ContentTranslation.objects.values()),list(LessonBlock.objects.values()),list(BlockTranslation.objects.values()))
        self.assertEqual(before,after)
        with self.assertRaises(CommandError):call_command('seed_python_lessons',lesson=max(item['number'] for item in LESSONS)+1,stdout=StringIO())
        self.assertEqual(Content.objects.count(),1)
    def test_expansion_preserves_blocks_ids_and_teacher_edits(self):
        item=Content.objects.get(slug=LESSON['slug'])
        added={b['key'] for b in LESSON['blocks']} - {b['key'] for b in _original_blocks}
        item.blocks.filter(key__in=added).delete()
        edited=item.blocks.first();edited.code='# teacher edit';edited.save()
        tr=edited.translations.get(language='uz');tr.text='Teacher translation';tr.save()
        before={b.key:(b.pk,b.code,b.config,list(b.translations.values())) for b in item.blocks.all()}
        with tempfile.TemporaryDirectory() as folder:
            with override_settings(BASE_DIR=folder):
                call_command('expand_python_intro',stdout=StringIO())
                snapshot=list(item.blocks.values())
                call_command('expand_python_intro',stdout=StringIO())
                self.assertEqual(snapshot,list(item.blocks.values()))
        self.assertEqual(item.blocks.count(),32)
        for key,original in before.items():
            b=item.blocks.get(key=key)
            self.assertEqual((b.pk,b.code,b.config,list(b.translations.values())),original)
    def test_private_bilingual_api_and_revocation(self):
        url='/api/content/'+LESSON['slug']+'/'
        self.assertEqual(self.client.get(url).status_code,403)
        self.client.force_login(self.user)
        payloads=[]
        for lang in ('ru','uz'):
            r=self.client.get(url+'?lang='+lang);self.assertEqual(r.status_code,200)
            data=r.json();payloads.append(data);self.assertEqual(len(data['blocks']),32)
            self.assertEqual(sum(len(b['config'].get('inline_practice',[])) for b in data['blocks']),18)
            self.assertNotIn('correct_answer',r.content.decode());self.assertNotIn('solution',r.content.decode())
            self.assertIn('no-store',r.headers['Cache-Control'])
        self.assertNotEqual(payloads[0]['title'],payloads[1]['title'])
        self.assertEqual([b['code'] for b in payloads[0]['blocks']],[b['code'] for b in payloads[1]['blocks']])
        b=Content.objects.get(slug=LESSON['slug']).blocks.first();b.config['solution']='author-only';b.save()
        self.assertNotIn('author-only',self.client.get(url).content.decode())
        AccessRequest.objects.filter(user=self.user).update(status='revoked')
        self.assertEqual(self.client.get(url).status_code,403)
    def test_five_numeric_checks_and_revoked_submission(self):
        self.client.force_login(self.user)
        for b in LESSON['blocks']:
            if b['kind']!='practice':continue
            url=f'/api/content/{LESSON["slug"]}/answer/{b["key"]}/'
            self.assertTrue(self.client.post(url,{'answer':b['correct_answer'],'language':'ru'},content_type='application/json').json()['correct'])
            self.assertFalse(self.client.post(url,{'answer':'999','language':'uz'},content_type='application/json').json()['correct'])
        AccessRequest.objects.filter(user=self.user).update(status='revoked')
        self.assertEqual(self.client.post(url,{'answer':'9'},content_type='application/json').status_code,403)
    def test_unpublished_lesson_stays_private(self):
        Content.objects.filter(slug=LESSON['slug']).update(published=False)
        self.client.force_login(self.user)
        self.assertEqual(self.client.get('/api/content/'+LESSON['slug']+'/').status_code,404)
