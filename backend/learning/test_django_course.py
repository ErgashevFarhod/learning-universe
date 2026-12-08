import json,os,subprocess,sys,tempfile
from pathlib import Path
from io import BytesIO, StringIO
from zipfile import ZipFile
from django.test import SimpleTestCase,TestCase
from django.core.management import call_command
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from .content.django.lessons import LESSONS
from .content.django.projects import CHECKPOINTS
from .django_content import STAGES,validate_config
from .models import Content,AccessRequest

class SourceTests(SimpleTestCase):
    def test_all_47_bilingual_lessons_cover_ten_stages(self):
        self.assertEqual([x['number'] for x in LESSONS],list(range(1,48)))
        self.assertEqual(len({x['slug'] for x in LESSONS}),47)
        for lesson in LESSONS:
            self.assertGreaterEqual(len(lesson['blocks']),18 if lesson['number'] <= 3 else 11)
            self.assertEqual({b['config']['django_stage'] for b in lesson['blocks']},set(STAGES))
            self.assertEqual(len({b['key'] for b in lesson['blocks']}),len(lesson['blocks']))
            self.assertEqual(sum(b['kind']=='practice' for b in lesson['blocks']),2 if lesson['number'] <= 3 else 1)
            self.assertTrue(any(b['code'] and b['config']['django_stage']=='implementation' for b in lesson['blocks']) or lesson['number']==21)
            for b in lesson['blocks']:
                validate_config(b['config']);self.assertTrue(b['ru'] and b['uz'])
        for bad in ({'django_stage':'goal','django_lab':'eval'},{'django_stage':'goal','django_lab':[]},{'django_stage':'goal','script':'evil'},{'django_stage':'unknown'}):
            with self.assertRaises(ValidationError):validate_config(bad)

    def test_real_django_checkpoints_and_routes(self):
        probe='''import json,django
from django.test import Client
from django.urls import reverse,resolve,Resolver404
django.setup()
c=Client()
paths=['/','/blog/','/blog/about/','/blog/1/','/blog/2/','/blog/999/','/blog/hello/','/blog/-1/','/blog/1']
result={}
for path in paths:
 r=c.get(path)
 try: name=resolve(path).func.__name__
 except Resolver404: name=None
 result[path]={'status':r.status_code,'text':r.content.decode()[:600],'view':name,'location':r.get('Location')}
try: result['reverse']=reverse('blog:detail',kwargs={'post_id':1})
except Exception: result['reverse']=None
print(json.dumps(result))
'''
        for number,files in CHECKPOINTS.items():
            with self.subTest(checkpoint=number),tempfile.TemporaryDirectory(prefix='lu-django-lesson-') as directory:
                for name,code in files.items():
                    target=Path(directory,name);target.parent.mkdir(parents=True,exist_ok=True);target.write_text(code)
                env={**os.environ,'DJANGO_SETTINGS_MODULE':'config.settings','PYTHONIOENCODING':'utf-8'}
                check=subprocess.run([sys.executable,'manage.py','check'],cwd=directory,env=env,text=True,capture_output=True,timeout=20)
                self.assertEqual(check.returncode,0,check.stderr)
                run=subprocess.run([sys.executable,'-c',probe],cwd=directory,env=env,text=True,capture_output=True,timeout=20)
                self.assertEqual(run.returncode,0,run.stderr);data=json.loads(run.stdout)
                if number==1:self.assertEqual(data['/']['status'],200)
                if number>=2:
                    self.assertEqual(data['/blog/']['status'],200);self.assertIn('Learning Blog',data['/blog/']['text'])
                    self.assertEqual(data['/']['status'],404)
                if number==3:
                    for path in ['/blog/about/','/blog/1/','/blog/2/']:self.assertEqual(data[path]['status'],200)
                    for path in ['/blog/999/','/blog/hello/','/blog/-1/']:self.assertEqual(data[path]['status'],404)
                    self.assertEqual(data['/blog/999/']['view'],'detail');self.assertIsNone(data['/blog/hello/']['view'])
                    self.assertEqual(data['/blog/1']['status'],301);self.assertEqual(data['reverse'],'/blog/1/')

class AccessTests(TestCase):
    def test_seed_preserves_edits_bilingual_access_and_numeric_checks(self):
        call_command('seed_subjects',stdout=StringIO());call_command('seed_django_lessons',publish=True,stdout=StringIO())
        self.assertEqual(Content.objects.filter(subject__slug='django').count(),47)
        user=User.objects.create_user('django-course-student');AccessRequest.objects.create(user=user,status='approved')
        self.assertEqual(self.client.get('/api/content/django-01-request/').status_code,403);self.client.force_login(user)
        for source in LESSONS:
            for language in ('ru','uz'):
                r=self.client.get(f'/api/content/{source["slug"]}/?lang={language}');self.assertEqual(r.status_code,200)
                data=r.json();self.assertEqual(len(data['blocks']),len(source['blocks']))
                self.assertTrue(all('correct_answer' not in b for b in data['blocks']))
                if source['number'] <= 3:
                    self.assertTrue(any(b['config'].get('django_lab') for b in data['blocks']))
            q=next(b for b in source['blocks'] if b['kind']=='practice')
            self.assertTrue(self.client.post(f'/api/content/{source["slug"]}/answer/{q["key"]}/',data=json.dumps({'answer':q['correct_answer'],'language':'ru'}),content_type='application/json').json()['correct'])
        item=Content.objects.get(slug=LESSONS[0]['slug']);item.translations.filter(language='ru').update(title='Teacher edit')
        ids=list(item.blocks.values_list('id',flat=True));call_command('seed_django_lessons',publish=True,stdout=StringIO())
        self.assertEqual(item.translations.get(language='ru').title,'Teacher edit');self.assertEqual(ids,list(item.blocks.values_list('id',flat=True)))
        AccessRequest.objects.filter(user=user).update(status='revoked')
        self.assertEqual(self.client.get('/api/content/django-01-request/').status_code,403)

    def test_checkpoint_download_checks_current_access_and_publication(self):
        call_command("seed_subjects", stdout=StringIO())
        call_command("seed_django_lessons", lesson=34, publish=True, stdout=StringIO())
        slug = LESSONS[33]["slug"]
        path = f"/api/content/{slug}/checkpoint/"
        self.assertEqual(self.client.get(path).status_code, 403)
        user = User.objects.create_user("django-checkpoint-student")
        access = AccessRequest.objects.create(user=user, status="approved")
        self.client.force_login(user)
        response = self.client.get(path)
        self.assertEqual(response.status_code, 200)
        self.assertIn("no-store", response["Cache-Control"])
        self.assertIn(f"{slug}.zip", response["Content-Disposition"])
        with ZipFile(BytesIO(b"".join(response.streaming_content))) as archive:
            self.assertIn("manage.py", archive.namelist())
            self.assertIn("press/migrations/0003_story_cover.py", archive.namelist())
            self.assertIn(b"Pillow", archive.read("requirements.txt"))
            self.assertNotIn("db.sqlite3", archive.namelist())
        Content.objects.filter(slug=slug).update(published=False)
        self.assertEqual(self.client.get(path).status_code, 404)
        Content.objects.filter(slug=slug).update(published=True)
        access.status = "revoked"
        access.save(update_fields=["status"])
        self.assertEqual(self.client.get(path).status_code, 403)

    def test_django_tasks_keep_solutions_private_and_reference_links_to_lessons(self):
        from django.contrib.auth.models import Permission
        from .content.django.tasks import tasks
        from .models import TeacherTaskSolution

        call_command("seed_subjects", stdout=StringIO())
        call_command("seed_django_lessons", publish=True, stdout=StringIO())
        call_command("seed_django_tasks", stdout=StringIO())
        call_command("seed_django_reference", stdout=StringIO())
        self.assertEqual(TeacherTaskSolution.objects.filter(content__subject__slug="django").count(), 47)
        task_path = "/api/content/django-lesson-04-tasks/"
        solution_path = task_path + "teacher-solution/task-01/"
        self.assertEqual(self.client.get(solution_path).status_code, 403)

        user = User.objects.create_user("django-teacher", is_staff=True)
        access = AccessRequest.objects.create(user=user, status="approved")
        self.client.force_login(user)
        for task in tasks():
            path = f'/api/content/django-lesson-{task["number"]:02}-tasks/'
            for language in ("ru", "uz"):
                response = self.client.get(path, {"lang": language})
                self.assertEqual(response.status_code, 200)
                payload = response.json()
                self.assertEqual(len(payload["blocks"]), 1)
                self.assertFalse(payload["can_view_teacher_answers"])
                self.assertFalse(payload["blocks"][0]["code"])
                self.assertEqual(payload["related"][0]["slug"], task["lesson"]["slug"])
            self.assertEqual(self.client.get(path + "teacher-solution/task-01/").status_code, 403)

        permission = Permission.objects.get(codename="view_teachertasksolution", content_type__app_label="learning")
        user.user_permissions.add(permission)
        payload = self.client.get(task_path).json()
        self.assertTrue(payload["can_view_teacher_answers"])
        self.assertNotIn('response["X-Delivery"]', str(payload))
        response = self.client.get(solution_path)
        self.assertContains(response, "X-Delivery")
        self.assertIn("no-store", response["Cache-Control"])
        self.assertEqual(response.json()["files"][0]["name"], "blog/urls.py")

        reference = self.client.get("/api/content/django-reference/?lang=uz").json()
        self.assertEqual(len(reference["blocks"]), 38)
        links = {item["slug"] for item in reference["related"]}
        self.assertTrue(all(block["config"]["lesson_slug"] in links for block in reference["blocks"]))
        self.assertNotIn('X-Delivery', str(reference))
        user.user_permissions.remove(permission)
        self.assertEqual(self.client.get(solution_path).status_code, 403)
        user.user_permissions.add(permission)
        access.status = "revoked"
        access.save(update_fields=["status"])
        self.assertEqual(self.client.get(solution_path).status_code, 403)


class Lesson02RewriteTests(TestCase):
    """Django 02 (2026-11-15, rebuilt 2026-11-17 for project academy, UZ it1-02): notes screens, practice + workshop, homework with teacher files."""
    def test_lesson02_installs_idempotently(self):
        from .content.django import lesson02_v2 as L
        from .models import TeacherTaskSolution
        call_command('seed_subjects', stdout=StringIO())
        call_command('seed_django_lessons', publish=True, stdout=StringIO())
        call_command('seed_django_tasks', stdout=StringIO())
        for _ in range(2):
            call_command('update_django_lesson02', stdout=StringIO())
        lesson = Content.objects.get(slug=L.SLUG)
        self.assertEqual(lesson.blocks.count(), len(L.BLOCKS))
        self.assertEqual(lesson.translations.get(language='ru').title, L.INFO['ru']['title'])
        practice = Content.objects.get(slug=L.PRACTICE_SLUG)
        keys = list(practice.blocks.values_list('key', flat=True))
        self.assertEqual(sum(k.endswith('-instructions') for k in keys), 6)
        self.assertIn('work-01-instructions', keys)
        self.assertIn('task-01-solution-5', keys)
        self.assertEqual([r.slug for r in practice.related.all()], [L.SLUG])
        solution = TeacherTaskSolution.objects.get(content__slug=L.HOMEWORK_SLUG, task_key='task-01')
        self.assertEqual([f['name'] for f in solution.files][:2], ['menu/views.py', 'menu/urls.py'])
        visuals = {b['config'].get('visual') for b in L.BLOCKS} - {None}
        self.assertEqual(visuals, {'mvt-flow', 'project-apps', 'startapp-files', 'url-chain', 'templates-folder', 'templates-where', 'first-page'})
        self.assertEqual(len(L.BLOCKS), 16)
        self.assertTrue(all('blog' not in b['code'] for b in L.BLOCKS))
