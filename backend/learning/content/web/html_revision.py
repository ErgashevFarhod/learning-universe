"""Six HTML sessions. Reuse the existing screens and keep their keys."""
from copy import deepcopy

from ..web_lessons import HTML, screen
from .common import lesson
from .html_additions import apply as apply_additions
from .html_explanations import explain
from .lesson02 import LESSON as TEXT
from .lesson03 import LESSON as LINKS
from .lesson04 import LESSON as PATHS
from .lesson05 import LESSON as TABLES
from .lesson06 import LESSON as FORMS


def screens(source, *keys):
    by_key = {block['key']: block for block in source['blocks']}
    return [deepcopy(by_key[key]) for key in keys]


def renumber(source, number):
    result = deepcopy(source)
    result['position'] = number
    for language in ('ru', 'uz'):
        title = result[language]['title'].split(' · ', 1)[1]
        result[language]['title'] = f'{number:02} · {title}'
    return result


first = deepcopy(HTML)
first['ru']['objectives'] += ' Выбрать уровень заголовка и сделать первую ссылку внутри страницы.'
first['uz']['objectives'] += ' Sarlavha darajasini tanlash va sahifa ichida birinchi havolani yozish.'
index = next(i for i, block in enumerate(first['blocks']) if block['key'] == 'headings')
first['blocks'][index + 1:index + 1] = [
    *screens(TEXT, 'hierarchy'),
    screen('first-link', 'code',
           'Первая ссылка\nТекст между тегами a виден на странице. href задаёт цель перехода. Здесь #contact указывает на элемент с id="contact" ниже. Нажмите ссылку и проследите переход. Во втором занятии соберём из таких ссылок оглавление.',
           'Birinchi havola\na teglari orasidagi matn sahifada ko‘rinadi. href o‘tish manzilini belgilaydi. Bu yerda #contact pastdagi id="contact" elementiga olib boradi. Havolani bosib ko‘ring. Ikkinchi darsda shunday havolalardan mundarija tuzamiz.',
           '<h1>Book Club</h1>\n<a href="#contact">Find us</a>\n<h2 id="contact">Contact</h2>\n<p>Room 12</p>',
           topics=('links-anchor',)),
]

container_demo = screen(
    'span', 'comparison',
    'Почему div переносится, а span остаётся в строке\n'
    'В обоих примерах внутри серой коробки три части. В варианте A оранжевая часть — div. У него по умолчанию display: block: браузер ставит блок на отдельную строку, а его фон заполняет доступную ширину. div удобно объединяет несколько элементов, например заголовок и описание карточки.\n'
    'В варианте B голубая часть — span. У него display: inline: он занимает место среди соседних слов, а фон виден только под выделенным фрагментом. span удобно ставить внутри абзаца. div помещайте вокруг абзацев: браузер закроет p раньше, если встретит внутри него div. Цвет добавлен для демонстрации. Правила display ещё разберём в CSS.',
    'Nega div alohida qatorga o‘tadi, span esa qatorda qoladi\n'
    'Ikkala misolda ham kulrang quti ichida uchta qism bor. A variantidagi to‘q sariq qism — div. Uning odatiy ko‘rinishi display: block: brauzer uni alohida qatorga qo‘yadi, foni esa mavjud kenglikni to‘ldiradi. Masalan, kartochka sarlavhasi va tavsifini div ichida birlashtirish mumkin.\n'
    'B variantidagi havorang qism — span. U display: inline bilan qo‘shni so‘zlar orasida qoladi, foni faqat ajratilgan matn ostida ko‘rinadi. Spanni abzats ichida ishlatish qulay. Divni abzatslar atrofida ishlating: brauzer p ichida divni uchratsa, p ni oldin yopadi. Ranglar namoyish uchun qo‘shilgan. Display qoidalarini CSSda ko‘ramiz.',
    '<div class="frame">\n  Learn\n  <div class="piece">HTML</div>\n  today.\n</div>',
    '.frame { background: #edf1f5; padding: 12px; }\n.piece { background: #ffd4ab; }',
    other_html='<div class="frame">\n  Learn <span class="piece">HTML</span> today.\n</div>',
    other_css='.frame { background: #edf1f5; padding: 12px; }\n.piece { background: #b9e4ff; }',
    topics=('text-div', 'text-span'),
)

combined = lesson(
    2, 'html-text', 'Структура страницы, списки и ссылки', 'Sahifa tuzilishi, ro‘yxatlar va havolalar',
    'Соберём статью с оглавлением и увидим разницу между блочным и строчным элементом.',
    'Mundarijali maqola tuzamiz hamda blok va satr ichidagi elementlar farqini ko‘ramiz.',
    'Открыть index.html и добавить заголовок и абзац.', 'index.html ni ochish, sarlavha va abzats qo‘shish.',
    'Группировать текст, выбирать вид списка и проверять переходы по id.',
    'Matnni guruhlash, ro‘yxat turini tanlash va id orqali o‘tishlarni tekshirish.', [
        *screens(TEXT, 'article', 'paragraph', 'whitespace', 'void', 'div'),
        container_demo,
        *screens(TEXT, 'attributes'),
        *screens(LINKS, 'unordered', 'ordered', 'start', 'nested', 'link', 'anchor', 'contents', 'debug', 'number'),
        screen('summary', 'summary',
               'Страница с понятным маршрутом\nЗаголовки строят план. div объединяет блоки, span выделяет часть строки. ul подходит для набора пунктов, ol — для шагов. Ссылка с # ищет совпадающий id. Соберите оглавление и проверьте каждый переход. Далее свяжем разные файлы и добавим изображения.',
               'Yo‘nalishi tushunarli sahifa\nSarlavhalar reja tuzadi. div bloklarni birlashtiradi, span satr bo‘lagini ajratadi. ul bandlar to‘plamiga, ol qadamlarga mos. # bilan havola mos id ni izlaydi. Mundarija tuzib, har bir o‘tishni tekshiring. Keyin fayllarni bog‘lab, rasm qo‘shamiz.'),
    ],
)

paths = renumber(PATHS, 3)
tables = renumber(TABLES, 4)
basic_forms = lesson(
    5, 'html-forms', 'Формы I. Поля и подписи', 'Formalar I. Maydonlar va yozuvlar',
    'Соберём форму регистрации и проверим подписи, типы полей и простые ограничения.',
    'Ro‘yxatdan o‘tish formasini tuzib, yozuvlar, maydon turlari va oddiy cheklovlarni tekshiramiz.',
    'Знать атрибуты и уникальный id.', 'Atributlarni va yagona id ni bilish.',
    'Связать label с input, задать name, подобрать type и проверить required.',
    'labelni inputga bog‘lash, name berish, type tanlash va requiredni tekshirish.', [
        *screens(FORMS, 'journey'),
        screen('form', 'code',
               'Форма собирает поля вместе\nВнутри form находятся поля и кнопки. Нажмите Name: связанная подпись передаст фокус полю. Введите текст и нажмите Reset, чтобы вернуть начальное состояние. Отправку разберём на следующем уроке.',
               'Forma maydonlarni birlashtiradi\nform ichida maydonlar va tugmalar turadi. Name yozuvini bosing: bog‘langan yozuv fokusni maydonga o‘tkazadi. Matn kiritib, boshlang‘ich holatga qaytish uchun Resetni bosing. Yuborishni keyingi darsda ko‘ramiz.',
               '<form>\n  <label for="name">Name</label>\n  <input id="name" name="name" required>\n  <button type="submit">Join</button>\n  <button type="reset">Reset</button>\n</form>',
               topics=('form-container',)),
        *screens(FORMS, 'label', 'names', 'types'),
        # Owner 2026-11-20: list of input types as in his RU slides (text comes from html_explanations.txt).
        screen('input-types', 'explanation', 'Типы input', 'input turlari'),
        screen('input-types-more', 'explanation', 'Типы input', 'input turlari'),
        *screens(FORMS, 'validation', 'buttons'),
        screen('summary', 'summary',
               'Читаемые поля и проверка ввода\nlabel объясняет назначение поля. id связывает его с подписью, name даёт имя данным, value хранит значение. Тип поля и required помогают браузеру проверить ввод. Во второй части добавим группы выбора и разберём отправку.',
               'Tushunarli maydonlar va kiritishni tekshirish\nlabel maydon vazifasini tushuntiradi. id uni yozuvga bog‘laydi, name maʼlumotga nom beradi, value qiymatni saqlaydi. Maydon turi va required brauzerga kiritishni tekshirishda yordam beradi. Ikkinchi qismda tanlovlar va yuborishni ko‘ramiz.'),
    ],
)

form_choices = lesson(
    6, 'html-form-choices', 'Формы II. Выбор и отправка', 'Formalar II. Tanlash va yuborish',
    'Соберём заявку с выбором, комментарием и объясним, какие данные получит сервер.',
    'Tanlov va izohli ariza tuzib, server qanday maʼlumot olishini tushuntiramiz.',
    'Уметь создавать форму с label, input и кнопками.', 'label, input va tugmali forma tuza olish.',
    'Различать radio и checkbox, применять select и textarea, читать пары name=value и различать GET/POST.',
    'Radio va checkboxni ajratish, select va textareani qo‘llash, name=value juftlarini o‘qish va GET/POSTni farqlash.', [
        *screens(FORMS, 'choices', 'select', 'textarea'),
        *screens(FORMS, 'form', 'upload', 'workshop', 'summary'),
    ],
)

apply_additions(combined, paths, basic_forms)

PREVIOUS_HTML_LESSONS = {item['slug']: item for item in (HTML, TEXT, LINKS, PATHS, TABLES, FORMS)}
HTML_LESSONS = tuple(map(explain, (first, combined, paths, tables, basic_forms, form_choices)))
