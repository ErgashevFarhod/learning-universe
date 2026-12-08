from io import StringIO
from django.test import SimpleTestCase, TestCase
from django.core.management import call_command
from django.contrib.auth.models import User
from .models import Content, LessonBlock, BlockTranslation, AccessRequest
from .content.python_course import LESSONS
from .content.python.details import ADDITIONS
from .test_python_continuation import execute_lesson

class DetailExecutionTests(SimpleTestCase):
    def test_all_new_examples_and_nested_paths(self):
        for number, additions in ADDITIONS.items():
            for _,b in additions:
                with self.subTest(lesson=number,key=b['key']):
                    result=execute_lesson(b['code'],b['config'].get('stdin',''))
                    self.assertEqual(result.stdout,b['config']['output'])
                    if b['config'].get('expected_error'):
                        self.assertNotEqual(result.returncode,0)
                        self.assertIn(b['config']['expected_error'],result.stderr)
                    else:self.assertEqual(result.returncode,0,result.stderr)
        blocks={b['key']:b for b in LESSONS[2]['blocks']}
        nested=blocks['detail-nested-dialogue']['code']
        for stdin,expected in [('15\n','Too young\n'),('18\nother\n','Hello\nBye\n')]:
            result=execute_lesson(nested,stdin)
            self.assertEqual(result.returncode,0,result.stderr);self.assertEqual(result.stdout,expected)
        comparison=blocks['detail-if-versus-elif']['code']
        for number,expected in [(0,'Two if:\nEven\nif/elif:\nEven\n'),(-2,'Two if:\nEven\nif/elif:\nEven\n'),(3,'Two if:\nPositive\nif/elif:\nPositive\n')]:
            self.assertEqual(execute_lesson(comparison.replace('number = 6',f'number = {number}')).stdout,expected)

class DetailInstallTests(TestCase):
    def test_inserts_only_missing_preserves_edits_and_access(self):
        call_command('seed_subjects',stdout=StringIO())
        call_command('seed_python_lessons',publish=True,stdout=StringIO())
        call_command('update_python_reference',stdout=StringIO())
        # Simulate the pre-addition database while preserving a teacher edit.
        added_keys={b['key'] for additions in ADDITIONS.values() for _,b in additions}
        LessonBlock.objects.filter(key__in=added_keys).delete()
        LessonBlock.objects.filter(content__slug='python-reference',key__contains='-detail-').delete()
        original=LessonBlock.objects.get(content__slug=LESSONS[2]['slug'],key='comparison')
        original.translations.filter(language='ru').update(text='Teacher edit: preserve me')
        before=list(LessonBlock.objects.order_by('id').values('id','key','kind','code','config','visualization','correct_answer','content_id'))
        translations=list(BlockTranslation.objects.order_by('id').values())
        contents=list(Content.objects.values())
        call_command('add_python_details',stdout=StringIO())
        call_command('add_python_details',stdout=StringIO())
        self.assertEqual(list(Content.objects.values()),contents)
        self.assertEqual(list(LessonBlock.objects.filter(id__in=[b['id'] for b in before]).order_by('id').values('id','key','kind','code','config','visualization','correct_answer','content_id')),before)
        self.assertEqual(list(BlockTranslation.objects.filter(id__in=[t['id'] for t in translations]).order_by('id').values()),translations)
        for lesson in LESSONS:
            content=Content.objects.get(slug=lesson['slug'])
            self.assertEqual(list(content.blocks.values_list('key',flat=True)),[b['key'] for b in lesson['blocks']])
        url='/api/content/'+LESSONS[2]['slug']+'/'
        self.assertEqual(self.client.get(url).status_code,403)
        user=User.objects.create_user('detail-review');AccessRequest.objects.create(user=user,status='approved')
        self.client.force_login(user)
        for lang in ('ru','uz'):
            data=self.client.get(url+'?lang='+lang).json()
            self.assertTrue(any(b['key']=='detail-nested-dialogue' for b in data['blocks']))
        AccessRequest.objects.filter(user=user).update(status='revoked')
        self.assertEqual(self.client.get(url).status_code,403)
