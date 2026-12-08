"""Bounded Python teaching metadata; student code never executes on Django."""
import re
from django.core.exceptions import ValidationError

PUBLIC_KEYS=('lesson_format','output','code_after','expected_error','inline_practice','python_visual','stdin','files','lesson_slug')

def validate_files(files):
    def fail(): raise ValidationError({'config':'Invalid Python lesson files.'})
    if not isinstance(files,list) or len(files)>3: fail()
    names=set();total=0
    for f in files:
        if not isinstance(f,dict) or set(f)!={'name','code'}: fail()
        name=f['name'];code=f['code']
        if not isinstance(name,str) or not re.fullmatch(r'[a-z][a-z0-9_-]{0,49}\.(py|txt|json)',name):fail()
        if name in names or name in {n+'.py' for n in ('main','math','random','json','sys','os','builtins','types','collections','pathlib')}:fail()
        if not isinstance(code,str) or len(code)>12000:fail()
        names.add(name);total+=len(code)
    if total>24000:fail()

def validate_config(config):
    def fail(): raise ValidationError({'config':'Invalid Python lesson metadata.'})
    if not isinstance(config,dict): fail()
    if 'lesson_format' in config and config['lesson_format']!='python-notes': fail()
    if 'files' in config: validate_files(config['files'])
    if 'lesson_slug' in config:
        from .content.python_course import LESSONS
        if not isinstance(config['lesson_slug'],str) or config['lesson_slug'] not in {item['slug'] for item in LESSONS}:fail()
    if 'output' in config and (not isinstance(config['output'],str) or len(config['output'])>20000): fail()
    if 'expected_error' in config and config['expected_error'] not in ('NameError','SyntaxError','TypeError','ValueError','ZeroDivisionError','IndexError'): fail()
    if 'stdin' in config and (not isinstance(config['stdin'],str) or len(config['stdin'])>4000): fail()
    if 'code_after' in config and (type(config['code_after']) is not int or not 0<=config['code_after']<=20): fail()
    if 'python_visual' in config and (config.get('lesson_format')!='python-notes' or config['python_visual'] not in ('bridge','ecosystem','companies','frameworks','execution','types','memory','walk','branch','logic','for-loop','string-index','split-join')): fail()
    if 'inline_practice' not in config: return
    tasks=config['inline_practice']
    if config.get('lesson_format')!='python-notes' or not isinstance(tasks,list) or len(tasks)!=2: fail()
    ids=set()
    for t in tasks:
        if not isinstance(t,dict) or set(t)-{'sample_input','files'}!={'id','prompt_ru','prompt_uz','starter','expected_output'}: fail()
        if not isinstance(t['id'],str) or not re.fullmatch(r'[a-z][a-z0-9-]{0,60}',t['id']) or t['id'] in ids: fail()
        ids.add(t['id'])
        if 'files' in t:validate_files(t['files'])
        if 'sample_input' in t and (not isinstance(t['sample_input'],str) or len(t['sample_input'])>4000): fail()
        for key in ('prompt_ru','prompt_uz'):
            if not isinstance(t[key],str) or not 1<=len(t[key])<=3000: fail()
        if not isinstance(t['starter'],str) or len(t['starter'])>20000: fail()
        if not isinstance(t['expected_output'],str) or len(t['expected_output'])>2000: fail()

def public_config(config):
    validate_config(config)
    return {key:config[key] for key in PUBLIC_KEYS if key in config}
