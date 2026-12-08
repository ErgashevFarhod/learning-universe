import subprocess,sys
from io import StringIO
from django.test import SimpleTestCase,TestCase
from django.core.management import call_command
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from .models import Content,AccessRequest
from .content.oop.reference import ENTRIES
from .oop_content import validate_config

class ReferenceExampleTests(SimpleTestCase):
    def test_every_example_runs_and_matches_its_published_output(self):
        self.assertEqual(len(ENTRIES),18)
        self.assertNotIn('@', ''.join(e['code'] for e in ENTRIES))  # no decorators in the course
        self.assertEqual(len({e["key"].split("-")[0] for e in ENTRIES}),7)
        for entry in ENTRIES:
            with self.subTest(key=entry['key']):
                result=subprocess.run([sys.executable,'-I','-c',entry['code']],capture_output=True,text=True,timeout=5)
                self.assertEqual(result.returncode,0,result.stderr)
                self.assertEqual(result.stdout,entry['config']['output'])
                self.assertTrue(entry['ru'] and entry['uz'] and entry['hint_ru'] and entry['hint_uz'])
        with self.assertRaises(ValidationError):validate_config({'lesson_slug':'unrelated-private-lesson'})

class ReferenceAccessTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_oop_lessons',publish=True,stdout=StringIO())
        cls.user=User.objects.create_user('reference-reader')
        AccessRequest.objects.create(user=cls.user,status='approved')

    def test_reference_update_preserves_lessons_and_serves_both_languages_privately(self):
        before={item.slug:(list(item.translations.values()),list(item.blocks.values())) for item in Content.objects.all()}
        call_command('update_oop_reference',stdout=StringIO())
        ids=list(Content.objects.get(slug='oop-reference').blocks.values_list('id',flat=True))
        call_command('update_oop_reference',stdout=StringIO())
        self.assertEqual(list(Content.objects.get(slug='oop-reference').blocks.values_list('id',flat=True)),ids)
        for slug,(translations,blocks) in before.items():
            self.assertEqual(list(Content.objects.get(slug=slug).translations.values()),translations)
            self.assertEqual(list(Content.objects.get(slug=slug).blocks.values()),blocks)
        url='/api/content/oop-reference/'
        self.assertEqual(self.client.get(url).status_code,403)
        self.client.force_login(self.user)
        payloads=[]
        for lang in ('ru','uz'):
            r=self.client.get(url+'?lang='+lang);self.assertEqual(r.status_code,200)
            data=r.json();payloads.append(data)
            self.assertEqual(len(data["blocks"]),18)
            self.assertEqual(len(data["related"]),4)
            self.assertTrue(all(b['config']['lesson_slug'] in {l['slug'] for l in data['related']} for b in data['blocks']))
            self.assertNotIn('correct_answer',r.content.decode())
            self.assertIn('no-store',r.headers['Cache-Control'])
        self.assertNotEqual(payloads[0]['title'],payloads[1]['title'])
        self.assertEqual([b['code'] for b in payloads[0]['blocks']],[b['code'] for b in payloads[1]['blocks']])
        AccessRequest.objects.filter(user=self.user).update(status='revoked')
        self.assertEqual(self.client.get(url).status_code,403)
