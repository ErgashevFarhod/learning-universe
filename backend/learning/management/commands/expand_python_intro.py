"""Add the approved Python introduction without overwriting authored existing blocks."""
import json
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand,CommandError
from django.db import transaction
from learning.models import Content,LessonBlock,BlockTranslation
from learning.content.python.lesson01 import LESSON

class Command(BaseCommand):
    help='Expand Python lesson1 only; preserve existing blocks, IDs, translations and publication.'
    @transaction.atomic
    def handle(self,*args,**options):
        try:item=Content.objects.select_for_update().get(slug=LESSON['slug'],subject__slug='python',kind='lesson')
        except Content.DoesNotExist:raise CommandError('Install lesson1 with seed_python_lessons first.')
        folder=Path(settings.BASE_DIR)/'local-backups';folder.mkdir(exist_ok=True)
        backup=folder/'python-01-before-introduction.json'
        if not backup.exists():
            backup.write_text(json.dumps({'content':{'id':item.pk,'slug':item.slug,'published':item.published},'translations':list(item.translations.values()),'blocks':[dict(id=b.pk,key=b.key,kind=b.kind,code=b.code,position=b.position,config=b.config,visualization=b.visualization,correct_answer=b.correct_answer,translations=list(b.translations.values())) for b in item.blocks.all()]},ensure_ascii=False,indent=2))
        existing={b.key:b for b in item.blocks.all()}
        # Move positions out of the target range before reordering unique positions.
        # Retain any teacher-added keys after the authored sections, never delete them.
        for position,b in enumerate(existing.values(),1000):
            b.position=position;b.save(update_fields=['position'])
        for position,source in enumerate(LESSON['blocks'],1):
            if source['key'] in existing:
                b=existing.pop(source['key']);b.position=position;b.save(update_fields=['position']);continue
            b=LessonBlock(content=item,position=position,**{k:source[k] for k in ('key','kind','code','config','visualization','correct_answer')})
            b.full_clean();b.save()
            for lang in ('ru','uz'):BlockTranslation.objects.create(block=b,language=lang,text=source[lang],hint=source['hint_'+lang])
        for position,b in enumerate(existing.values(),len(LESSON['blocks'])+1):
            b.position=position;b.save(update_fields=['position'])
        self.stdout.write(f'Expanded {item.slug}: {item.blocks.count()} blocks. Existing content preserved.')
