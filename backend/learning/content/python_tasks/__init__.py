"""23 seven-task collections. Rehearsal uses our existing original lesson exercises."""
from copy import deepcopy
from importlib import import_module
from learning.content.python_course import LESSONS
from .applied import T
from .homework import H

def short_title(text):
    title=text.split(". ")[0]
    return title if len(title)<=90 else title[:87].rsplit(" ",1)[0]+"…"

COLLECTIONS=[]
for lesson in LESSONS:
    number=lesson['number'];module=import_module(f'learning.content.python.lesson{number:02}')
    groups=list(module.PAIRS.values())
    # Five stages spread across the whole lesson, preserving its order.
    indexes=[round(i*(len(groups)-1)/4) for i in range(5)]
    tasks=[]
    # 2026-11-14: homework must differ from the in-lesson exercises -> new tasks 1–5.
    if number in H:
        indexes=[]
        tasks=[{**deepcopy(item),'origin':'homework-2026-11','starter':''} for item in H[number]]
    for index in indexes:
        public,solution=groups[index][0];d=deepcopy(public)
        tasks.append(dict(title_ru=short_title(d['prompt_ru']),title_uz=short_title(d['prompt_uz']),
            prompt_ru=d['prompt_ru'],prompt_uz=d['prompt_uz'],solution=solution,expected_output=d['expected_output'],
            sample_input=d.get('sample_input'),files=d.get('files',[]),
            solution_files=deepcopy(getattr(module,'SOLUTION_FILES',{}).get(d['id'],d.get('files',[]))),
            starter=d.get('starter',''),origin='local-rehearsal'))
    for extra in T[number]:tasks.append({**deepcopy(extra),'origin':'original-applied' if number>=19 else 'original-algorithmic','starter':''})
    for index,task in enumerate(tasks,1):task['key']=f'task-{index:02}'
    COLLECTIONS.append(dict(number=number,slug=f'python-lesson-{number:02}-tasks',lesson_slug=lesson['slug'],
        ru_title=f'{number:02} · Задачи — '+lesson['ru']['title'].split(' · ',1)[-1],
        uz_title=f'{number:02} · Masalalar — '+lesson['uz']['title'].split(' · ',1)[-1],tasks=tasks))
BY_SLUG={c['slug']:c for c in COLLECTIONS}

def task_blocks(collection):
    blocks=[]
    for task in collection['tasks']:
        config={'lesson_format':'python-notes','output':task['expected_output']}
        if task['sample_input'] is not None:config['stdin']=task['sample_input']
        if task['files']:config['files']=task['files']
        for suffix,code,ru,uz,metadata in [
            ('instructions','',task['title_ru']+'\n\n'+task['prompt_ru'],task['title_uz']+'\n\n'+task['prompt_uz'],config),
            ('starter',task['starter'],'Ваш код','Sizning kod',{'lesson_format':'python-notes'})]:
            blocks.append(dict(key=task['key']+'-'+suffix,kind='theory',code=code,config=metadata,ru=ru,uz=uz))
    return blocks
