from io import StringIO
from importlib import import_module
from django.test import TestCase,SimpleTestCase
from django.contrib.auth.models import User
from django.core.management import call_command
from .models import Content,AccessRequest,TeacherTaskSolution
from .content.python_tasks import COLLECTIONS,task_blocks
from .test_python_continuation import execute_lesson

class PythonTaskSourcesTests(SimpleTestCase):
    def test_161_solutions_execute_and_public_blocks_have_no_solution(self):
        self.assertEqual(len(COLLECTIONS),23)
        self.assertEqual(sum(len(c['tasks']) for c in COLLECTIONS),161)
        for c in COLLECTIONS:
            self.assertEqual(len(c['tasks']),7)
            self.assertEqual(len({t['key'] for t in c['tasks']}),7)
            for task in c['tasks']:
                with self.subTest(lesson=c['number'],task=task['key']):
                    self.assertTrue(task['prompt_ru'] and task['prompt_uz'])
                    run=execute_lesson(task['solution'],task['sample_input'] or '',task['solution_files'])
                    self.assertEqual(run.returncode,0,run.stderr)
                    self.assertEqual(run.stdout,task['expected_output'])
            for block in task_blocks(c):
                self.assertNotIn('solution',block['config']);self.assertNotIn('solution_files',block['config'])
            self.assertTrue(all(t['origin']=='homework-2026-11' for t in c['tasks'][:5]))
            # Homework must not repeat the in-lesson «Закрепить» exercises.
            module=import_module(f"learning.content.python.lesson{c['number']:02}")
            lesson_solutions={' '.join(s.split()) for s in module.SOLUTIONS.values()}
            self.assertFalse([t['key'] for t in c['tasks'][:5] if ' '.join(t['solution'].split()) in lesson_solutions])

class PythonTaskAccessTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_subjects',stdout=StringIO());call_command('seed_python_lessons',publish=True,stdout=StringIO());call_command('seed_python_tasks',stdout=StringIO())
        cls.owner=User.objects.create_user('task-owner',is_superuser=True,is_staff=True)
        cls.learner=User.objects.create_user('task-student');AccessRequest.objects.create(user=cls.learner,status='approved')
        cls.staff=User.objects.create_user('task-staff',is_staff=True);AccessRequest.objects.create(user=cls.staff,status='approved')
    def test_student_and_staff_never_receive_private_code(self):
        for user in (None,self.learner,self.staff):
            self.client.logout()
            if user:self.client.force_login(user)
            for c in COLLECTIONS:
                url=f'/api/content/{c["slug"]}/'
                response=self.client.get(url+'?lang=ru')
                if user:
                    self.assertEqual(response.status_code,200);self.assertFalse(response.json()['can_view_teacher_answers'])
                    self.assertEqual(len(response.json()['blocks']),14)
                    self.assertNotIn('solution',str(response.json()['blocks']))
                else:self.assertEqual(response.status_code,403)
                for task in c['tasks']:
                    self.assertEqual(self.client.get(url+'teacher-solution/'+task['key']+'/?is_superuser=true').status_code,403)
    def test_owner_gets_each_solution_only_from_private_endpoint_and_role_loss_revokes(self):
        self.client.force_login(self.owner)
        for c in COLLECTIONS:
            for lang in ('ru','uz'):
                response=self.client.get(f'/api/content/{c["slug"]}/?lang={lang}')
                self.assertTrue(response.json()['can_view_teacher_answers'])
            for task in c['tasks']:
                r=self.client.get(f'/api/content/{c["slug"]}/teacher-solution/{task["key"]}/')
                self.assertEqual(r.status_code,200);self.assertEqual(r.json(),{'code':task['solution'],'files':task['solution_files']})
                self.assertIn('no-store',r.headers['Cache-Control'])
        User.objects.filter(pk=self.owner.pk).update(is_superuser=False)
        self.assertEqual(self.client.get('/api/content/python-lesson-01-tasks/teacher-solution/task-01/').status_code,403)
    def test_revoked_learner_and_unpublished_task_cannot_be_read(self):
        self.client.force_login(self.learner);AccessRequest.objects.filter(user=self.learner).update(status='revoked')
        self.assertEqual(self.client.get('/api/content/python-lesson-01-tasks/').status_code,403)
        self.client.force_login(self.owner);Content.objects.filter(slug='python-lesson-01-tasks').update(published=False)
        self.assertEqual(self.client.get('/api/content/python-lesson-01-tasks/teacher-solution/task-01/').status_code,404)
    def test_seed_preserves_teacher_edits_and_lesson_count(self):
        item=Content.objects.get(slug='python-lesson-01-tasks');block=item.blocks.first();block.translations.filter(language='ru').update(text='Teacher edit')
        solution=TeacherTaskSolution.objects.filter(content=item).first();solution.code='# edited';solution.save()
        call_command('seed_python_tasks',stdout=StringIO());solution.refresh_from_db()
        self.assertEqual(solution.code,'# edited');self.assertEqual(block.translations.get(language='ru').text,'Teacher edit')
        self.assertEqual(TeacherTaskSolution.objects.count(),161)
        self.assertEqual(Content.objects.filter(subject__slug='python',kind='lesson',slug__startswith='python-').count(),23)
    def test_explicit_staff_view_permission_and_its_revocation(self):
        from django.contrib.auth.models import Permission
        permission=Permission.objects.get(content_type__app_label='learning',codename='view_teachertasksolution')
        self.staff.user_permissions.add(permission);self.client.force_login(self.staff)
        url='/api/content/python-lesson-01-tasks/teacher-solution/task-01/'
        self.assertEqual(self.client.get(url).status_code,200)
        AccessRequest.objects.filter(user=self.staff).update(status='revoked')
        self.assertEqual(self.client.get(url).status_code,403)
        AccessRequest.objects.filter(user=self.staff).update(status='approved')
        self.staff.user_permissions.remove(permission)
        self.assertEqual(self.client.get(url).status_code,403)
        self.learner.user_permissions.add(permission);self.client.force_login(self.learner)
        self.assertEqual(self.client.get(url).status_code,403)
