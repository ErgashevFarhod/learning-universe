from io import StringIO
from django.core.management import call_command
from django.test import TestCase
from django.contrib.auth.models import User
from .models import AccessRequest, Content, BlockTranslation
from .content.html_reference import SLUG, ENTRIES

class HtmlReferenceTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_html_reference', publish=True, stdout=StringIO())
        cls.user=User.objects.create_user('reference-reader')
        cls.access=AccessRequest.objects.create(user=cls.user,status='approved')
    def test_local_reference_bilingual_private_and_revocable(self):
        url=f'/api/content/{SLUG}/'
        self.assertEqual(self.client.get(url).status_code,403)
        self.client.force_login(self.user)
        ru=self.client.get(url+'?lang=ru');uz=self.client.get(url+'?lang=uz')
        self.assertEqual(ru.status_code,200);self.assertEqual(uz.status_code,200)
        self.assertIn('no-store',ru.headers['Cache-Control'])
        self.assertEqual(len(ru.json()['blocks']),len(ENTRIES))
        self.assertEqual([b['code'] for b in ru.json()['blocks']],[b['code'] for b in uz.json()['blocks']])
        self.assertNotEqual(ru.json()['blocks'][0]['text'],uz.json()['blocks'][0]['text'])
        listing=self.client.get('/api/content/?subject=html&kind=reference&lang=ru').json()
        self.assertEqual(listing['items'][0]['slug'],SLUG)
        AccessRequest.objects.filter(user=self.user).update(status='revoked')
        self.assertEqual(self.client.get(url).status_code,403)
    def test_seed_preserves_editor_changes_and_incomplete_translation_fails_closed(self):
        item=Content.objects.get(slug=SLUG);t=item.translations.get(language='ru');t.title='Teacher edit';t.save()
        call_command('seed_html_reference',publish=True,stdout=StringIO());t.refresh_from_db()
        self.assertEqual(t.title,'Teacher edit');self.assertEqual(item.blocks.count(),len(ENTRIES))
        BlockTranslation.objects.filter(block__content=item,language='uz').first().delete()
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(f'/api/content/{SLUG}/').status_code,404)
