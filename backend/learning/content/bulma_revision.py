"""Bulma 01–02 rewritten 2026-11-14 in the owner's style (approved plan in CLAUDE.md).

Format as in HTML/CSS: presentation/notes + «Теория / Практика» tabs.
01: link, section/container, title/subtitle, button, box, columns + sizes, mobile,
    spacing (mt-4, p-4), has-text-centered.
02: navbar (+ is-active), card, form (field/control/label/help), notification,
    final screen: the owner's logoipsum landing built with Bulma (compare CSS 10).
PRACTICE: 3 in-class tasks per lesson (student writes HTML with classes).
HOMEWORK: new Evol-style statements for the six existing bulma-task-* tasks
(their private teacher solutions stay). REFERENCE: 21 entries «класс (простыми словами)».
"""
from .web.common import lab as web_lab, lesson, screen, check


def lab(*args, topics=(), **kwargs):
    result = web_lab(*args, **kwargs)
    if topics:
        result['config']['topics'] = list(topics)
    return result

CDN = "https://cdn.jsdelivr.net/npm/bulma@1.0.4/css/bulma.min.css"


def bulma_lesson(*args):
    return {**lesson(*args), "subject": "bulma"}


# ---------- Lesson 01 code ----------
INTRO = '''<section class="section">
  <div class="container">
    <h1 class="title">Code Lab</h1>
    <p class="subtitle">Courses for beginners.</p>
    <a class="button is-primary" href="#">Sign up</a>
  </div>
</section>'''
INSTALL = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Code Lab</title>
  <link rel="stylesheet" href="{CDN}">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <h1 class="title">Code Lab</h1>
  <a class="button is-primary" href="#">Sign up</a>
</body>
</html>'''
CONTAINER = '''<section class="section">
  <div class="container">
    <h1 class="title">Code Lab</h1>
    <p>Courses for beginners.</p>
  </div>
</section>'''
TITLES = '''<h1 class="title">Code Lab</h1>
<p class="subtitle">Learn to build websites.</p>
<h2 class="title is-4">Courses</h2>
<p class="subtitle is-6">Start in May</p>'''
BUTTONS = '''<div class="buttons">
  <a class="button" href="#">Default</a>
  <a class="button is-primary" href="#">Primary</a>
  <a class="button is-link" href="#">Link</a>
  <a class="button is-danger is-outlined" href="#">Outlined</a>
  <button class="button is-warning is-large" type="button">Large</button>
</div>'''
BOX = '''<div class="box">
  <h2 class="title is-5">HTML</h2>
  <p>Tags, links and forms.</p>
</div>'''
COLUMNS = '''<div class="columns">
  <div class="column">
    <div class="box">HTML</div>
  </div>
  <div class="column">
    <div class="box">CSS</div>
  </div>
  <div class="column">
    <div class="box">Python</div>
  </div>
</div>'''
SIZES = '''<div class="columns">
  <div class="column is-two-thirds">
    <div class="box">Article</div>
  </div>
  <div class="column is-one-third">
    <div class="box">Sidebar</div>
  </div>
</div>
<div class="columns">
  <div class="column is-half">
    <div class="box">Half</div>
  </div>
  <div class="column">
    <div class="box">Rest</div>
  </div>
</div>'''
MOBILE = '''<div class="columns is-mobile">
  <div class="column">
    <div class="box">Mon</div>
  </div>
  <div class="column">
    <div class="box">Tue</div>
  </div>
</div>'''
SPACING = '''<div class="box p-6">
  <h2 class="title is-5 mb-2">Python</h2>
  <p>Starts in May.</p>
</div>
<div class="box mt-6">
  <p>Big margin on top.</p>
</div>'''
HELPERS = '''<div class="box has-text-centered">
  <h2 class="title is-4">Free lesson</h2>
  <p class="has-text-grey">Every Saturday at 10:00</p>
  <p class="has-text-danger has-text-weight-bold">Only 5 places left</p>
  <a class="button is-link mt-4" href="#">Join</a>
</div>'''
PAGE1 = '''<section class="section">
  <div class="container">
    <h1 class="title">Code Lab</h1>
    <p class="subtitle">Courses for beginners.</p>
    <div class="columns">
      <div class="column">
        <div class="box">
          <h2 class="title is-5">HTML and CSS</h2>
          <p>Build your first website.</p>
        </div>
      </div>
      <div class="column">
        <div class="box">
          <h2 class="title is-5">Python</h2>
          <p>Write your first program.</p>
        </div>
      </div>
    </div>
    <div class="has-text-centered mt-4">
      <a class="button is-primary is-large" href="#">Sign up</a>
    </div>
  </div>
</section>'''

# ---------- Lesson 02 code ----------
NAVBAR = '''<header class="navbar">
  <div class="navbar-brand">
    <a class="navbar-item" href="#"><strong>Code Lab</strong></a>
  </div>
  <div class="navbar-menu is-active">
    <nav class="navbar-start">
      <a class="navbar-item" href="#">Courses</a>
      <a class="navbar-item" href="#">Teachers</a>
    </nav>
    <div class="navbar-end">
      <div class="navbar-item">
        <a class="button is-primary" href="#">Sign up</a>
      </div>
    </div>
  </div>
</header>'''
NAVBAR_HIDDEN = NAVBAR.replace('navbar-menu is-active', 'navbar-menu')
CARD = '''<div class="columns">
  <div class="column is-half">
    <div class="card">
      <div class="card-image">
        <figure class="image">
          <img src="images/course.svg" alt="Planet">
        </figure>
      </div>
      <div class="card-content">
        <h3 class="title is-5">Space course</h3>
        <p>8 lessons about planets.</p>
      </div>
      <footer class="card-footer">
        <a class="card-footer-item" href="#">Buy</a>
        <a class="card-footer-item" href="#">Details</a>
      </footer>
    </div>
  </div>
</div>'''


def course_card(title, text):
    return f'''  <div class="column">
    <div class="card">
      <div class="card-image">
        <figure class="image">
          <img src="images/course.svg" alt="Course">
        </figure>
      </div>
      <div class="card-content">
        <h3 class="title is-5">{title}</h3>
        <p>{text}</p>
      </div>
    </div>
  </div>'''


CATALOG = ('<div class="columns">\n' + course_card('HTML', '6 lessons') + '\n' + course_card('CSS', '10 lessons')
           + '\n' + course_card('Python', '23 lessons') + '\n</div>')
FORM = '''<form>
  <div class="field">
    <label class="label" for="name">Name</label>
    <div class="control">
      <input class="input" id="name" type="text" placeholder="Your name">
    </div>
  </div>
  <div class="field">
    <label class="label" for="email">Email</label>
    <div class="control">
      <input class="input" id="email" type="email" placeholder="you@mail.com">
    </div>
    <p class="help">We never share your email.</p>
  </div>
  <button class="button is-link" type="submit">Send</button>
</form>'''
FIELDS = '''<div class="field">
  <label class="label" for="course">Course</label>
  <div class="control">
    <div class="select">
      <select id="course">
        <option>HTML</option>
        <option>Python</option>
      </select>
    </div>
  </div>
</div>
<div class="field">
  <label class="label" for="message">Message</label>
  <div class="control">
    <textarea class="textarea" id="message" placeholder="Your question"></textarea>
  </div>
</div>
<div class="field">
  <label class="checkbox">
    <input type="checkbox"> I agree
  </label>
</div>'''
STATES = '''<div class="field">
  <label class="label" for="mail">Email</label>
  <div class="control">
    <input class="input is-danger" id="mail" type="email" value="hello">
  </div>
  <p class="help is-danger">This email is not valid.</p>
</div>
<div class="field">
  <label class="label" for="user">Username</label>
  <div class="control">
    <input class="input is-success" id="user" type="text" value="alex">
  </div>
  <p class="help is-success">This username is free.</p>
</div>'''
NOTIFICATION = '''<div class="notification is-success">Thank you! Your message was sent.</div>
<div class="notification is-warning is-light">The course starts on Monday.</div>
<div class="notification is-danger is-light">Payment failed. Try again.</div>'''

# The owner's logoipsum landing (HTML 03 → CSS 10) built with Bulma.
L_HEADER = '''<header class="navbar">
  <div class="navbar-brand">
    <a class="navbar-item" href="#"><strong>logoipsum</strong></a>
  </div>
  <div class="navbar-menu is-active">
    <nav class="navbar-start">
      <a class="navbar-item" href="#">Home</a>
      <a class="navbar-item" href="#">Features</a>
      <a class="navbar-item" href="#">Pricing</a>
      <a class="navbar-item" href="#">Blog</a>
    </nav>
    <div class="navbar-end">
      <div class="navbar-item">
        <a class="button orange" href="#">Get Started</a>
      </div>
    </div>
  </div>
</header>'''
L_HERO = '''<section class="section">
  <div class="container">
    <div class="columns is-vcentered">
      <div class="column">
        <h1 class="title is-1">Grow your subscription business</h1>
        <p class="subtitle">Outcome-centered products that reduce churn, optimize pricing, and grow your subscription business end-to-end.</p>
        <div class="buttons">
          <a class="button is-link is-medium" href="#">Get Started</a>
          <a class="button is-link is-outlined is-medium" href="#">Try</a>
        </div>
      </div>
      <div class="column">
        <figure class="image">
          <img src="images/course.svg" alt="Boy on a skateboard">
        </figure>
      </div>
    </div>
  </div>
</section>'''
L_SUBSCRIBE = '''<section class="section">
  <div class="container">
    <h2 class="title is-2">Subscription index</h2>
    <form class="field has-addons">
      <div class="control is-expanded">
        <input class="input is-medium" type="email" placeholder="Email">
      </div>
      <div class="control">
        <button class="button is-link is-medium" type="submit">Try</button>
      </div>
    </form>
  </div>
</section>'''
L_FOOTER = '''<footer class="footer">
  <div class="level">
    <div class="level-left">
      <strong class="level-item">logoipsum</strong>
    </div>
    <nav class="level-right">
      <a class="level-item" href="#">Support</a>
      <a class="level-item" href="#">Premium</a>
      <a class="level-item" href="#">Pricing</a>
      <a class="level-item" href="#">Blog</a>
    </nav>
  </div>
</footer>'''
L_CSS = ('.navbar, .navbar-menu, .footer {\n  background-color: #f8d9cf;\n}\n'
         '.orange {\n  background-color: #ef7b52;\n  border-color: #ef7b52;\n  color: white;\n}')
LANDING = L_HEADER + '\n<main>\n' + L_HERO + '\n' + L_SUBSCRIBE + '\n</main>\n' + L_FOOTER


LESSONS = [
 bulma_lesson(17, 'bulma-layout', 'Bulma: подключение и сетка', 'Bulma: ulash va setka',
  'Подключаем Bulma и собираем страницу из готовых классов: контейнер, заголовки, кнопки, box, колонки и отступы.',
  'Bulmani ulaymiz va sahifani tayyor klasslardan yig‘amiz: konteyner, sarlavhalar, tugmalar, box, ustunlar va oraliqlar.',
  'HTML 01–06 и CSS 01–10: классы, Flexbox, адаптивность.', 'HTML 01–06 va CSS 01–10: klasslar, Flexbox, moslashuvchanlik.',
  'Подключать Bulma, использовать section, container, title, button, box, columns и column с размерами, классы отступов и has-text-centered.',
  'Bulmani ulash, section, container, title, button, box, o‘lchamli columns va column, oraliq klasslari va has-text-centered dan foydalanish.', [
  screen('intro', 'concept',
   'Что такое Bulma\n'
   '**Bulma** (готовый CSS-файл с классами) — это CSS, который уже написали за нас. Мы не пишем правила, а добавляем в HTML готовые классы: `class="button"` — и ссылка стала кнопкой.\n'
   'В CSS 10 одна кнопка заняла 8 строк CSS. В Bulma — один класс. Запомните: Bulma — это только CSS, без JavaScript. Всё, что мы знаем про HTML и CSS, работает и здесь.',
   'Bulma nima\n'
   '**Bulma** (klasslari tayyor CSS fayl) — biz uchun oldindan yozib qo‘yilgan CSS. Biz qoida yozmaymiz, HTML ga tayyor klasslarni qo‘shamiz: `class="button"` — va havola tugmaga aylandi.\n'
   'CSS 10-darsda bitta tugma 8 qator CSS oldi. Bulmada — bitta klass. Eslab qoling: Bulma — faqat CSS, JavaScript siz. HTML va CSS haqida bilganlarimizning hammasi bu yerda ham ishlaydi.',
   INTRO),
  screen('connect', 'code',
   'Подключаем Bulma\n'
   'В `head` добавляем одну строку `link` с адресом **CDN** (сайт, который хранит файл для всех):\n'
   f'`<link rel="stylesheet" href="{CDN}">`\n'
   'Свой `style.css` подключайте **после** Bulma — тогда ваши правила будут главнее. Запомните: без интернета файл с CDN не загрузится, и классы не сработают.',
   'Bulmani ulaymiz\n'
   '`head` ga **CDN** (faylni hamma uchun saqlaydigan sayt) manzili bilan bitta `link` qatorini qo‘shamiz:\n'
   f'`<link rel="stylesheet" href="{CDN}">`\n'
   'O‘z `style.css` faylingizni Bulmadan **keyin** ulang — shunda sizning qoidalaringiz ustun bo‘ladi. Eslab qoling: internet bo‘lmasa, CDN dagi fayl yuklanmaydi va klasslar ishlamaydi.',
   INSTALL, topics=('layout-install',)),
  screen('container', 'code',
   'section и container\n'
   '**section** (блок с отступами сверху и снизу) отделяет одну часть страницы от другой. **container** (содержимое по центру) не даёт тексту растянуться на весь широкий экран — как `max-width` и `margin: 0 auto` из CSS 09.\n'
   'Запомните порядок: `section` → `container` → содержимое.',
   'section va container\n'
   '**section** (yuqori va pastdan oraliqli blok) sahifaning bir qismini boshqasidan ajratadi. **container** (mazmun markazda) matnni keng ekran bo‘ylab cho‘zilib ketishiga yo‘l qo‘ymaydi — CSS 09 dagi `max-width` va `margin: 0 auto` kabi.\n'
   'Tartibni eslab qoling: `section` → `container` → mazmun.',
   CONTAINER, topics=('layout-container',)),
  screen('titles', 'code',
   'Заголовки: title и subtitle\n'
   '**title** (крупный жирный заголовок) и **subtitle** (подзаголовок, светлее и тоньше). Размер меняют классы от `is-1` (самый большой) до `is-6` (самый маленький).\n'
   'Запомните: тег отвечает за **смысл** (`h1`, `h2`), класс — за **размер**. `<h2 class="title is-4">` — это по-прежнему h2, просто поменьше.',
   'Sarlavhalar: title va subtitle\n'
   '**title** (katta qalin sarlavha) va **subtitle** (kichik sarlavha, ochroq va ingichkaroq). O‘lchamni `is-1` (eng katta) dan `is-6` (eng kichik) gacha klasslar o‘zgartiradi.\n'
   'Eslab qoling: teg **maʼno** uchun (`h1`, `h2`), klass — **o‘lcham** uchun. `<h2 class="title is-4">` — baribir h2, faqat kichikroq.',
   TITLES, topics=('elements-title',)),
  screen('buttons', 'code',
   'Кнопки: button\n'
   'Класс **button** работает и на `button`, и на ссылке `a`. Цвет задают модификаторы: `is-primary` (бирюзовый), `is-link` (синий), `is-warning` (жёлтый), `is-danger` (красный). `is-outlined` — только рамка, `is-small` / `is-large` — размер.\n'
   'Несколько кнопок кладём в обёртку **buttons** (ряд кнопок с отступами). Запомните: модификаторы Bulma начинаются с `is-`.',
   'Tugmalar: button\n'
   '**button** klassi `button` da ham, `a` havolada ham ishlaydi. Rangni modifikatorlar beradi: `is-primary` (feruza), `is-link` (ko‘k), `is-warning` (sariq), `is-danger` (qizil). `is-outlined` — faqat chegara, `is-small` / `is-large` — o‘lcham.\n'
   'Bir nechta tugmani **buttons** (oraliqli tugmalar qatori) o‘ramiga solamiz. Eslab qoling: Bulma modifikatorlari `is-` bilan boshlanadi.',
   BUTTONS, topics=('elements-button',)),
  screen('box', 'code',
   'Коробка: box\n'
   '**box** (белый блок с тенью и внутренним отступом) — самая простая карточка. Внутрь кладём заголовки, абзацы, кнопки.\n'
   'В CSS мы писали для этого `padding`, `border-radius` и `box-shadow`. Здесь — один класс.',
   'Quti: box\n'
   '**box** (soyali va ichki oraliqli oq blok) — eng oddiy karta. Ichiga sarlavha, abzats, tugmalarni solamiz.\n'
   'CSS da buning uchun `padding`, `border-radius` va `box-shadow` yozgan edik. Bu yerda — bitta klass.',
   BOX, topics=('elements-box',)),
  screen('columns', 'code',
   'Колонки: columns и column\n'
   '**columns** (ряд) — родитель, **column** (колонка) — каждый блок внутри. Колонки сами делят ширину поровну: две — по половине, три — по трети.\n'
   'Это тот же `display: flex` из CSS 07, только уже написанный. Запомните: `column` всегда лежит прямо внутри `columns`.',
   'Ustunlar: columns va column\n'
   '**columns** (qator) — ota element, **column** (ustun) — ichidagi har bir blok. Ustunlar kenglikni o‘zlari teng bo‘ladi: ikkitasi — yarmidan, uchtasi — uchdan biridan.\n'
   'Bu CSS 07 dagi o‘sha `display: flex`, faqat tayyor yozilgan. Eslab qoling: `column` doim to‘g‘ridan-to‘g‘ri `columns` ichida turadi.',
   COLUMNS, topics=('layout-columns',)),
  screen('sizes', 'code',
   'Ширина колонки\n'
   'Чтобы колонки были разной ширины, добавьте размер: `is-half` (половина), `is-one-third` (треть), `is-two-thirds` (две трети), `is-one-quarter` (четверть).\n'
   'Колонка **без размера** забирает остаток места. Во втором ряду `is-half` + обычная колонка = половина и половина.',
   'Ustun kengligi\n'
   'Ustunlar har xil kenglikda bo‘lishi uchun o‘lcham qo‘shing: `is-half` (yarmi), `is-one-third` (uchdan biri), `is-two-thirds` (uchdan ikkisi), `is-one-quarter` (to‘rtdan biri).\n'
   '**O‘lchamsiz** ustun qolgan joyni oladi. Ikkinchi qatorda `is-half` + oddiy ustun = yarim va yarim.',
   SIZES, topics=('layout-sizes',)),
  lab('phone',
   'Колонки на телефоне\n'
   'Выберите ширину 320 или 768 — колонки встанут друг под другом. С 769px они снова в ряд. Bulma делает это сама, `@media` писать не нужно.\n'
   'Запомните: на телефоне (уже 769px) каждая `column` — на всю ширину.',
   'Telefonda ustunlar\n'
   '320 yoki 768 kenglikni tanlang — ustunlar bir-birining ostiga tushadi. 769px dan boshlab yana qatorda. Bulma buni o‘zi qiladi, `@media` yozish shart emas.\n'
   'Eslab qoling: telefonda (769px dan tor) har bir `column` — butun kenglikda.',
   COLUMNS, kind='viewport'),
  screen('mobile', 'code',
   'is-mobile — ряд и на телефоне\n'
   'Короткие блоки (дни недели, цифры) на телефоне лучше оставить в ряд. Для этого добавьте **is-mobile** (ряд и на телефоне) к `columns`: `<div class="columns is-mobile">`.\n'
   'Длинный текст так не делайте — в узкой колонке его неудобно читать.',
   'is-mobile — telefonda ham qator\n'
   'Qisqa bloklarni (hafta kunlari, raqamlar) telefonda qatorda qoldirgan maʼqul. Buning uchun `columns` ga **is-mobile** (telefonda ham qator) qo‘shing: `<div class="columns is-mobile">`.\n'
   'Uzun matn bilan bunday qilmang — tor ustunda uni o‘qish noqulay.',
   MOBILE, topics=('layout-mobile',)),
  screen('spacing', 'code',
   'Отступы: mt-4, p-4\n'
   'Отступы задают короткие классы. Первая буква — **m** (margin, снаружи) или **p** (padding, внутри). Вторая — сторона: `t` сверху, `b` снизу, `l` слева, `r` справа, `x` слева и справа, `y` сверху и снизу. Число — размер от `0` до `6`.\n'
   '`mt-6` — большой отступ сверху, `p-6` — внутренний со всех сторон, `mb-2` — маленький снизу. Запомните: m — снаружи, p — внутри, как в CSS 05.',
   'Oraliqlar: mt-4, p-4\n'
   'Oraliqlarni qisqa klasslar beradi. Birinchi harf — **m** (margin, tashqi) yoki **p** (padding, ichki). Ikkinchisi — tomon: `t` yuqori, `b` past, `l` chap, `r` o‘ng, `x` chap va o‘ng, `y` yuqori va past. Son — `0` dan `6` gacha o‘lcham.\n'
   '`mt-6` — yuqoridan katta oraliq, `p-6` — har tomondan ichki, `mb-2` — pastdan kichik. Eslab qoling: m — tashqi, p — ichki, CSS 05 dagidek.',
   SPACING, topics=('elements-spacing',)),
  screen('helpers', 'code',
   'Текст по центру и цвет текста\n'
   '**has-text-centered** (текст по центру) — как `text-align: center`. Цвет текста: `has-text-grey`, `has-text-primary`, `has-text-danger`. Жирный — `has-text-weight-bold`.\n'
   'Запомните: классы-помощники начинаются с `has-` — «у элемента есть…».',
   'Markazdagi matn va matn rangi\n'
   '**has-text-centered** (matn markazda) — `text-align: center` kabi. Matn rangi: `has-text-grey`, `has-text-primary`, `has-text-danger`. Qalin — `has-text-weight-bold`.\n'
   'Eslab qoling: yordamchi klasslar `has-` bilan boshlanadi — «elementda … bor».',
   HELPERS, topics=('elements-centered',)),
  check('columns-check',
   'Сколько колонок в одном ряду?\nВ `columns` (без `is-mobile`) лежат три `column`. Экран телефона — 390px. Сколько колонок будет стоять в одном ряду? Введите число.',
   'Bitta qatorda nechta ustun?\n`columns` ichida (`is-mobile` siz) uchta `column` bor. Telefon ekrani — 390px. Bitta qatorda nechta ustun turadi? Sonni kiriting.',
   1, 'Уже 769px колонки встают друг под другом — в каждом ряду по одной.',
   '769px dan tor ekranda ustunlar ustma-ust turadi — har qatorda bittadan.'),
  screen('page', 'code',
   'Собираем страницу\n'
   'Всё вместе: `section` → `container` → `title` и `subtitle` → `columns` с двумя `box` → кнопка по центру с отступом `mt-4`.\n'
   'Ни одной строки своего CSS. Уменьшите окно — на телефоне карточки встанут друг под другом.',
   'Sahifani yig‘amiz\n'
   'Hammasi birga: `section` → `container` → `title` va `subtitle` → ikkita `box` li `columns` → markazda `mt-4` oraliqli tugma.\n'
   'O‘zimizning bitta qator CSS ham yo‘q. Oynani kichraytiring — telefonda kartalar bir-birining ostiga tushadi.',
   PAGE1),
  screen('summary', 'summary',
   'Итог урока\n'
   '`link` на Bulma в head → `section` и `container` → `title` / `subtitle` с `is-1`…`is-6` → `button` и `is-primary`, `is-link`, `is-outlined` → `box` → `columns` / `column` и размеры `is-half`, `is-one-third`, `is-two-thirds` → `is-mobile` → отступы `mt-4`, `p-4` → `has-text-centered`.\n'
   'Следующий урок — готовые компоненты: меню, карточка, форма, сообщение и лендинг logoipsum на Bulma.',
   'Dars yakuni\n'
   'head da Bulma ga `link` → `section` va `container` → `is-1`…`is-6` bilan `title` / `subtitle` → `button` va `is-primary`, `is-link`, `is-outlined` → `box` → `columns` / `column` va `is-half`, `is-one-third`, `is-two-thirds` o‘lchamlari → `is-mobile` → `mt-4`, `p-4` oraliqlari → `has-text-centered`.\n'
   'Keyingi dars — tayyor komponentlar: menyu, karta, forma, xabar va Bulmadagi logoipsum landingi.'),
 ]),
 bulma_lesson(18, 'bulma-components', 'Bulma: компоненты и лендинг', 'Bulma: komponentlar va landing',
  'Меню navbar, карточки card, формы, сообщения notification и итог — лендинг logoipsum на Bulma.',
  'navbar menyusi, card kartalari, formalar, notification xabarlari va yakun — Bulmadagi logoipsum landingi.',
  'Bulma 01: подключение, columns, button, box, отступы.', 'Bulma 01: ulash, columns, button, box, oraliqlar.',
  'Собирать navbar, card, форму из field/label/control/input, показывать ошибки и сообщения, сверстать лендинг logoipsum классами Bulma.',
  'navbar, card, field/label/control/input dan forma yig‘ish, xato va xabarlarni ko‘rsatish, logoipsum landingini Bulma klasslari bilan yasash.', [
  screen('intro', 'concept',
   'Компоненты Bulma\n'
   '**Компонент** (готовый блок из нескольких классов) — меню, карточка, форма, сообщение. У каждого есть главный класс и классы для частей: `card` → `card-content`, `card-footer`.\n'
   'В конце урока соберём этот лендинг logoipsum — тот же макет, что в CSS 10, но почти без своего CSS.',
   'Bulma komponentlari\n'
   '**Komponent** (bir nechta klassdan iborat tayyor blok) — menyu, karta, forma, xabar. Har birida asosiy klass va qismlar uchun klasslar bor: `card` → `card-content`, `card-footer`.\n'
   'Dars oxirida shu logoipsum landingini yig‘amiz — CSS 10 dagi o‘sha maket, lekin deyarli o‘z CSS imizsiz.',
   LANDING, L_CSS),
  screen('navbar', 'code',
   'Меню: navbar\n'
   '**navbar** (полоса меню) состоит из частей: `navbar-brand` (логотип слева), `navbar-menu` (остальное меню), в нём `navbar-start` (ссылки слева) и `navbar-end` (справа). Каждая ссылка — `navbar-item`.\n'
   'Классы Bulma работают на любом теге, поэтому семантику из HTML 03 сохраняем: `header` — вся шапка, `nav` — только ссылки меню. Кнопку кладём в `div class="navbar-item"`.',
   'Menyu: navbar\n'
   '**navbar** (menyu chizig‘i) qismlardan iborat: `navbar-brand` (chapdagi logotip), `navbar-menu` (qolgan menyu), uning ichida `navbar-start` (chapdagi havolalar) va `navbar-end` (o‘ngdagi). Har bir havola — `navbar-item`.\n'
   'Bulma klasslari har qanday tegda ishlaydi, shuning uchun HTML 03 dagi semantikani saqlaymiz: `header` — butun yuqori qism, `nav` — faqat menyu havolalari. Tugmani `div class="navbar-item"` ichiga qo‘yamiz.',
   NAVBAR, topics=('navigation-navbar',)),
  lab('navbar-phone',
   'Меню на телефоне: is-active\n'
   'Здесь у `navbar-menu` нет `is-active`. Выберите 320 или 768 — останется только логотип: на экране **уже 1024px** Bulma прячет меню и ждёт кнопку-«бургер», которая работает на JavaScript.\n'
   'JavaScript мы ещё не учили, поэтому пишем `navbar-menu is-active` — меню видно всегда. Запомните: нет `is-active` — нет меню на телефоне.',
   'Telefonda menyu: is-active\n'
   'Bu yerda `navbar-menu` da `is-active` yo‘q. 320 yoki 768 ni tanlang — faqat logotip qoladi: **1024px dan tor** ekranda Bulma menyuni yashiradi va JavaScript da ishlaydigan «burger» tugmasini kutadi.\n'
   'JavaScript ni hali o‘rganmadik, shuning uchun `navbar-menu is-active` yozamiz — menyu doim ko‘rinadi. Eslab qoling: `is-active` yo‘q — telefonda menyu yo‘q.',
   NAVBAR_HIDDEN, kind='viewport', topics=('navigation-active',)),
  screen('card', 'code',
   'Карточка: card\n'
   '**card** (карточка товара или курса) делится на части: `card-image` (картинка сверху), `card-content` (текст), `card-footer` (ссылки внизу, каждая — `card-footer-item`).\n'
   'Картинку кладём в `figure class="image"` (обёртка для картинки) — она растягивается на ширину карточки. Карточку поставили в колонку `is-half`, чтобы она не была на весь экран.',
   'Karta: card\n'
   '**card** (mahsulot yoki kurs kartasi) qismlarga bo‘linadi: `card-image` (yuqoridagi rasm), `card-content` (matn), `card-footer` (pastdagi havolalar, har biri — `card-footer-item`).\n'
   'Rasmni `figure class="image"` (rasm o‘rami) ichiga qo‘yamiz — u karta kengligiga yoyiladi. Karta butun ekranni egallamasligi uchun uni `is-half` ustuniga qo‘ydik.',
   CARD, topics=('navigation-card', 'elements-image')),
  screen('catalog', 'code',
   'Каталог: карточки в колонках\n'
   'Карточки ставим в `columns` — по одной в каждую `column`. На компьютере три в ряд, на телефоне — друг под другом.\n'
   'Это самый частый блок на сайтах: товары, курсы, новости.',
   'Katalog: ustunlardagi kartalar\n'
   'Kartalarni `columns` ga qo‘yamiz — har bir `column` ga bittadan. Kompyuterda uchtasi qatorda, telefonda — bir-birining ostida.\n'
   'Bu saytlardagi eng ko‘p uchraydigan blok: mahsulotlar, kurslar, yangiliklar.',
   CATALOG),
  screen('form', 'code',
   'Форма: field, label, control\n'
   'Каждое поле — в своём **field** (одно поле с подписью). Внутри: `label` с классом `label` (подпись), **control** (обёртка поля) и сам `input` с классом `input`. Подсказка под полем — `p class="help"`.\n'
   'Запомните схему: `field` → `label` + `control` → `input`. `for` и `id` связываем, как в HTML 05.',
   'Forma: field, label, control\n'
   'Har bir maydon — o‘z **field** ida (yozuvli bitta maydon). Ichida: `label` klassli `label` (yozuv), **control** (maydon o‘rami) va `input` klassli `input` ning o‘zi. Maydon ostidagi maslahat — `p class="help"`.\n'
   'Sxemani eslab qoling: `field` → `label` + `control` → `input`. `for` va `id` ni HTML 05 dagidek bog‘laymiz.',
   FORM, topics=('forms-field', 'forms-input')),
  screen('fields', 'code',
   'textarea, select, checkbox\n'
   'Для большого текста — `textarea class="textarea"`. Для списка класс **select** ставят не на сам `select`, а на `div` вокруг него. Галочка — `label class="checkbox"`, `input` внутри.\n'
   'Запомните: `select` — единственное поле, у которого класс на обёртке.',
   'textarea, select, checkbox\n'
   'Katta matn uchun — `textarea class="textarea"`. Ro‘yxat uchun **select** klassi `select` ning o‘ziga emas, uning atrofidagi `div` ga qo‘yiladi. Belgi katakchasi — `label class="checkbox"`, ichida `input`.\n'
   'Eslab qoling: `select` — klassi o‘ramda turadigan yagona maydon.',
   FIELDS, topics=('forms-select',)),
  screen('states', 'code',
   'Ошибка и успех в форме\n'
   'Цвета работают и в формах: `input is-danger` — красная рамка, `help is-danger` — красный текст ошибки. `is-success` — зелёный, «всё верно».\n'
   'Пока мы пишем эти классы вручную. Позже Django будет сам показывать ошибки в этих местах.',
   'Formadagi xato va muvaffaqiyat\n'
   'Ranglar formalarda ham ishlaydi: `input is-danger` — qizil chegara, `help is-danger` — qizil xato matni. `is-success` — yashil, «hammasi to‘g‘ri».\n'
   'Hozircha bu klasslarni qo‘lda yozamiz. Keyinchalik Django xatolarni shu joylarda o‘zi ko‘rsatadi.',
   STATES, topics=('forms-errors',)),
  screen('notification', 'code',
   'Сообщение: notification\n'
   '**notification** (цветная плашка с сообщением) — для «Спасибо, отправлено», «Курс начнётся в понедельник», «Ошибка оплаты». Цвет — `is-success`, `is-warning`, `is-danger`, `is-info`. `is-light` делает фон светлым.\n'
   'В Django такими плашками показывают сообщения после отправки формы.',
   'Xabar: notification\n'
   '**notification** (xabarli rangli plashka) — «Rahmat, yuborildi», «Kurs dushanba kuni boshlanadi», «To‘lov xatosi» uchun. Rang — `is-success`, `is-warning`, `is-danger`, `is-info`. `is-light` fonni ochroq qiladi.\n'
   'Django da forma yuborilgandan keyingi xabarlar shunday plashkalarda ko‘rsatiladi.',
   NOTIFICATION, topics=('elements-notification',)),
  check('navbar-check',
   'Что видно на телефоне?\nВ `navbar` есть логотип в `navbar-brand` и 3 ссылки в `navbar-menu` **без** `is-active`. Сколько ссылок (вместе с логотипом) видно на телефоне 390px? Введите число.',
   'Telefonda nima ko‘rinadi?\n`navbar` da `navbar-brand` ichida logotip va `navbar-menu` ichida `is-active` **siz** 3 ta havola bor. 390px telefonda (logotip bilan birga) nechta havola ko‘rinadi? Sonni kiriting.',
   1, '`navbar-menu` на узком экране спрятан — остаётся только логотип в `navbar-brand`.',
   'Tor ekranda `navbar-menu` yashirin — faqat `navbar-brand` dagi logotip qoladi.'),
  screen('landing-goal', 'concept',
   'Итог: logoipsum на Bulma\n'
   'Берём тот же макет logoipsum, что в HTML 03 и CSS 10: шапка с меню, первый экран с картинкой, подписка и подвал. Соберём его из классов Bulma — по одному блоку.\n'
   'Своего CSS будет всего два правила — только цвета макета.',
   'Yakun: Bulmadagi logoipsum\n'
   'HTML 03 va CSS 10 dagi o‘sha logoipsum maketini olamiz: menyuli yuqori qism, rasmli birinchi ekran, obuna va pastki qism. Uni Bulma klasslaridan — blokma-blok yig‘amiz.\n'
   'O‘z CSS imiz atigi ikkita qoida bo‘ladi — faqat maket ranglari.',
   LANDING, L_CSS),
  screen('landing-header', 'code',
   'Шаг 1. Шапка\n'
   'Шапка — это `navbar` с экрана выше: логотип в `navbar-brand`, четыре ссылки в `navbar-start`, кнопка Get Started в `navbar-end`. Не забываем `is-active`.\n'
   'Розовый фон и оранжевую кнопку Bulma не знает — это цвета макета. Их пишем в свой CSS: класс `orange` и фон для `.navbar`.',
   '1-qadam. Yuqori qism\n'
   'Yuqori qism — yuqoridagi ekrandagi `navbar`: `navbar-brand` da logotip, `navbar-start` da to‘rtta havola, `navbar-end` da Get Started tugmasi. `is-active` ni unutmaymiz.\n'
   'Pushti fon va to‘q sariq tugmani Bulma bilmaydi — bu maket ranglari. Ularni o‘z CSS imizga yozamiz: `orange` klassi va `.navbar` uchun fon.',
   L_HEADER, L_CSS),
  screen('landing-hero', 'code',
   'Шаг 2. Первый экран\n'
   'Две колонки: слева заголовок `title is-1`, текст и кнопки, справа картинка. Новый класс **is-vcentered** (по центру по вертикали) на `columns` — как `align-items: center` из CSS 07.\n'
   'Синие кнопки — готовый `is-link`, вторая — `is-outlined`. На телефоне картинка сама уйдёт под текст.',
   '2-qadam. Birinchi ekran\n'
   'Ikki ustun: chapda `title is-1` sarlavha, matn va tugmalar, o‘ngda rasm. `columns` dagi yangi **is-vcentered** (vertikal bo‘yicha markazda) klassi — CSS 07 dagi `align-items: center` kabi.\n'
   'Ko‘k tugmalar — tayyor `is-link`, ikkinchisi — `is-outlined`. Telefonda rasm o‘zi matn ostiga tushadi.',
   L_HERO, topics=('layout-centered',)),
  screen('landing-subscribe', 'code',
   'Шаг 3. Подписка: поле и кнопка вплотную\n'
   '**has-addons** (части вплотную) на `field` склеивает поле и кнопку в одну строку. Каждая часть — в своём `control`. **is-expanded** (растянуть) на `control` отдаёт полю всё свободное место.\n'
   'В CSS 10 для этого понадобились `display: flex` и `gap`.',
   '3-qadam. Obuna: maydon va tugma yonma-yon\n'
   '`field` dagi **has-addons** (qismlar bir-biriga yopishgan) maydon va tugmani bitta qatorga yopishtiradi. Har bir qism — o‘z `control` ida. `control` dagi **is-expanded** (cho‘zish) maydonga barcha bo‘sh joyni beradi.\n'
   'CSS 10 da buning uchun `display: flex` va `gap` kerak bo‘lgan edi.',
   L_SUBSCRIBE),
  screen('landing-footer', 'code',
   'Шаг 4. Подвал: footer и level\n'
   'Класс **footer** даёт подвалу фон и отступы. **level** (строка «слева — справа») разводит части по краям: `level-left` и `level-right`, каждый пункт — `level-item`. Это `justify-content: space-between` из CSS 07.\n'
   'На телефоне `level` сам ставит части друг под другом.',
   '4-qadam. Pastki qism: footer va level\n'
   '**footer** klassi pastki qismga fon va oraliq beradi. **level** («chapda — o‘ngda» qatori) qismlarni chetlarga ajratadi: `level-left` va `level-right`, har bir band — `level-item`. Bu CSS 07 dagi `justify-content: space-between`.\n'
   'Telefonda `level` qismlarni o‘zi bir-birining ostiga qo‘yadi.',
   L_FOOTER, L_CSS, topics=('layout-level',)),
  screen('landing', 'code',
   'Весь лендинг\n'
   'Собрали всё: шапка, первый экран, подписка, подвал. Своего CSS — два правила, только цвета макета. В CSS 10 мы написали для этого около 60 строк.\n'
   'Запомните: Bulma даёт расположение и вид, свой `style.css` — фирменные цвета. Сузьте окно — всё встанет в колонку без `@media`.',
   'Butun landing\n'
   'Hammasini yig‘dik: yuqori qism, birinchi ekran, obuna, pastki qism. O‘z CSS imiz — ikkita qoida, faqat maket ranglari. CSS 10 da buning uchun 60 qatorga yaqin yozgan edik.\n'
   'Eslab qoling: joylashuv va ko‘rinishni Bulma beradi, firma ranglarini — o‘z `style.css` ingiz. Oynani toraytiring — hammasi `@media` siz ustunga tushadi.',
   LANDING, L_CSS),
  screen('summary', 'summary',
   'Итог урока\n'
   '`navbar` и `is-active` для телефона → `card` с `card-image`, `card-content`, `card-footer` → форма `field` → `label` + `control` → `input` / `textarea` / `select` → `is-danger` / `is-success` → `notification` → `has-addons`, `is-vcentered`, `footer`, `level`.\n'
   'Дальше — задачи Bulma в разделе «Задачи». После них начинаем Python.',
   'Dars yakuni\n'
   '`navbar` va telefon uchun `is-active` → `card-image`, `card-content`, `card-footer` li `card` → `field` → `label` + `control` → `input` / `textarea` / `select` formasi → `is-danger` / `is-success` → `notification` → `has-addons`, `is-vcentered`, `footer`, `level`.\n'
   'Keyin — «Masalalar» bo‘limidagi Bulma masalalari. Ulardan so‘ng Python ni boshlaymiz.'),
 ]),
]


# ---------- Practice (Практика tab): student writes HTML with Bulma classes ----------
def p(ru, uz, ru_steps, uz_steps, starter, html, classes):
    return dict(ru=ru, uz=uz, ru_steps=ru_steps, uz_steps=uz_steps, starter=starter, html=html, classes=classes)


PRACTICE = {
 17: (
  p('Приветствие курса', 'Kurs salomlashuvi',
    ('Оформите блок Python Course: `section` и `container`, заголовок — `title`, текст под ним — `subtitle`.',
     'Ссылку Sign up сделайте синей кнопкой `is-link`.'),
    ('Python Course blokini bezang: `section` va `container`, sarlavha — `title`, ostidagi matn — `subtitle`.',
     'Sign up havolasini ko‘k `is-link` tugmaga aylantiring.'),
    '<section>\n  <div>\n    <h1>Python Course</h1>\n    <p>Start from zero.</p>\n    <a href="#">Sign up</a>\n  </div>\n</section>',
    '<section class="section">\n  <div class="container">\n    <h1 class="title">Python Course</h1>\n'
    '    <p class="subtitle">Start from zero.</p>\n    <a class="button is-link" href="#">Sign up</a>\n  </div>\n</section>',
    'section container title subtitle button is-link'),
  p('Три тарифа', 'Uchta tarif',
    ('Поставьте три тарифа в ряд: `columns` и три `column`.',
     'Каждый тариф — в `box`: название с классами `title is-5`, цена — обычным абзацем.'),
    ('Uchta tarifni qatorga qo‘ying: `columns` va uchta `column`.',
     'Har bir tarif — `box` ichida: nomi `title is-5` klasslari bilan, narxi — oddiy abzats.'),
    '<h2>Basic</h2>\n<p>$10 / month</p>\n<h2>Standard</h2>\n<p>$20 / month</p>\n<h2>Pro</h2>\n<p>$30 / month</p>',
    '\n'.join(f'''  <div class="column">
    <div class="box">
      <h2 class="title is-5">{name}</h2>
      <p>${price} / month</p>
    </div>
  </div>''' for name, price in (('Basic', 10), ('Standard', 20), ('Pro', 30))).join(('<div class="columns">\n', '\n</div>')),
    'columns column box title is-5'),
  p('Статья и боковая колонка', 'Maqola va yon ustun',
    ('Статья занимает две трети ширины (`is-two-thirds`), боковая колонка Topics — треть (`is-one-third`). Обе части — в `box`.',
     'Заголовок My Blog — по центру (`has-text-centered`) с отступом снизу `mb-5`. Всё внутри `section`.'),
    ('Maqola kenglikning uchdan ikkisini (`is-two-thirds`), Topics yon ustuni — uchdan birini (`is-one-third`) egallaydi. Ikkala qism — `box` ichida.',
     'My Blog sarlavhasi — markazda (`has-text-centered`), pastdan `mb-5` oraliq bilan. Hammasi `section` ichida.'),
    '<h1>My Blog</h1>\n<h2>How I learned HTML</h2>\n<p>I wrote one page every day.</p>\n<h3>Topics</h3>\n<p>HTML, CSS, Bulma</p>',
    '''<section class="section">
  <h1 class="title has-text-centered mb-5">My Blog</h1>
  <div class="columns">
    <div class="column is-two-thirds">
      <div class="box">
        <h2 class="title is-4">How I learned HTML</h2>
        <p>I wrote one page every day.</p>
      </div>
    </div>
    <div class="column is-one-third">
      <div class="box">
        <h3 class="title is-6">Topics</h3>
        <p>HTML, CSS, Bulma</p>
      </div>
    </div>
  </div>
</section>''',
    'section title has-text-centered mb-5 columns column is-two-thirds is-one-third box'),
 ),
 18: (
  p('Меню кафе', 'Kafe menyusi',
    ('Сделайте шапку кафе: логотип Coffee House — в `navbar-brand`, ссылки Menu, Prices, Contacts — в `navbar-start`.',
     'Меню должно быть видно и на телефоне. Проверьте на ширине 320px.'),
    ('Kafe uchun yuqori qism yasang: Coffee House logotipi — `navbar-brand` da, Menu, Prices, Contacts havolalari — `navbar-start` da.',
     'Menyu telefonda ham ko‘rinishi kerak. 320px kenglikda tekshiring.'),
    '<header>\n  <a href="#">Coffee House</a>\n  <nav>\n    <a href="#">Menu</a>\n    <a href="#">Prices</a>\n    <a href="#">Contacts</a>\n  </nav>\n</header>',
    '''<header class="navbar">
  <div class="navbar-brand">
    <a class="navbar-item" href="#"><strong>Coffee House</strong></a>
  </div>
  <div class="navbar-menu is-active">
    <nav class="navbar-start">
      <a class="navbar-item" href="#">Menu</a>
      <a class="navbar-item" href="#">Prices</a>
      <a class="navbar-item" href="#">Contacts</a>
    </nav>
  </div>
</header>''',
    'navbar navbar-brand navbar-menu is-active navbar-start navbar-item'),
  p('Карточка товара', 'Mahsulot kartasi',
    ('Соберите карточку `card`: картинка сверху в `card-image`, название Green Tea и цена $4 — в `card-content`.',
     'Внизу две ссылки `card-footer-item`: Buy и Save. Карточку поставьте в колонку `is-one-third`.'),
    ('`card` kartasini yig‘ing: yuqorida rasm `card-image` da, Green Tea nomi va $4 narxi — `card-content` da.',
     'Pastda ikkita `card-footer-item` havolasi: Buy va Save. Kartani `is-one-third` ustuniga qo‘ying.'),
    '<img src="images/course.svg" alt="Green tea">\n<h3>Green Tea</h3>\n<p>$4</p>\n<a href="#">Buy</a>\n<a href="#">Save</a>',
    '''<div class="columns">
  <div class="column is-one-third">
    <div class="card">
      <div class="card-image">
        <figure class="image">
          <img src="images/course.svg" alt="Green tea">
        </figure>
      </div>
      <div class="card-content">
        <h3 class="title is-5">Green Tea</h3>
        <p>$4</p>
      </div>
      <footer class="card-footer">
        <a class="card-footer-item" href="#">Buy</a>
        <a class="card-footer-item" href="#">Save</a>
      </footer>
    </div>
  </div>
</div>''',
    'columns column is-one-third card card-image image card-content card-footer card-footer-item'),
  p('Обратная связь', 'Qayta aloqa',
    ('Сверху — светло-синее сообщение `notification is-info is-light`: We answer in 24 hours.',
     'Ниже форма: поля Name (`input`) и Message (`textarea`), каждое в `field` с `label` и `control`. Кнопка Send — `is-link`.'),
    ('Yuqorida — och ko‘k `notification is-info is-light` xabari: We answer in 24 hours.',
     'Pastda forma: Name (`input`) va Message (`textarea`) maydonlari, har biri `label` va `control` bilan `field` ichida. Send tugmasi — `is-link`.'),
    '<p>We answer in 24 hours.</p>\n<form>\n  <label for="name">Name</label>\n  <input id="name" type="text">\n'
    '  <label for="message">Message</label>\n  <textarea id="message"></textarea>\n  <button type="submit">Send</button>\n</form>',
    '''<div class="notification is-info is-light">We answer in 24 hours.</div>
<form>
  <div class="field">
    <label class="label" for="name">Name</label>
    <div class="control">
      <input class="input" id="name" type="text">
    </div>
  </div>
  <div class="field">
    <label class="label" for="message">Message</label>
    <div class="control">
      <textarea class="textarea" id="message"></textarea>
    </div>
  </div>
  <button class="button is-link" type="submit">Send</button>
</form>''',
    'notification is-info is-light field label control input textarea button is-link'),
 ),
}


# ---------- Homework (Задачи): new statements for the existing six tasks ----------
def hw(title, uz_title, ru, uz, classes, criteria, uz_criteria):
    return dict(title=title, uz_title=uz_title, ru=ru, uz=uz, hint=classes, uz_hint=classes,
                criteria=criteria, uz_criteria=uz_criteria)


HOMEWORK = {
 'bulma-task-library-link': hw('Кнопки библиотеки', 'Kutubxona tugmalari',
  'Страница библиотеки Library с разделами Opening hours и About the library. Сверху две кнопки: `Hours` — заливная `is-primary`, ведёт к разделу `#hours`; `About` — с рамкой `is-outlined`, ведёт к `#about`.',
  'Opening hours va About the library bo‘limli Library kutubxonasi sahifasi. Yuqorida ikkita tugma: `Hours` — to‘liq rangli `is-primary`, `#hours` bo‘limiga olib boradi; `About` — chegarali `is-outlined`, `#about` ga olib boradi.',
  'section title buttons button is-primary is-outlined',
  ['`Hours` — заливная кнопка и ведёт к `#hours`.', '`About` — кнопка с рамкой и ведёт к `#about`.', 'Заголовки оформлены классом `title`.'],
  ['`Hours` — to‘liq rangli tugma va `#hours` ga olib boradi.', '`About` — chegarali tugma va `#about` ga olib boradi.', 'Sarlavhalar `title` klassi bilan bezatilgan.']),
 'bulma-task-room-layout': hw('План и заметки', 'Reja va eslatmalar',
  'Страница планировщика: два блока `Plan` и `Notes`, каждый в `box`. На компьютере `Notes` занимает две трети ширины, `Plan` — треть. На телефоне блоки стоят друг под другом.',
  'Rejalashtiruvchi sahifasi: `Plan` va `Notes` bloklari, har biri `box` ichida. Kompyuterda `Notes` kenglikning uchdan ikkisini, `Plan` — uchdan birini egallaydi. Telefonda bloklar bir-birining ostida turadi.',
  'columns column is-one-third is-two-thirds box',
  ['На 320px блоки идут друг под другом.', 'На 900px `Notes` примерно вдвое шире `Plan`.', 'Каждый блок — в `box`.'],
  ['320px da bloklar bir-birining ostida.', '900px da `Notes` `Plan` dan taxminan ikki baravar keng.', 'Har bir blok — `box` ichida.']),
 'bulma-task-weekly-schedule': hw('Расписание на неделю', 'Haftalik jadval',
  'Экран Weekly Schedule: заголовок, два события в колонках — `Monday: Reading` и `Friday: Practice`, каждое в `box`. Под ними на всю ширину — заметка `Bring a notebook.`. Своим CSS нарисуйте у заметки цветную линию слева.',
  'Weekly Schedule ekrani: sarlavha, ustunlarda ikkita tadbir — `Monday: Reading` va `Friday: Practice`, har biri `box` ichida. Ularning ostida butun kenglikda — `Bring a notebook.` eslatmasi. O‘z CSS ingiz bilan eslatmaning chap tomoniga rangli chiziq chizing.',
  'section container title columns column box',
  ['На компьютере события рядом, на телефоне — друг под другом.', 'Заметка — под обеими колонками, на всю ширину.', 'Ваше CSS-правило рисует линию слева у заметки.'],
  ['Kompyuterda tadbirlar yonma-yon, telefonda — bir-birining ostida.', 'Eslatma — ikkala ustun ostida, butun kenglikda.', 'CSS qoidangiz eslatmaning chap tomonida chiziq chizadi.']),
 'bulma-task-card-navigation': hw('Меню и карточка кружка', 'Menyu va to‘garak kartasi',
  'Страница Art Club. Сверху меню `navbar`: логотип и ссылки `Workshop` (ведёт к карточке `#club`) и `Contact` (ведёт к `#contact`). Меню видно и на телефоне. Ниже — карточка `card` кружка Drawing и абзац `Room 5` с `id="contact"`.',
  'Art Club sahifasi. Yuqorida `navbar` menyusi: logotip va `Workshop` (`#club` kartasiga olib boradi) hamda `Contact` (`#contact` ga olib boradi) havolalari. Menyu telefonda ham ko‘rinadi. Pastda — Drawing to‘garagining `card` kartasi va `id="contact"` li `Room 5` abzatsi.',
  'navbar navbar-brand navbar-menu is-active navbar-start navbar-item card card-content title',
  ['Меню видно на ширине 320px.', 'Ссылки ведут к `#club` и `#contact`.', 'В карточке есть `card-content`.'],
  ['Menyu 320px kenglikda ko‘rinadi.', 'Havolalar `#club` va `#contact` ga olib boradi.', 'Kartada `card-content` bor.']),
 'bulma-task-form-repair': hw('Почините форму клуба', 'Klub formasini tuzating',
  'Форма записи в клуб сломана: подпись не связана с полем, у полей нет имён. Сделайте её на Bulma: поле `Email` (обязательное, `type="email"`) и список `Level` с вариантами Beginner и Regular. Покажите пример ошибки: красная рамка у email и текст `Enter a valid email.` под ним.',
  'Klubga yozilish formasi buzilgan: yozuv maydonga bog‘lanmagan, maydonlarda nom yo‘q. Uni Bulmada qiling: `Email` maydoni (majburiy, `type="email"`) va Beginner hamda Regular variantli `Level` ro‘yxati. Xato namunasini ko‘rsating: email da qizil chegara va ostida `Enter a valid email.` matni.',
  'field label control input is-danger help select button is-primary',
  ['Клик по подписи Email ставит курсор в поле (`for` и `id`).', 'У полей есть `name`, email обязательный.', 'Ошибка: красная рамка и красный текст под полем.', 'Уровень выбирается из списка `select`.'],
  ['Email yozuvi bosilganda kursor maydonga tushadi (`for` va `id`).', 'Maydonlarda `name` bor, email majburiy.', 'Xato: qizil chegara va maydon ostida qizil matn.', 'Daraja `select` ro‘yxatidan tanlanadi.']),
 'bulma-task-club-assessment': hw('Контрольная: запись в кружки', 'Nazorat: to‘garakka yozilish',
  'Итоговая страница School Clubs: меню со ссылками на клубы и на форму, две карточки клубов в колонках и форма записи — имя и выбор клуба. Своим CSS сделайте заметную рамку фокуса у ссылок меню. Тексты можно заменить на свои.',
  'School Clubs yakuniy sahifasi: klublar va formaga havolali menyu, ustunlarda ikkita klub kartasi va yozilish formasi — ism va klub tanlovi. O‘z CSS ingiz bilan menyu havolalariga sezilarli fokus ramkasini bering. Matnlarni o‘zingiznikiga almashtirish mumkin.',
  'navbar navbar-item section container columns column card card-content field label control input select button',
  ['На 900px две карточки рядом, на 320px — друг под другом.', 'Ссылки меню ведут к карточкам и к форме.', 'У полей есть подписи `label` и имена `name`.', 'При нажатии Tab фокус на ссылке меню хорошо видно.'],
  ['900px da ikkita karta yonma-yon, 320px da — bir-birining ostida.', 'Menyu havolalari kartalar va formaga olib boradi.', 'Maydonlarda `label` yozuvi va `name` nomi bor.', 'Tab bosilganda menyu havolasidagi fokus yaxshi ko‘rinadi.']),
}


# ---------- Reference: «класс (простыми словами)» ----------
REFERENCE = [
 ('layout-install', 'link · Bulma CSS',
  'link (подключение Bulma). Одна строка в head с адресом CDN. Свой style.css подключайте после неё — тогда ваши правила главнее.',
  'link (Bulmani ulash). head dagi CDN manzilli bitta qator. O‘z style.css faylingizni undan keyin ulang — shunda qoidalaringiz ustun bo‘ladi.', INSTALL),
 ('layout-container', 'section · container',
  'section (блок с отступами сверху и снизу) отделяет часть страницы. container (содержимое по центру) не даёт тексту растянуться на широком экране. Порядок: section → container → содержимое.',
  'section (yuqori va pastdan oraliqli blok) sahifa qismini ajratadi. container (mazmun markazda) matnni keng ekranda cho‘zilishiga yo‘l qo‘ymaydi. Tartib: section → container → mazmun.', CONTAINER),
 ('layout-columns', 'columns · column',
  'columns (ряд) — родитель, column (колонка) — каждый блок. Колонки делят ширину поровну. column лежит прямо внутри columns.',
  'columns (qator) — ota element, column (ustun) — har bir blok. Ustunlar kenglikni teng bo‘ladi. column to‘g‘ridan-to‘g‘ri columns ichida turadi.', COLUMNS),
 ('layout-sizes', 'is-half · is-one-third · is-two-thirds',
  'Размер колонки: is-half (половина), is-one-third (треть), is-two-thirds (две трети), is-one-quarter (четверть). Колонка без размера забирает остаток.',
  'Ustun o‘lchami: is-half (yarmi), is-one-third (uchdan biri), is-two-thirds (uchdan ikkisi), is-one-quarter (to‘rtdan biri). O‘lchamsiz ustun qolgan joyni oladi.', SIZES),
 ('layout-mobile', 'columns is-mobile',
  'is-mobile (ряд и на телефоне). Без него на экране уже 769px колонки встают друг под другом. Подходит для коротких блоков.',
  'is-mobile (telefonda ham qator). Usiz 769px dan tor ekranda ustunlar ustma-ust turadi. Qisqa bloklar uchun mos.', MOBILE),
 ('layout-centered', 'is-vcentered · is-centered',
  'is-vcentered (по центру по вертикали) на columns выравнивает колонки по середине высоты. is-centered (колонки по центру) ставит узкие колонки в середину ряда.',
  'columns dagi is-vcentered (vertikal markazda) ustunlarni balandlik o‘rtasiga tekislaydi. is-centered (ustunlar markazda) tor ustunlarni qator o‘rtasiga qo‘yadi.',
  '<div class="columns is-centered">\n  <div class="column is-half">\n    <div class="box has-text-centered">Centered column</div>\n  </div>\n</div>'),
 ('layout-level', 'level · level-left · level-right',
  'level (строка «слева — справа») разводит части по краям, как justify-content: space-between. Каждый пункт — level-item. На телефоне части встают друг под другом.',
  'level («chapda — o‘ngda» qatori) qismlarni chetlarga ajratadi, justify-content: space-between kabi. Har bir band — level-item. Telefonda qismlar ustma-ust turadi.', L_FOOTER),
 ('elements-title', 'title · subtitle · is-1…is-6',
  'title (крупный жирный заголовок), subtitle (подзаголовок). Размер: is-1 — самый большой, is-6 — самый маленький. Тег задаёт смысл, класс — размер.',
  'title (katta qalin sarlavha), subtitle (kichik sarlavha). O‘lcham: is-1 — eng katta, is-6 — eng kichik. Teg maʼnoni, klass o‘lchamni beradi.', TITLES),
 ('elements-button', 'button · buttons · is-primary · is-outlined',
  'button (кнопка) — на button или ссылке a. Цвет: is-primary, is-link, is-warning, is-danger. is-outlined — только рамка, is-small / is-large — размер. buttons — ряд кнопок с отступами.',
  'button (tugma) — button yoki a havolada. Rang: is-primary, is-link, is-warning, is-danger. is-outlined — faqat chegara, is-small / is-large — o‘lcham. buttons — oraliqli tugmalar qatori.', BUTTONS),
 ('elements-box', 'box',
  'box (белый блок с тенью и отступом) — самая простая карточка для заметки или тарифа.',
  'box (soyali va oraliqli oq blok) — eslatma yoki tarif uchun eng oddiy karta.', BOX),
 ('elements-spacing', 'mt-4 · p-4 · mb-0',
  'Отступы: m — снаружи, p — внутри. Сторона: t сверху, b снизу, l слева, r справа, x по бокам, y сверху и снизу. Размер 0–6. mt-4 — сверху, p-4 — со всех сторон.',
  'Oraliqlar: m — tashqi, p — ichki. Tomon: t yuqori, b past, l chap, r o‘ng, x yonlar, y yuqori va past. O‘lcham 0–6. mt-4 — yuqoridan, p-4 — har tomondan.', SPACING),
 ('elements-centered', 'has-text-centered · has-text-grey',
  'has-text-centered (текст по центру), has-text-grey / has-text-danger (цвет текста), has-text-weight-bold (жирный). Помощники начинаются с has-.',
  'has-text-centered (matn markazda), has-text-grey / has-text-danger (matn rangi), has-text-weight-bold (qalin). Yordamchilar has- bilan boshlanadi.', HELPERS),
 ('elements-image', 'image · is-128x128',
  'image (обёртка для картинки) — img внутри растягивается на ширину блока. Готовые квадраты: is-64x64, is-128x128. is-rounded на img делает картинку круглой.',
  'image (rasm o‘rami) — ichidagi img blok kengligiga yoyiladi. Tayyor kvadratlar: is-64x64, is-128x128. img dagi is-rounded rasmni yumaloq qiladi.',
  '<figure class="image is-128x128">\n  <img class="is-rounded" src="images/course.svg" alt="Avatar">\n</figure>'),
 ('elements-notification', 'notification · is-success · is-light',
  'notification (цветная плашка с сообщением). Цвет: is-success, is-info, is-warning, is-danger. is-light — светлый фон.',
  'notification (xabarli rangli plashka). Rang: is-success, is-info, is-warning, is-danger. is-light — och fon.', NOTIFICATION),
 ('navigation-navbar', 'navbar · navbar-brand · navbar-menu',
  'navbar (полоса меню): navbar-brand — логотип, navbar-menu — меню, в нём navbar-start (слева) и navbar-end (справа). Каждая ссылка — navbar-item.',
  'navbar (menyu chizig‘i): navbar-brand — logotip, navbar-menu — menyu, ichida navbar-start (chapda) va navbar-end (o‘ngda). Har bir havola — navbar-item.', NAVBAR),
 ('navigation-active', 'navbar-menu is-active',
  'is-active (меню открыто). На экране уже 1024px Bulma прячет navbar-menu. Без JavaScript пишем navbar-menu is-active — меню видно всегда.',
  'is-active (menyu ochiq). 1024px dan tor ekranda Bulma navbar-menu ni yashiradi. JavaScript siz navbar-menu is-active yozamiz — menyu doim ko‘rinadi.', NAVBAR),
 ('navigation-card', 'card · card-image · card-content · card-footer',
  'card (карточка товара или курса): card-image — картинка, card-content — текст, card-footer — ссылки внизу, каждая card-footer-item.',
  'card (mahsulot yoki kurs kartasi): card-image — rasm, card-content — matn, card-footer — pastdagi havolalar, har biri card-footer-item.', CARD),
 ('forms-field', 'field · label · control · help',
  'field (одно поле с подписью) → label (подпись) + control (обёртка поля) → input. help — подсказка под полем. for и id связывают подпись и поле.',
  'field (yozuvli bitta maydon) → label (yozuv) + control (maydon o‘rami) → input. help — maydon ostidagi maslahat. for va id yozuvni maydonga bog‘laydi.', FORM),
 ('forms-input', 'input · textarea · checkbox',
  'input (поле ввода) и textarea (большое поле) получают класс с тем же именем. Галочка — label class="checkbox" с input внутри.',
  'input (kiritish maydoni) va textarea (katta maydon) o‘z nomidagi klassni oladi. Belgi katakchasi — ichida input bo‘lgan label class="checkbox".',
  '<input class="input" type="text" placeholder="Name">\n<textarea class="textarea mt-2" placeholder="Message"></textarea>\n<label class="checkbox mt-2">\n  <input type="checkbox"> I agree\n</label>'),
 ('forms-select', 'select · is-fullwidth',
  'select (список). Класс ставят на div-обёртку, а настоящий select — внутрь. is-fullwidth растягивает список на всю ширину.',
  'select (ro‘yxat). Klass div o‘ramga qo‘yiladi, haqiqiy select esa ichiga. is-fullwidth ro‘yxatni butun kenglikka yoyadi.',
  '<div class="select is-fullwidth">\n  <select>\n    <option>HTML</option>\n    <option>Python</option>\n  </select>\n</div>'),
 ('forms-errors', 'is-danger · is-success · has-addons',
  'input is-danger и help is-danger — красная рамка и текст ошибки, is-success — зелёный «всё верно». has-addons на field склеивает поле и кнопку.',
  'input is-danger va help is-danger — qizil chegara va xato matni, is-success — yashil «to‘g‘ri». field dagi has-addons maydon va tugmani yopishtiradi.', STATES),
]
