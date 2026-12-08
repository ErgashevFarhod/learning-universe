import tempfile
from pathlib import Path
import subprocess
import sys
from importlib import import_module
from io import StringIO
from django.test import SimpleTestCase,TestCase
from django.core.management import call_command
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from .content.python_course import LESSONS
from .models import Content,AccessRequest
from .python_content import validate_config

def execute_lesson(code,stdin='',files=()):
    # Author fixtures only; never execute learner/API input on Django.
    with tempfile.TemporaryDirectory(prefix='lu-python-test-') as directory:
        for f in files:Path(directory,f['name']).write_text(f['code'],encoding='utf-8')
        return subprocess.run([sys.executable,'-I','-c','import sys;sys.path.insert(0,".");\n'+code],cwd=directory,input=stdin,capture_output=True,text=True,timeout=5)

class ContinuationExamplesTests(SimpleTestCase):
    def test_examples_and_exercises_execute_with_declared_input(self):
        for lesson in LESSONS[1:]:
            module=import_module(f'learning.content.python.lesson{lesson["number"]:02}')
            keys=set();exercise_ids=set()
            self.assertGreaterEqual(len(lesson['blocks']),15)
            for b in lesson['blocks']:
                self.assertNotIn(b['key'],keys);keys.add(b['key'])
                self.assertTrue(b['ru'] and b['uz']);validate_config(b['config'])
                if b['kind']=='theory' and b['code']:
                    with self.subTest(lesson=lesson['number'],key=b['key']):
                        run=execute_lesson(b['code'],b['config'].get('stdin',''),b['config'].get('files',()))
                        self.assertEqual(run.stdout,b['config']['output'])
                        if b['config'].get('expected_error'):self.assertIn(b['config']['expected_error'],run.stderr)
                        else:self.assertEqual(run.returncode,0,run.stderr)
                for task in b['config'].get('inline_practice',[]):
                    self.assertNotIn(task['id'],exercise_ids);exercise_ids.add(task['id'])
                    run=execute_lesson(module.SOLUTIONS[task['id']],task.get('sample_input',''),getattr(module,'SOLUTION_FILES',{}).get(task['id'],task.get('files',())))
                    self.assertEqual(run.returncode,0,run.stderr);self.assertEqual(run.stdout,task['expected_output'])
            self.assertGreaterEqual(len(exercise_ids),10)
    def test_late_final_check_programs_run_in_isolated_directories(self):
        for lesson in LESSONS:
            if lesson['number']<17:continue
            for b in lesson['blocks']:
                if b['kind']!='practice':continue
                with self.subTest(lesson=lesson['number'],block=b['key']):
                    run=execute_lesson(b['code'])
                    self.assertEqual(run.returncode,0,run.stderr)
    def test_virtual_file_metadata_rejects_paths_duplicates_and_oversize(self):
        for files in ([{'name':'../x.py','code':''}],[{'name':'main.py','code':''}],[{'name':'math.py','code':''}],[{'name':'a.py','code':'x'*12001}],[{'name':'a.py','code':''}]*2,[{'name':'a.py','code':'','solution':'no'}]):
            with self.assertRaises(ValidationError):validate_config({'files':files})
        validate_config({'files':[{'name':'tools.py','code':'def total(*values): return sum(values)'},{'name':'data.json','code':'{}'}]})
    def test_input_metadata_is_bounded_and_private_solutions_rejected(self):
        for config in ({'stdin':'x'*4001},{'stdin':42}):
            with self.assertRaises(ValidationError):validate_config(config)

class ContinuationAccessTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_subjects',stdout=StringIO());call_command('seed_python_lessons',publish=True,stdout=StringIO())
        cls.user=User.objects.create_user('python-next-reader');AccessRequest.objects.create(user=cls.user,status='approved')
    def test_new_lessons_are_bilingual_private_and_revocable(self):
        for lesson in LESSONS[1:]:
            url='/api/content/'+lesson['slug']+'/'
            self.client.logout();self.assertEqual(self.client.get(url).status_code,403)
            self.client.force_login(self.user)
            for lang in ('ru','uz'):
                response=self.client.get(url+'?lang='+lang);self.assertEqual(response.status_code,200)
                data=response.json();self.assertEqual(data['title'],lesson[lang]['title']);self.assertEqual(len(data['blocks']),len(lesson['blocks']))
                self.assertNotIn('correct_answer',response.content.decode());self.assertNotIn('solution',response.content.decode())
            item=Content.objects.get(slug=lesson['slug']);before=list(item.blocks.values())
            call_command('seed_python_lessons',lesson=lesson['number'],publish=True,stdout=StringIO());self.assertEqual(before,list(item.blocks.values()))
        AccessRequest.objects.filter(user=self.user).update(status='revoked')
        for lesson in LESSONS[1:]:self.assertEqual(self.client.get('/api/content/'+lesson['slug']+'/').status_code,403)
    def test_final_checks_grade_current_access_for_every_new_lesson(self):
        self.client.force_login(self.user)
        for lesson in LESSONS[1:]:
            for b in lesson['blocks']:
                if b['kind']!='practice':continue
                url=f'/api/content/{lesson["slug"]}/answer/{b["key"]}/'
                self.assertTrue(self.client.post(url,{'answer':b['correct_answer'],'language':'ru'},content_type='application/json').json()['correct'])
                self.assertFalse(self.client.post(url,{'answer':'999999','language':'uz'},content_type='application/json').json()['correct'])
        AccessRequest.objects.filter(user=self.user).update(status='revoked')
        self.assertEqual(self.client.post(url,{'answer':'1'},content_type='application/json').status_code,403)
