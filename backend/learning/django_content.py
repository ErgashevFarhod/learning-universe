"""Bounded declarative metadata, not browser-supplied code or component names."""
from django.core.exceptions import ValidationError
import re
STAGES=('goal','prerequisites','architecture','files','implementation','explanation','execution','result','practice','project')
LABS={'request','workspace','routing','relations','mtv','table-keys','migration','ownership','pages'}
# 2026-11-14: lessons rewritten in the HTML/CSS notes format (owner's style).
NOTES_SLIDES={'concept','explanation','code','practice','summary'}
NOTES_VISUALS={'static-dynamic','request','mtv-cafe','venv','files','it-worked','run-ways',
               'mvt-flow','project-apps','startapp-files','templates-where','first-page','url-match','url-chain','templates-folder'}
def validate_notes(config):
    def fail():raise ValidationError({'config':'Invalid Django notes screen.'})
    if set(config)-{'slide_type','file','output','alt_code','alt_file','alt_output','visual','added','alt_added'}:fail()
    for key in ('added','alt_added'):
        if key in config and (not isinstance(config[key],list) or len(config[key])>40 or any(type(n) is not int or not 0<n<200 for n in config[key])):fail()
    if config.get('slide_type') not in NOTES_SLIDES:fail()
    if 'visual' in config and config['visual'] not in NOTES_VISUALS:fail()
    for key,limit in (('file',160),('alt_file',160),('output',4000),('alt_output',4000),('alt_code',8000)):
        if key in config and (not isinstance(config[key],str) or len(config[key])>limit):fail()
def validate_config(config, kind='lesson'):
    def fail():raise ValidationError({'config':'Invalid Django lesson metadata.'})
    if not isinstance(config,dict):fail()
    if kind=='lesson' and 'slide_type' in config:
        return validate_notes(config)
    allowed = {'file', 'output'}
    if kind == 'lesson':
        allowed |= {'django_stage', 'django_lab', 'django_files'}
        if config.get('django_stage') not in STAGES:fail()
    elif kind == 'reference':
        allowed.add('lesson_slug')
        link = config.get('lesson_slug', '')
        if not isinstance(link, str) or not re.fullmatch(r'django-[0-9]{2}-[a-z0-9-]{1,60}', link):fail()
    if set(config) - allowed:fail()
    if 'django_lab' in config and (not isinstance(config['django_lab'],str) or config['django_lab'] not in LABS):fail()
    if 'django_files' in config:
        files=config['django_files']
        if not isinstance(files,list) or len(files)>20:fail()
        names=set();total=0
        for f in files:
            if not isinstance(f,dict) or set(f)!={'name','code','initial_code','ru','uz'}:fail()
            if not all(isinstance(v,str) for v in f.values()):fail()
            name=f['name']
            if not re.fullmatch(r'[a-zA-Z0-9_/.-]{1,120}',name) or name.startswith('/') or '..' in name.split('/') or name in names:fail()
            names.add(name)
            if any(len(f[k])>14000 for k in ('code','initial_code')) or any(len(f[k])>500 for k in ('ru','uz')):fail()
            total+=len(f['code'])+len(f['initial_code'])
        if total>60000:fail()
    for key,limit in [('file',160),('output',20000)]:
        if key in config and (not isinstance(config[key],str) or len(config[key])>limit):fail()
def public_config(config, kind):
    validate_config(config, kind)
    return config.copy()


def validate_solution_files(files):
    if not isinstance(files, list) or len(files) > 8:
        raise ValidationError({"files": "Invalid Django solution files."})
    names = set()
    for file in files:
        if not isinstance(file, dict) or set(file) != {"name", "code"}:
            raise ValidationError({"files": "Provide a name and code for each file."})
        name, code = file["name"], file["code"]
        if (
            not isinstance(name, str)
            or not re.fullmatch(r"[a-zA-Z0-9_.-]+(?:/[a-zA-Z0-9_.-]+)*", name)
            or len(name) > 120
            or any(part in {".", ".."} for part in name.split("/"))
            or name in names
            or not isinstance(code, str)
            or not 0 < len(code) <= 14000
        ):
            raise ValidationError({"files": "Invalid Django solution file."})
        names.add(name)
