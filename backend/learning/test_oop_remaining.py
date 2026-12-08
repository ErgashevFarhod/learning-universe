import ast
import subprocess
import sys
from io import StringIO
from django.test import SimpleTestCase,TestCase
from django.core.management import call_command
from django.contrib.auth.models import User
from .models import Content,AccessRequest
from .content.oop_course import LESSONS
from .content.oop.remaining_tasks import TASKS
from .content.oop.simple_shop import SHOP_CLASSES,DEMO,DEMO_OUTPUT,PRODUCT,TYPES

class RemainingExecutionTests(SimpleTestCase):
    def run_code(self,code):
        result=subprocess.run([sys.executable,'-I','-c',code],capture_output=True,text=True,timeout=5)
        self.assertEqual(result.returncode,0,result.stderr)
        return result.stdout

    def test_all_nine_task_checks_run_after_author_solutions(self):
        for n,tasks in TASKS.items():
            self.assertEqual(len(tasks),3)
            for task in tasks:
                with self.subTest(lesson=n,task=task['key']):
                    self.assertEqual(self.run_code(task['solution']+'\n\n'+task['check']),task['output'])

    def test_fifteen_numeric_checks_match_real_outputs(self):
        for lesson in LESSONS[2:]:
            checks=[b for b in lesson['blocks'] if b['kind']=='practice']
            self.assertEqual(len(checks),5)
            for b in checks:
                self.assertEqual(self.run_code(b['code']).strip(),b['correct_answer'])

    def test_shop_boundaries_delivery_reference_and_independence(self):
        self.assertEqual(self.run_code(SHOP_CLASSES+'\n'+DEMO),DEMO_OUTPUT)
        self.run_code(SHOP_CLASSES+'''
book = PhysicalProduct("Book", 10000, 0.5)
course = DigitalProduct("Course", 30000)
a, b = Cart(), Cart()
assert a.items is not b.items
assert a.total() == 0
for bad in (0, -1):
    try:
        book.set_price(bad)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid price accepted")
    assert book.price == 10000
    try:
        a.add(book, bad)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid quantity accepted")
    assert a.items == []
for bad in (0, -1):
    try:
        Product("Bad", bad)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid initial price")
a.add(book, 2)
a.add(course)
assert a.total() == 55000 and b.total() == 0
assert a.total() == a.total() and len(a.items) == 2
book.set_price(12000)
assert a.total() == 59000
one = Cart()
one.add(book, 2)
two = Cart()
two.add(book)
two.add(book)
assert one.total() == 29000 and two.total() == 34000
assert course.delivery_cost() == 0
assert PhysicalProduct("Heavy", 1, 100).delivery_cost() == 5000
''')

    def test_project_has_only_four_simple_classes_and_preintroduced_product_fragments(self):
        tree=ast.parse(SHOP_CLASSES)
        self.assertEqual([n.name for n in tree.body if isinstance(n,ast.ClassDef)],['Product','PhysicalProduct','DigitalProduct','Cart'])
        for node in ast.walk(tree):
            self.assertNotIsInstance(node,(ast.Import,ast.ImportFrom))
            if isinstance(node,ast.FunctionDef):self.assertEqual(node.decorator_list,[])
        forbidden=['ABC','abstractmethod','__len__','__items','Payment','Order','snapshot','@property']
        self.assertTrue(all(term not in SHOP_CLASSES for term in forbidden))
        source='\n'.join(b['code'] for b in LESSONS[3]['blocks'])
        self.assertIn(PRODUCT,source)
        self.assertIn(TYPES,source)
        # Every explanatory example remains separately runnable, not dependent on prior execution.
        self.assertGreaterEqual(len([b for b in LESSONS[2]['blocks'] if b['code']]),10)

class RemainingUpdateTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_oop_lessons',publish=True,stdout=StringIO())
        call_command('group_oop_tasks',stdout=StringIO())
        call_command('update_oop_methods',stdout=StringIO())
        cls.user=User.objects.create_user('remaining-learner')
        AccessRequest.objects.create(user=cls.user,status='approved')

    def test_updates_are_scoped_idempotent_and_bilingual_private(self):
        keep=['oop-class-instance','oop-methods-state','oop-lesson-41-tasks','oop-lesson-42-tasks']
        before={slug:(list(Content.objects.get(slug=slug).translations.values()),list(Content.objects.get(slug=slug).blocks.values())) for slug in keep}
        call_command('update_oop_remaining',stdout=StringIO())
        call_command('update_oop_remaining',stdout=StringIO())
        for slug,(translations,blocks) in before.items():
            self.assertEqual(list(Content.objects.get(slug=slug).translations.values()),translations)
            self.assertEqual(list(Content.objects.get(slug=slug).blocks.values()),blocks)
        for n in (43,44,45):
            url=f'/api/content/oop-lesson-{n}-tasks/'
            self.assertEqual(self.client.get(url).status_code,403)
        self.client.force_login(self.user)
        for n in (43,44,45):
            slug=LESSONS[n-41]['slug']
            for lang in ('ru','uz'):
                lesson=self.client.get(f'/api/content/{slug}/?lang={lang}')
                self.assertEqual(lesson.status_code,200)
                self.assertNotIn('correct_answer',lesson.content.decode())
                data=self.client.get(f'/api/content/oop-lesson-{n}-tasks/?lang={lang}').json()
                instructions=[b for b in data['blocks'] if b['key'].endswith('-instructions')]
                starters=[b for b in data['blocks'] if b['key'].endswith('-starter')]
                self.assertEqual(len(instructions),3)
                self.assertTrue(instructions[0]['hint'])
                self.assertTrue(all(not b['hint'] for b in instructions[1:]))
                self.assertTrue(starters[0]['code'])
                self.assertTrue(all(not b['code'] for b in starters[1:]))
                self.assertEqual(len([b for b in data['blocks'] if b['key'].endswith('-check')]),3)
                self.assertFalse(any(b['key'].endswith('-target') for b in data['blocks']))
        AccessRequest.objects.filter(user=self.user).update(status='revoked')
        for n in (43,44,45):
            self.assertEqual(self.client.get(f'/api/content/oop-lesson-{n}-tasks/').status_code,403)

    def test_single_lesson_update_preserves_others(self):
        other=Content.objects.get(slug='oop-inheritance')
        before=list(other.blocks.values())
        call_command('update_oop_remaining',lesson=43,stdout=StringIO())
        self.assertEqual(list(other.blocks.values()),before)
