"""Install homework without touching the lessons or classroom practice."""

from django.core.management.base import BaseCommand, CommandError

from learning.content.web.html_revision import HTML_LESSONS
from learning.models import Content
from .seed_web_resources import Command as WebResourceSeeder


class Command(BaseCommand):
    help = 'Install the six independent HTML homework sets.'

    def add_arguments(self, parser):
        parser.add_argument('--publish', action='store_true')

    def handle(self, *args, **options):
        slugs = [lesson['slug'] for lesson in HTML_LESSONS]
        if Content.objects.filter(subject__slug='html', kind='lesson', slug__in=slugs).count() != len(slugs):
            raise CommandError('Install the six HTML lessons with seed_web_lessons or update_html_course first.')
        WebResourceSeeder(stdout=self.stdout).install_html_homework(options['publish'])
