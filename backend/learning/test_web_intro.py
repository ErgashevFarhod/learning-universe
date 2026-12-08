from io import StringIO
from django.test import TestCase,SimpleTestCase
from django.core.management import call_command
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from .models import Content,LessonBlock,AccessRequest
from .content.web_intro import LESSON,SLUG,SCENES,CHAPTERS
from .web_content import validate_config

class IntroSourceTests(SimpleTestCase):
    def test_short_bilingual_sequence_and_allowlisted_scenes(self):
        blocks=LESSON['blocks'];self.assertEqual(len(blocks),13)
        self.assertEqual({b['config']['intro_chapter'] for b in blocks},set(CHAPTERS))
        self.assertEqual(len({b['key'] for b in blocks}),13)
        for b in blocks:
            validate_config(b['config']);self.assertIn(b['config']['intro_scene'],SCENES)
            for language in ('ru', 'uz'):
                title, explanation = b[language].split('\n\n', 1)
                self.assertTrue(title.strip() and explanation.strip())
                self.assertLessEqual(len(explanation.split()), 60)
            self.assertFalse(b['correct_answer'])
        for scene in ('script',None,[],{}):
            with self.assertRaises(ValidationError):validate_config({'intro_scene':scene,'intro_chapter':'hello'})
        with self.assertRaises(ValidationError):validate_config({'intro_scene':'portal','intro_chapter':'hidden'})

class IntroAccessTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_subjects',stdout=StringIO())
        call_command('seed_web_lessons',publish=True,stdout=StringIO())
        call_command('seed_web_intro',publish=True,stdout=StringIO())

    def test_only_published_intro_is_public_not_private_lessons_or_answers(self):
        item=Content.objects.get(slug=SLUG)
        other=Content.objects.filter(subject__slug='html',kind='lesson').exclude(slug=SLUG).first()
        for language in ('ru','uz'):
            response=self.client.get(f'/api/content/{SLUG}/?lang={language}')
            self.assertEqual(response.status_code,200)
            data=response.json();self.assertEqual(len(data['blocks']),13)
            self.assertIn('intro_scene',data['blocks'][0]['config'])
            self.assertFalse(data['can_view_teacher_answers'])
            listing=self.client.get(f'/api/content/?subject=html&kind=lesson&lang={language}').json()
            self.assertEqual([i['slug'] for i in listing['items']],[SLUG])
        for slug in (other.slug,'python-01-first-program','html-00-anything'):
            self.assertEqual(self.client.get(f'/api/content/{slug}/').status_code,403)
        self.assertEqual(self.client.get('/api/content/?subject=html&kind=reference').status_code,403)
        self.assertEqual(self.client.get(f'/api/content/{SLUG}/?preview=1').status_code,403)
        self.assertEqual(self.client.post(f'/api/content/{SLUG}/answer/remember/',data='{"answer":"1"}',content_type='application/json').status_code,403)
        item.published=False;item.save()
        self.assertEqual(self.client.get(f'/api/content/{SLUG}/').status_code,403)

    def test_revocation_retains_only_public_intro_and_missing_translation_fails_closed(self):
        user=User.objects.create_user('intro-review');AccessRequest.objects.create(user=user,status='approved')
        self.client.force_login(user)
        other=Content.objects.filter(subject__slug='html',kind='lesson').exclude(slug=SLUG).first()
        self.assertEqual(self.client.get(f'/api/content/{other.slug}/').status_code,200)
        AccessRequest.objects.filter(user=user).update(status='revoked')
        self.assertEqual(self.client.get(f'/api/content/{other.slug}/').status_code,403)
        self.assertEqual(self.client.get(f'/api/content/{SLUG}/').status_code,200)
        Content.objects.get(slug=SLUG).blocks.first().translations.filter(language='uz').delete()
        self.assertEqual(self.client.get(f'/api/content/{SLUG}/').status_code,404)
        self.assertEqual(self.client.get('/api/content/?subject=html&kind=lesson').json()['items'],[])

    def test_seed_is_idempotent_preserves_teacher_edits_and_other_lessons(self):
        others=list(LessonBlock.objects.exclude(content__slug=SLUG).values())
        item=Content.objects.get(slug=SLUG);block=item.blocks.first();block.translations.filter(language='ru').update(text='Teacher edit')
        ids=list(item.blocks.values_list('id',flat=True))
        call_command('seed_web_intro',publish=True,stdout=StringIO())
        self.assertEqual(ids,list(item.blocks.values_list('id',flat=True)))
        self.assertEqual(block.translations.get(language='ru').text,'Teacher edit')
        self.assertEqual(others,list(LessonBlock.objects.exclude(content__slug=SLUG).values()))
