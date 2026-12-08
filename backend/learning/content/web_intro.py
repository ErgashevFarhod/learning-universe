"""Public orientation, outside the numbered 16-session HTML/CSS curriculum.
Original RU/UZ teaching narrative and activities; technical sources in docs/HTML_ZERO.md.
"""
from .web.html_explanations import explain

SLUG = 'html-00-digital-world'
SCENES = {'portal','computer','recipe','memory','bits','network','packets','browser','address','dns','journey','protocol','https','offline','layers','backend','database','roadmap','editor','install','workshop','quiz'}
CHAPTERS = ('hello','machine','network','browser','building','tools','first-page','finish')
BLOCKS = []

def screen(key,chapter,scene,ru,uz,code=''):
    BLOCKS.append(dict(key=key,kind='theory',code=code,visualization='',correct_answer='',
        ru=ru,uz=uz,hint_ru='',hint_uz='',
        config={'slide_type':'explanation','intro_scene':scene,'intro_chapter':chapter}))

# Owner 2026-12-05: trial lesson 1 of 3 — short, simple, creative; 13 screens.
# Screen text lives in web/html_explanations.txt; explain() fills it in.
for _key,_chapter,_scene in (
    ('welcome','hello','portal'),
    ('computer','machine','computer'),
    ('bits','machine','bits'),
    ('internet','network','packets'),
    ('dns','browser','dns'),
    ('protocol','browser','protocol'),
    ('journey','browser','journey'),
    ('connection','browser','offline'),
    ('layers','building','layers'),
    ('backend','building','backend'),
    ('install','tools','install'),
    ('first-page','first-page','workshop'),
    ('remember','finish','quiz'),
):
    screen(_key,_chapter,_scene,'','')

FIRST_PAGE = '''<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>My first page</title>
</head>
<body>
    <h1>Hello!</h1>
    <p>I made this page.</p>
</body>
</html>'''
BLOCKS[[b['key'] for b in BLOCKS].index('first-page')]['code']=FIRST_PAGE

LESSON = dict(slug=SLUG,subject='html',position=0,blocks=BLOCKS,
    ru=dict(title='00 · Как браузер открывает страницу',summary='Разберём путь веб-страницы и создадим свой HTML-файл.',prerequisites='Можно начать в браузере. VS Code понадобится для работы с файлами.',objectives='Объяснить путь страницы простыми словами. Различить браузер и сайт, frontend и backend. Создать, сохранить и открыть свой HTML-файл.'),
    uz=dict(title='00 · Brauzer sahifani qanday ochadi',summary='Veb-sahifa yo‘lini ko‘ramiz va o‘z HTML faylimizni yaratamiz.',prerequisites='Brauzerda boshlash mumkin. Fayllar bilan ishlash uchun VS Code kerak bo‘ladi.',objectives='Sahifa yo‘lini oddiy tushuntirish. Brauzer/sayt va frontend/backendni ajratish. HTML fayl yaratish, saqlash va ochish.'))

LESSON = explain(LESSON)
