from ..web_lessons import screen

def lesson(number,slug,ru_title,uz_title,ru_summary,uz_summary,ru_before,uz_before,ru_goal,uz_goal,blocks):
    return dict(slug=slug,subject='html' if number<=6 else 'css',position=number,
        ru=dict(title=f'{number:02} · {ru_title}',summary=ru_summary,prerequisites=ru_before,objectives=ru_goal),
        uz=dict(title=f'{number:02} · {uz_title}',summary=uz_summary,prerequisites=uz_before,objectives=uz_goal),blocks=blocks)

def lab(key,ru,uz,html,css='',kind='css-property',property='',values=(),selector='.demo'):
    result=screen(key,'visualization',ru,uz,html,css,lab=kind)
    if property:result['config']['control']={'property':property,'values':list(values),'selector':selector}
    return result

def check(key,ru,uz,answer,hint_ru,hint_uz,html='',css=''):
    return screen(key,'practice',ru,uz,html,css,answer=str(answer),hint_ru=hint_ru,hint_uz=hint_uz)
