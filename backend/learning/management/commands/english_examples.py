"""Migrate example vocabulary only. Keep UI, permissions, block identities and order."""
import json
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import transaction
from learning.models import LessonBlock,BlockTranslation,TeacherTaskSolution
from learning.example_language import english_example,english_explanation,english_config

class Command(BaseCommand):
    help='Use shared simple English in code, sample data and output, preserving RU/UZ prose.'

    @transaction.atomic
    def handle(self,*args,**options):
        block_changes=[];translation_changes=[];solution_changes=[]
        for b in LessonBlock.objects.all():
            code=english_example(b.code);config=english_config(b.config)
            if code!=b.code or config!=b.config:
                block_changes.append((b,{'code':b.code,'config':b.config},code,config))
        for t in BlockTranslation.objects.all():
            text=english_explanation(t.text);hint=english_explanation(t.hint)
            if text!=t.text or hint!=t.hint:
                translation_changes.append((t,{'text':t.text,'hint':t.hint},text,hint))
        for t in TeacherTaskSolution.objects.all():
            code=english_example(t.code);files=english_config(t.files)
            if code!=t.code or files!=t.files:
                solution_changes.append((t,{'code':t.code,'files':t.files},code,files))
        if block_changes or translation_changes or solution_changes:
            folder=Path(settings.BASE_DIR)/'local-backups';folder.mkdir(exist_ok=True)
            path=folder/'examples-before-english.json'
            if not path.exists():
                path.write_text(json.dumps({
                    'blocks':[dict(id=b.id,**old) for b,old,*_ in block_changes],
                    'translations':[dict(id=t.id,**old) for t,old,*_ in translation_changes],
                    'private_solutions':[dict(id=t.id,**old) for t,old,*_ in solution_changes],
                },ensure_ascii=False,indent=2))
        for b,_,code,config in block_changes:
            b.code=code;b.config=config;b.full_clean();b.save(update_fields=['code','config'])
        for t,_,text,hint in translation_changes:
            t.text=text;t.hint=hint;t.full_clean();t.save(update_fields=['text','hint'])
        for t,_,code,files in solution_changes:
            t.code=code;t.files=files;t.full_clean();t.save(update_fields=['code','files'])
        self.stdout.write(self.style.SUCCESS(f'English examples: {len(block_changes)} blocks, {len(translation_changes)} descriptions, {len(solution_changes)} private solutions.'))
