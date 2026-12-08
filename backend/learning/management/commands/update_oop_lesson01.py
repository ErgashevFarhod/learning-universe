"""Kept for compatibility: same as `update_oop_revision --lesson 1`."""
from django.core.management import call_command
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Install the revised OOP lesson 01 (alias of update_oop_revision --lesson 1).'

    def handle(self, *args, **options):
        call_command('update_oop_revision', lesson=1, stdout=self.stdout)
