from django.core.management.base import BaseCommand
from learning.models import Subject
class Command(BaseCommand):
    help='Create only the six subject identities; never empty lessons or users.'
    def handle(self,*args,**options):
        for position,(slug,ru,uz) in enumerate([('html','HTML','HTML'),('css','CSS','CSS'),('bulma','Bulma','Bulma'),('python','Python','Python'),('oop','ООП','OOP'),('django','Django','Django')],1):
            Subject.objects.get_or_create(slug=slug,defaults={'title_ru':ru,'title_uz':uz,'position':position})
        self.stdout.write(self.style.SUCCESS('Six subjects ready.'))
