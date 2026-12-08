from io import StringIO
import re
from django.test import SimpleTestCase,TestCase
from django.core.management import call_command
from .models import Content,LessonBlock,BlockTranslation,Subject
from .example_language import english_example
from .content.python_course import LESSONS as PYTHON
from .content.oop_course import LESSONS as OOP

class ExampleVocabularyTests(SimpleTestCase):
    def test_shared_examples_use_english_and_identifiers_remain_valid(self):
        for lesson in PYTHON+OOP:
            for block in lesson['blocks']:
                self.assertFalse(re.search('[А-Яа-яЁё]',block['code']), (lesson['slug'],block['key']))
                self.assertFalse(re.search('[А-Яа-яЁё]',str(block['config'].get('output',''))))
        self.assertEqual(english_example('person = son\nsharik.name = "Шарик"'), 'person = number\nspot.name = "Spot"')

class ExampleMigrationTests(TestCase):
    def test_scoped_fields_and_idempotence(self):
        call_command('seed_subjects',stdout=StringIO())
        content=Content.objects.create(subject=Subject.objects.get(slug='python'),slug='example-language-test',kind='lesson',position=1)
        block=LessonBlock.objects.create(content=content,key='test',position=1,kind='theory',code='print("Xush kelibsiz")',config={'output':'Xush kelibsiz\n'})
        text='Проверьте условие. Напечатайте "Xush kelibsiz".'
        t=BlockTranslation.objects.create(block=block,language='ru',text=text)
        call_command('english_examples',stdout=StringIO());call_command('english_examples',stdout=StringIO())
        block.refresh_from_db();t.refresh_from_db()
        self.assertEqual(block.code,'print("Hello")')
        self.assertEqual(block.config['output'],'Hello\n')
        self.assertEqual(t.text,'Проверьте условие. Напечатайте "Hello".')
        self.assertEqual(block.position,1);self.assertEqual(block.key,'test')
