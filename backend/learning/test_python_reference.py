from io import StringIO
from django.test import SimpleTestCase,TestCase
from django.core.management import call_command
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from .models import Content,AccessRequest
from .content.python.reference import ENTRIES
from .test_python_continuation import execute_lesson
from .python_content import validate_config

class SourceTests(SimpleTestCase):
    def test_all_reference_examples_execute(self):
        self.assertGreater(len(ENTRIES),200)
        self.assertEqual(len({b['key'] for b in ENTRIES}),len(ENTRIES))
        from .content.python_course import LESSONS
        expected={(l['slug'],b['key']) for l in LESSONS for b in l['blocks'] if b['kind']=='theory' and b.get('code')}
        sources={(l['slug'],b['key']):b for l in LESSONS for b in l['blocks'] if b['kind']=='theory' and b.get('code')}
        actual={(b['config']['lesson_slug'],b['key'].split('-',2)[2]) for b in ENTRIES}
        self.assertEqual(expected,actual)
        sep=next(b for b in ENTRIES if b['key']=='numbers-02-sep-end')
        self.assertIn('sep',sep['ru'].split('\n')[0]);self.assertIn('end',sep['ru'].split('\n')[0])
        for b in ENTRIES:
            with self.subTest(key=b['key']):
                c=b['config'];validate_config(c)
                original=sources[(c['lesson_slug'],b['key'].split('-',2)[2])]
                self.assertEqual(b['code'],original['code'])
                for lang in ('ru','uz'):self.assertEqual(b[lang].split('\n',1)[1],original[lang])
                run=execute_lesson(b['code'],c.get('stdin',''),c.get('files',[]))
                if c.get('expected_error'):
                    self.assertNotEqual(run.returncode,0)
                    self.assertIn(c['expected_error'],run.stderr)
                else:
                    self.assertEqual(run.returncode,0,run.stderr)
                    self.assertEqual(run.stdout,c.get('output',''))
                self.assertTrue(b['ru'] and b['uz'])
        for invalid in ('unrelated',[],None):
            with self.assertRaises(ValidationError):validate_config({'lesson_slug':invalid})

    def test_html_css_lesson_reference_topics_are_covered(self):
        from .content.web_course import LESSONS as WEB
        from .content.html_reference import ENTRIES as HTML
        from .content.css_reference import ENTRIES as CSS
        keys={b[0] for b in HTML}|{b['key'] for b in CSS}
        topics={topic for lesson in WEB for block in lesson['blocks'] for topic in block.get('config',{}).get('topics',[])}
        self.assertFalse(topics-keys)

class AccessTests(TestCase):
    def test_reference_is_bilingual_revocable_and_does_not_rewrite_lessons(self):
        call_command('seed_subjects',stdout=StringIO())
        call_command('seed_python_lessons',publish=True,stdout=StringIO())
        before=list(Content.objects.filter(kind='lesson').values())
        call_command('update_python_reference',stdout=StringIO())
        ids=list(Content.objects.get(slug='python-reference').blocks.values_list('id',flat=True))
        call_command('update_python_reference',stdout=StringIO())
        self.assertEqual(ids,list(Content.objects.get(slug='python-reference').blocks.values_list('id',flat=True)))
        self.assertEqual(before,list(Content.objects.filter(kind='lesson').values()))
        url='/api/content/python-reference/'
        self.assertEqual(self.client.get(url).status_code,403)
        u=User.objects.create_user('python-reference-reader');AccessRequest.objects.create(user=u,status='approved');self.client.force_login(u)
        for lang in ('ru','uz'):
            response=self.client.get(url+'?lang='+lang);self.assertEqual(response.status_code,200)
            data=response.json();self.assertEqual(len(data['blocks']),len(ENTRIES));self.assertEqual(len(data['related']),23)
            self.assertTrue(all(b['config']['lesson_slug'] in {r['slug'] for r in data['related']} for b in data['blocks']))
        AccessRequest.objects.filter(user=u).update(status='revoked')
        self.assertEqual(self.client.get(url).status_code,403)
