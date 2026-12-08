"""Form tasks of HTML 05/06 rewritten in the login-form style (owner, 2026-11-20).

Every field sits in its own <p>, label is linked with for + id, one tag per line.
No hidden fields, no fieldset. Applied on top of html_practice / html_homework.
Keys: (collection slug, task number) -> fields to replace (html, and steps when they change).
"""


def field(id_, label, type_='text', name=None, attrs=''):
    """One labelled input: label above input inside a paragraph."""
    extra = f' {attrs}' if attrs else ''
    return (f'  <p>\n    <label for="{id_}">{label}</label>\n'
            f'    <input type="{type_}" id="{id_}" name="{name or id_}"{extra}>\n  </p>\n')


def choice(type_, id_, name, value, label, checked=False):
    """Checkbox or radio: input first, its label on the right."""
    mark = ' checked' if checked else ''
    return (f'    <input type="{type_}" id="{id_}" name="{name}" value="{value}"{mark}>\n'
            f'    <label for="{id_}">{label}</label>\n')


def select(id_, label, options, name=None, selected=None):
    rows = ''.join(f'      <option value="{v}"{" selected" if v == selected else ""}>{t}</option>\n' for v, t in options)
    return (f'  <p>\n    <label for="{id_}">{label}</label>\n    <select id="{id_}" name="{name or id_}">\n'
            f'{rows}    </select>\n  </p>\n')


def buttons(*items):
    return ''.join(f'  <button type="{t}">{text}</button>\n' for t, text in items)


def form(body, head='', attrs=''):
    extra = f' {attrs}' if attrs else ''
    return f'{head}<form{extra}>\n{body}</form>'


PRACTICE_FORMS = {
    ('html-task-form', 1): {'html': form(
        field('first', 'First name') + field('last', 'Last name') + buttons(('submit', 'Continue')),
        '<h1>Guest Pass</h1>\n<p>Enter your name to get a pass.</p>\n'),
        'step': 1,
        'ru': 'В форме добавьте два текстовых поля с подписями `First name` и `Last name`. Свяжите каждую подпись с полем через `for` и `id`, задайте разные `name`.',
        'uz': 'Formaga `First name` va `Last name` yozuvli ikkita matn maydonini qo‘shing. Har bir yozuvni maydonga `for` va `id` bilan bog‘lang, turli `name` bering.'},
    ('html-task-form', 2): {'html': form(
        field('name', 'Name') + field('email', 'Email', 'email', attrs='required') + buttons(('submit', 'Subscribe')),
        '<h1>Club News</h1>\n<p>Get a short note every Friday.</p>\n')},
    ('html-task-form', 3): {'html': form(
        field('adults', 'Adult tickets', 'number', attrs='min="1" max="5" value="1"')
        + field('kids', 'Kids tickets', 'number', attrs='min="0" max="4" value="0"')
        + buttons(('submit', 'Reserve'), ('reset', 'Reset')),
        '<h1>Show Tickets</h1>\n')},
    ('html-task-form', 4): {'html': form(
        field('email', 'Email', 'email', attrs='required') + field('password', 'Password', 'password', attrs='required')
        + buttons(('submit', 'Sign in')))},
    ('html-task-form', 5): {'html': form(
        field('name', 'Name', attrs='required') + field('email', 'Email', 'email', attrs='required')
        + field('age', 'Age', 'number', attrs='min="8" max="18"') + buttons(('submit', 'Join'), ('reset', 'Reset')))},
    ('html-task-form-choices', 3): {'html': form(
        select('workshop', 'Workshop', (('drawing', 'Drawing'), ('music', 'Music'), ('chess', 'Chess')), selected='music')
        + select('day', 'Day', (('mon', 'Monday'), ('fri', 'Friday'))) + buttons(('submit', 'Join')))},
    ('html-task-form-choices', 4): {'html': form(
        field('lesson', 'Lesson', attrs='value="HTML" readonly')
        + '  <p>\n    <label for="note">Your note</label><br>\n    <textarea id="note" name="note" rows="3"></textarea>\n  </p>\n'
        + buttons(('submit', 'Send')))},
    ('html-task-form-choices', 5): {'html': form(
        field('q', 'Search', 'search', attrs='required')
        + select('kind', 'Type', (('any', 'Any'), ('guide', 'Guide'))) + buttons(('submit', 'Search')),
        attrs='action="/search/" method="get"')},
}

HOMEWORK_FORMS = {
    ('html-homework-fields', 2): {
        'step': 1,
        'ru': 'В каждом поле — серая подсказка-пример (например, `Your name`). Внизу две кнопки: Send отправляет форму, Clear очищает поля.',
        'uz': 'Har maydonda kulrang namuna-maslahat bo‘lsin (masalan, `Your name`). Pastda ikkita tugma: Send formani yuboradi, Clear maydonlarni tozalaydi.',
    },
    ('html-homework-fields', 5): {
        'html': form(
            field('card', 'Card number', 'number') + field('name', 'Name') + field('email', 'Email', 'email')
            + field('city', 'City', attrs='value="Tashkent"') + buttons(('submit', 'Get card')),
            '<h1>Library Card</h1>\n'),
        'step': 1,
        'ru': 'У каждого поля своя подпись label, связанная через for и id. Поле города уже заполнено значением Tashkent. Внизу кнопка Get card.',
        'uz': 'Har bir maydonning for va id orqali bog‘langan o‘z label yozuvi bor. Shahar maydoni Tashkent qiymati bilan to‘ldirilgan. Pastda Get card tugmasi.',
        'tags': 'form label for id input name value button',
    },
    ('html-homework-choices', 1): {'html': form(
        '  <p>\n' + choice('radio', 'economy', 'class', 'economy', 'Economy', True)
        + choice('radio', 'comfort', 'class', 'comfort', 'Comfort') + choice('radio', 'business', 'class', 'business', 'Business')
        + '  </p>\n  <p>\n' + choice('checkbox', 'child_seat', 'child_seat', 'yes', 'Child seat') + '  </p>\n'
        + buttons(('submit', 'Call a taxi')),
        '<h1>Taxi</h1>\n', 'method="post"')},
    ('html-homework-choices', 2): {'html': form(
        select('shift', 'Shift', (('june', 'June'), ('july', 'July'), ('august', 'August')))
        + '  <p>\n' + choice('checkbox', 'sport', 'sport', 'yes', 'Sport') + choice('checkbox', 'music', 'music', 'yes', 'Music')
        + choice('checkbox', 'art', 'art', 'yes', 'Art') + '  </p>\n'
        + '  <p>\n    <label for="about">About you</label><br>\n    <textarea id="about" name="about" rows="4"></textarea>\n  </p>\n'
        + buttons(('submit', 'Send')),
        '<h1>Summer Camp</h1>\n')},
    ('html-homework-choices', 4): {
        'html': form(
            select('lesson', 'Lesson', (('1', 'Lesson 1'), ('2', 'Lesson 2'))) + field('file', 'File', 'file')
            + buttons(('submit', 'Upload')),
            '<h1>Send Homework</h1>\n', 'method="post" enctype="multipart/form-data"'),
        'step': 1,
        'ru': 'Форма отправляет файл, поэтому нужны `method="post"` и `enctype="multipart/form-data"`.',
        'uz': 'Forma fayl yuboradi, shuning uchun `method="post"` va `enctype="multipart/form-data"` kerak.',
        'tags': 'form method enctype select option input file button',
    },
    ('html-homework-choices', 5): {'html': form(
        select('from', 'From', (('tashkent', 'Tashkent'), ('samarkand', 'Samarkand')))
        + select('to', 'To', (('istanbul', 'Istanbul'), ('dubai', 'Dubai')))
        + field('passengers', 'Passengers', 'number', attrs='min="1" max="9" value="1"')
        + '  <p>\n' + choice('radio', 'one', 'trip', 'one', 'One way', True) + choice('radio', 'round', 'trip', 'round', 'Round trip')
        + '  </p>\n' + buttons(('submit', 'Search')),
        '<h1>Find Flights</h1>\n', 'action="/search" method="get"')},
}


def apply(collections, overrides):
    """Return collections with the overridden tasks replaced (other tasks untouched)."""
    result = []
    for slug, tasks in collections:
        tasks = list(tasks)
        for (target, number), change in overrides.items():
            if target != slug:
                continue
            data = dict(tasks[number - 1])
            if 'html' in change:
                data['html'] = change['html']
            if 'step' in change:
                for lang in ('ru', 'uz'):
                    steps = list(data[f'{lang}_steps'])
                    steps[change['step']] = change[lang]
                    data[f'{lang}_steps'] = tuple(steps)
            if 'tags' in change:
                data['tags'] = change['tags']
            tasks[number - 1] = data
        result.append((slug, tuple(tasks)))
    return tuple(result)
