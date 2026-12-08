import subprocess
import sys
from io import StringIO
from copy import deepcopy
from django.test import TestCase,SimpleTestCase
from django.core.management import call_command
from django.contrib.auth.models import User
from .models import Content,AccessRequest
from .content.oop.lesson42 import LESSON,PHONE
from .content.oop.lesson42_tasks import TASKS,GROUP_SLUG

class MethodsExecutionTests(SimpleTestCase):
    def run_code(self,code):
        result=subprocess.run([sys.executable,'-I','-c',code],capture_output=True,text=True,timeout=5)
        self.assertEqual(result.returncode,0,result.stderr)
        return result.stdout

    def test_five_practice_answers_are_actual_outputs(self):
        checks=[b for b in LESSON['blocks'] if b['kind']=='practice']
        self.assertEqual(len(checks),5)
        for item in checks:
            self.assertEqual(self.run_code(item['code']).strip(),item['correct_answer'])

    def test_pdf_task_checks_and_independent_instances(self):
        for item in TASKS:
            self.assertEqual(self.run_code(item['solution']+'\n'+item['check']),item['output'])
        self.run_code(TASKS[2]['solution']+'''\na, b = Counter(), Counter()
a.decrement()
assert a.get() == 0
a.increment()
assert a.get() == 1 and b.get() == 0
''')
        self.run_code(TASKS[3]['solution']+'''\na, b = Student("A"), Student("B")
a.add_grade(1)
a.add_grade(5)
a.add_grade(0)
a.add_grade(6)
assert a.grades == [1, 5] and b.grades == []
assert a.average() == 3 and a.best() == 5
assert b.average() == 0 and b.best() is None
''')

    def test_phone_refusal_preserves_battery_and_trace_matches(self):
        self.run_code(PHONE+'''\np = Phone("Samsung", 30)
p.call(10)
assert p.battery == 10
p.call(10)
assert p.battery == 10
p.charge()
assert p.battery == 100
p.call(10)
assert p.battery == 80
''')
        trace=next(b for b in LESSON['blocks'] if b['key']=='trace')
        self.assertEqual([s['objects'][0]['fields']['battery'] for s in trace['config']['steps']],['30','10','10','100','80'])

class MethodsUpdateTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_oop_lessons',publish=True,stdout=StringIO())
        cls.user=User.objects.create_user('methods-review')
        AccessRequest.objects.create(user=cls.user,status='approved')

    def test_scoped_update_and_private_bilingual_tasks(self):
        others=Content.objects.filter(subject__slug='oop').exclude(slug=LESSON['slug'])
        before={c.slug:list(c.blocks.values('key','code','config')) for c in others}
        call_command('update_oop_methods',stdout=StringIO())
        call_command('update_oop_methods',stdout=StringIO())
        for slug,blocks in before.items():
            self.assertEqual(list(Content.objects.get(slug=slug).blocks.values('key','code','config')),blocks)
        self.assertEqual(self.client.get('/api/content/'+GROUP_SLUG+'/').status_code,403)
        self.client.force_login(self.user)
        for lang in ('ru','uz'):
            data=self.client.get('/api/content/'+GROUP_SLUG+'/?lang='+lang).json()
            instructions=[b for b in data['blocks'] if b['key'].endswith('-instructions')]
            self.assertEqual(len(instructions),4)
            self.assertTrue(instructions[0]['hint'])
            self.assertTrue(all(not b['hint'] for b in instructions[1:]))
            starters=[b for b in data['blocks'] if b['key'].endswith('-starter')]
            self.assertTrue(starters[0]['code'])
            self.assertTrue(all(not b['code'] for b in starters[1:]))
            self.assertEqual(len([b for b in data['blocks'] if b['key'].endswith('-check')]),4)
            self.assertNotIn('target',[b['key'] for b in data['blocks']])
            lesson=self.client.get('/api/content/'+LESSON['slug']+'/?lang='+lang).json()
            self.assertEqual(len(lesson['blocks']),len(LESSON['blocks']))
            self.assertTrue(all('correct_answer' not in b for b in lesson['blocks']))
        AccessRequest.objects.filter(user=self.user).update(status='revoked')
        self.assertEqual(self.client.get('/api/content/'+GROUP_SLUG+'/').status_code,403)
