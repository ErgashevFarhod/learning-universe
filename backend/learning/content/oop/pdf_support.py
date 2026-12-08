"""Shared source helpers for the scoped PDF revision of lessons43–45."""
from .common import block

def section(blocks,key,ru,uz,code='',output=None,page=None,before=0,**extra):
    item=block(key,'theory',ru,uz,code=code,output=output)
    if page is not None:item['config']['pdf_page']=page
    if code:item['config']['code_after']=before
    item['config'].update(extra)
    blocks.append(item)
    return item

def practice(blocks,key,ru,uz,code,answer,hint_ru,hint_uz):
    blocks.append(block(key,'practice',ru,uz,code=code,answer=str(answer),hint_ru=hint_ru,hint_uz=hint_uz))

def task_blocks(tasks):
    blocks=[]
    for task in tasks:
        key=task['key']
        blocks.append(block(key+'-instructions','theory',task['title_ru']+'\n\n'+task['ru'],task['title_uz']+'\n\n'+task['uz'],hint_ru=task.get('hint_ru',''),hint_uz=task.get('hint_uz','')))
        if task.get('source'):
            blocks.append(block(key+'-source','code','Код из задания','Masala kodi',code=task['source']))
        blocks.append(block(key+'-check','code','Проверь себя','O‘zingizni tekshiring',code=task['check']))
        blocks.append(block(key+'-starter','code','Ваш Python','Sizning Python',code=task.get('starter','')))
    return blocks
