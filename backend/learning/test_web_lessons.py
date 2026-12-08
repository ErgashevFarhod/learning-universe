import json
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from django.test import TestCase
from django.test.utils import override_settings
from django.core.management import call_command
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from .models import Content, AccessRequest

class WebLessonTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_html_reference',publish=True,stdout=StringIO())
        call_command('seed_web_lessons',publish=True,stdout=StringIO())
        cls.user=User.objects.create_user('web-student')
        AccessRequest.objects.create(user=cls.user,status='approved')
    def setUp(self): self.client.force_login(self.user)
    def test_bilingual_slides_and_lab_metadata_no_answer_leak(self):
        for slug,count in [('html-document',15),('css-flexbox',11)]:
            ru=self.client.get(f'/api/content/{slug}/?lang=ru');uz=self.client.get(f'/api/content/{slug}/?lang=uz')
            self.assertEqual(ru.status_code,200);self.assertEqual(uz.status_code,200)
            self.assertEqual(len(ru.json()['blocks']),count)
            self.assertEqual([b['code'] for b in ru.json()['blocks']],[b['code'] for b in uz.json()['blocks']])
            self.assertNotIn('correct_answer',ru.content.decode())
            self.assertNotEqual(ru.json()['title'],uz.json()['title'])
            self.assertTrue(all(b['config'].get('slide_type') for b in ru.json()['blocks']))
        css=self.client.get('/api/content/css-flexbox/').json()
        self.assertEqual(css['blocks'][2]['config']['lab'],'flexbox')
    def test_numeric_practice_and_current_access(self):
        url='/api/content/css-flexbox/answer/wrap-rows/'
        self.assertTrue(self.client.post(url,json.dumps({'answer':'2','language':'uz'}),content_type='application/json').json()['correct'])
        self.assertFalse(self.client.post(url,json.dumps({'answer':'3'}),content_type='application/json').json()['correct'])
        AccessRequest.objects.filter(user=self.user).update(status='revoked')
        self.assertEqual(self.client.get('/api/content/css-flexbox/').status_code,403)
        self.assertEqual(self.client.post(url,json.dumps({'answer':'2'}),content_type='application/json').status_code,403)
    def test_linked_reference_topic_round_trip(self):
        ref=self.client.get('/api/content/html-reference/').json()
        linked=next(r for r in ref['related'] if r['slug']=='html-document')
        self.assertEqual(linked['topics']['document-html'],'skeleton')
        Content.objects.filter(slug='html-document').update(published=False)
        self.assertNotIn('html-document',[r['slug'] for r in self.client.get('/api/content/html-reference/').json()['related']])
    def test_validation_and_seed_preserves_edits(self):
        item=Content.objects.get(slug='css-flexbox');block=item.blocks.get(key='direction')
        block.config['lab']='run-arbitrary-code'
        with self.assertRaises(ValidationError):block.full_clean()
        for value in [{},[],42]:
            block.config={'slide_type':value}
            with self.assertRaises(ValidationError):block.full_clean()
        translation=item.translations.get(language='ru');translation.title='Teacher title';translation.save()
        call_command('seed_web_lessons',publish=True,stdout=StringIO());translation.refresh_from_db()
        self.assertEqual(translation.title,'Teacher title')
        self.assertEqual(Content.objects.filter(kind='lesson',subject__slug__in=['html','css']).count(),16)

    def test_all_sixteen_lessons_complete_bilingual_and_practice_answers(self):
        from .content.web_course import LESSONS
        self.assertEqual([d['position'] for d in LESSONS],list(range(1,17)))
        for data in LESSONS:
            with self.subTest(lesson=data['slug']):
                url=f"/api/content/{data['slug']}/"
                ru=self.client.get(url+'?lang=ru');uz=self.client.get(url+'?lang=uz')
                self.assertEqual(ru.status_code,200);self.assertEqual(uz.status_code,200)
                self.assertEqual(len(ru.json()['blocks']),len(data['blocks']))
                self.assertEqual(ru.json()['blocks'][-1]['config']['slide_type'],'summary')
                self.assertEqual([b['key'] for b in ru.json()['blocks']],[b['key'] for b in uz.json()['blocks']])
                for block in data['blocks']:
                    if block['kind']=='practice':
                        for lang in ('ru','uz'):
                            response=self.client.post(url+f"answer/{block['key']}/",json.dumps({'answer':block['correct_answer'],'language':lang}),content_type='application/json')
                            self.assertEqual(response.status_code,200);self.assertTrue(response.json()['correct'])
        for subject,count in [('html',6),('css',10)]:
            self.assertEqual(len(self.client.get(f'/api/content/?subject={subject}&kind=lesson&lang=ru').json()['items']),count)

    def test_bad_lab_controls_fail_closed(self):
        block=Content.objects.get(slug='css-start').blocks.get(key='try-color')
        for control in [None,{'property':'background-image','selector':'.demo','values':['url(secret)','none']},{'property':'color','selector':'body;script','values':['red','blue']},{'property':'color','selector':'.demo','values':['red','</style>']}]:
            block.config['control']=control
            with self.assertRaises(ValidationError):block.full_clean()

    def test_resume_single_lesson_does_not_duplicate_or_overwrite(self):
        item=Content.objects.get(slug='html-document')
        before=list(item.blocks.values('key','code','config','updated_at')) if hasattr(item.blocks.model,'updated_at') else list(item.blocks.values('key','code','config'))
        call_command('seed_web_lessons',lesson=1,publish=True,stdout=StringIO())
        self.assertEqual(list(item.blocks.values('key','code','config')),before)
        self.assertEqual(Content.objects.filter(kind='lesson',subject__slug__in=['html','css']).count(),16)

    def test_html_first_lesson_update_preserves_blocks_and_practice(self):
        lesson = Content.objects.get(slug='html-document')
        lesson.blocks.filter(key__in=['encoding', 'live-server']).delete()
        for position, block in enumerate(lesson.blocks.all(), 1):
            block.position = position
            block.save(update_fields=['position'])
        purpose = lesson.blocks.get(key='purpose').translations.get(language='ru')
        purpose.text = 'Teacher notes'
        purpose.save(update_fields=['text'])
        original = {block.key: (block.pk, block.correct_answer) for block in lesson.blocks.all()}

        with TemporaryDirectory() as directory, override_settings(BASE_DIR=Path(directory)):
            call_command('update_html_first_lesson', stdout=StringIO())
            keys = list(lesson.blocks.values_list('key', flat=True))
            self.assertEqual(keys[2:7], ['file', 'skeleton', 'encoding', 'live-server', 'head-body'])
            self.assertTrue((Path(directory) / 'local-backups' / 'html-01-before-vscode-walkthrough.json').is_file())
            purpose.refresh_from_db()
            self.assertEqual(purpose.text, 'Teacher notes')
            for block in lesson.blocks.filter(key__in=original):
                self.assertEqual((block.pk, block.correct_answer), original[block.key])
            walkthrough = lesson.blocks.get(key='file').translations.get(language='ru')
            walkthrough.text = 'Edited walkthrough'
            walkthrough.save(update_fields=['text'])
            call_command('update_html_first_lesson', stdout=StringIO())
            walkthrough.refresh_from_db()
            self.assertEqual(walkthrough.text, 'Edited walkthrough')
            self.assertEqual(list(lesson.blocks.values_list('key', flat=True)), keys)

    def test_short_html_copy_updates_existing_screens_and_inserts_list_comparison(self):
        item = Content.objects.get(slug='html-text')
        item.blocks.filter(key='lists').delete()
        for position, block in enumerate(item.blocks.all(), 1):
            block.position = position
            block.save(update_fields=['position'])
        original = item.blocks.get(key='unordered')
        text = original.translations.get(language='ru')
        text.text = 'Старое объяснение'
        text.save(update_fields=['text'])
        with TemporaryDirectory() as directory, override_settings(BASE_DIR=Path(directory)):
            call_command('update_html_explanations', stdout=StringIO())
            call_command('update_html_explanations', stdout=StringIO())
            self.assertTrue((Path(directory) / 'local-backups' / 'html-before-short-explanations.json').is_file())
        data = self.client.get('/api/content/html-text/').json()['blocks']
        overview = next(i for i, block in enumerate(data) if block['key'] == 'lists')
        self.assertIn('**Маркированный список**', data[overview]['text'])
        self.assertIn('<ul>', data[overview]['code'])
        self.assertIn('<ol>', data[overview]['config']['comparison_html'])
        self.assertEqual(data[overview + 1]['key'], original.key)
        self.assertEqual(item.blocks.get(key='unordered').pk, original.pk)
