"""CSS 09 · Responsive basics — rewritten 2026-11-14 in the owner's style.

Viewport meta, max-width containers, fluid images, one @media rule, flex-wrap.
The interactive viewport lab is kept.
"""
from .common import lesson, screen, lab, check

CARDS = '<div class="cards">\n  <div class="card">HTML</div>\n  <div class="card">CSS</div>\n  <div class="card">Python</div>\n</div>'
CSS = ('.cards { display: flex; gap: 12px; }\n.card { flex: 1; padding: 16px; background-color: #e8dbff; border: 1px solid #654296; }\n'
       '@media (max-width: 480px) {\n  .cards { flex-direction: column; }\n}')

LESSON = lesson(15, 'css-responsive', 'Адаптивность: сайт на телефоне', 'Moslashuvchanlik: telefondagi sayt',
 'Сделаем так, чтобы страница хорошо выглядела и на компьютере, и на телефоне: viewport, резиновая ширина, картинки и @media.',
 'Sahifa kompyuterda ham, telefonda ham yaxshi ko‘rinishini taʼminlaymiz: viewport, moslashuvchi kenglik, rasmlar va @media.',
 'Flexbox, отступы, размеры.', 'Flexbox, oraliqlar, o‘lchamlar.',
 'Подключать meta viewport, использовать max-width и margin: 0 auto, max-width: 100% для картинок, писать @media (max-width: …) и flex-wrap.',
 'meta viewport ulash, max-width va margin: 0 auto, rasmlar uchun max-width: 100% ishlatish, @media (max-width: …) va flex-wrap yozish.', [
 screen('intro', 'concept',
  'Что такое адаптивность\n'
  '**Адаптивный сайт** (подстраивается под экран) на компьютере показывает карточки в ряд, а на телефоне — друг под другом. Содержимое то же, меняется только расположение.\n'
  'Больше половины людей открывают сайты с телефона, поэтому это проверяют всегда. Запомните: широко — в ряд, узко — в колонку.',
  'Moslashuvchanlik nima\n'
  '**Moslashuvchan sayt** (ekranga moslashadi) kompyuterda kartalarni qatorda, telefonda esa bir-birining ostida ko‘rsatadi. Mazmun o‘sha, faqat joylashuv o‘zgaradi.\n'
  'Odamlarning yarmidan ko‘pi saytlarni telefondan ochadi, shuning uchun bu doim tekshiriladi. Eslab qoling: keng — qatorda, tor — ustunda.',
  CARDS, CSS),
 screen('viewport', 'explanation',
  'Строка viewport в head\n'
  'Без неё телефон показывает сайт как маленькую копию компьютерной версии. Эта строка говорит: «ширина страницы = ширина экрана телефона»:\n'
  '`<meta name="viewport" content="width=device-width, initial-scale=1">`\n'
  'Она уже есть в каркасе, который VS Code вставляет по `!`. Просто не удаляйте её.',
  'head dagi viewport qatori\n'
  'Usiz telefon saytni kompyuter versiyasining kichik nusxasi kabi ko‘rsatadi. Bu qator aytadi: «sahifa kengligi = telefon ekrani kengligi»:\n'
  '`<meta name="viewport" content="width=device-width, initial-scale=1">`\n'
  'U VS Code `!` orqali qo‘yadigan tuzilmada allaqachon bor. Shunchaki uni o‘chirmang.'),
 screen('container', 'code',
  'Резиновая ширина: max-width\n'
  'Не задавайте блокам фиксированную ширину вроде `width: 900px` — на телефоне блок вылезет за экран. Пишите **max-width** (не шире чем) и `margin: 0 auto`.\n'
  'Тогда на компьютере блок 600px по центру, а на телефоне он сам становится уже.',
  'Moslashuvchi kenglik: max-width\n'
  'Bloklarga `width: 900px` kabi qatʼiy kenglik bermang — telefonda blok ekrandan chiqib ketadi. **max-width** (bundan keng emas) va `margin: 0 auto` yozing.\n'
  'Unda kompyuterda blok markazda 600px, telefonda esa o‘zi torayadi.',
  '<div class="page">\n  <h2>Blog</h2>\n  <p>Short notes about learning to code.</p>\n</div>',
  '.page {\n  max-width: 600px;\n  margin: 0 auto;\n  padding: 16px;\n  background-color: #f3ebff;\n}'),
 screen('images', 'code',
  'Картинки не должны вылезать\n'
  'Большая картинка на узком экране вылезет за край. Одно правило для всех картинок решает это: `max-width: 100%` и `height: auto` — картинка не шире своего блока и не сплющивается.\n'
  'Запомните: это правило пишут в начале почти каждого style.css.',
  'Rasmlar chiqib ketmasin\n'
  'Katta rasm tor ekranda chetdan chiqib ketadi. Barcha rasmlar uchun bitta qoida buni hal qiladi: `max-width: 100%` va `height: auto` — rasm o‘z blokidan keng emas va yassilanmaydi.\n'
  'Eslab qoling: bu qoida deyarli har bir style.css boshida yoziladi.',
  '<img src="images/course.svg" alt="Planet" width="900">',
  'img {\n  max-width: 100%;\n  height: auto;\n}'),
 screen('media', 'code',
  '@media — правила для узкого экрана\n'
  '**@media** (условие экрана) включает правила только при нужной ширине: `@media (max-width: 480px) { ... }` — «если экран **уже 480px**, то…».\n'
  'Здесь на широком экране карточки в ряд, а на узком `flex-direction: column` ставит их в колонку. Правила внутри @media пишем **в конце** файла.',
  '@media — tor ekran uchun qoidalar\n'
  '**@media** (ekran sharti) qoidalarni faqat kerakli kenglikda yoqadi: `@media (max-width: 480px) { ... }` — «agar ekran **480px dan tor** bo‘lsa, unda…».\n'
  'Bu yerda keng ekranda kartalar qatorda, torda esa `flex-direction: column` ularni ustunga qo‘yadi. @media ichidagi qoidalar faylning **oxirida** yoziladi.',
  CARDS, CSS),
 lab('viewport-lab',
  'Поменяйте ширину результата\n'
  'Выберите ширину 320, 480 или 640 пикселей и смотрите, как карточки перестраиваются. До 480px — колонка, шире — ряд.\n'
  'Так же проверяйте свой сайт: в Chrome нажмите F12 и значок телефона в панели разработчика.',
  'Natija kengligini o‘zgartiring\n'
  '320, 480 yoki 640 piksel kenglikni tanlang va kartalar qanday qayta joylashishini kuzating. 480px gacha — ustun, kengroq — qator.\n'
  'O‘z saytingizni ham shunday tekshiring: Chrome da F12 ni va dasturchi panelidagi telefon belgisini bosing.',
  CARDS, CSS, kind='viewport'),
 screen('wrap', 'code',
  'flex-wrap — адаптивность без @media\n'
  'Карточкам с шириной `180px` и контейнеру с `flex-wrap: wrap` @media даже не нужен: на широком экране они встанут по 3–4 в ряд, на узком — по 1–2.\n'
  'Это самый простой способ сделать каталог товаров для любого экрана.',
  'flex-wrap — @media siz moslashuvchanlik\n'
  '`180px` kenglikdagi kartalar va `flex-wrap: wrap` li konteynerga @media hatto kerak emas: keng ekranda ular qatorda 3–4 tadan, torda 1–2 tadan turadi.\n'
  'Bu har qanday ekran uchun mahsulotlar katalogini yasashning eng oddiy usuli.',
  '<div class="shop">\n  <div class="item">Tea</div>\n  <div class="item">Coffee</div>\n  <div class="item">Juice</div>\n  <div class="item">Water</div>\n</div>',
  '.shop {\n  display: flex;\n  flex-wrap: wrap;\n  gap: 12px;\n}\n.item {\n  width: 180px;\n  padding: 16px;\n  background-color: #e6f4ed;\n}'),
 screen('font', 'code',
  'Меньше заголовок на телефоне\n'
  'Огромный заголовок на телефоне занимает весь экран. В @media уменьшаем его: на компьютере `40px`, на узком экране `24px`.\n'
  'В одном @media можно писать сразу несколько правил.',
  'Telefonda kichikroq sarlavha\n'
  'Ulkan sarlavha telefonda butun ekranni egallaydi. @media da uni kichraytiramiz: kompyuterda `40px`, tor ekranda `24px`.\n'
  'Bitta @media ichida birdaniga bir nechta qoida yozish mumkin.',
  '<h1>Learn web development</h1>\n<p>Start today.</p>',
  'h1 { font-size: 40px; }\n@media (max-width: 480px) {\n  h1 { font-size: 24px; }\n  p { font-size: 14px; }\n}'),
 check('media-check', 'Сработает ли @media?\nПравило `@media (max-width: 600px)`. Ширина экрана телефона — 390px. Введите 1, если правило сработает, или 0, если нет.',
  '@media ishlaydimi?\n`@media (max-width: 600px)` qoidasi. Telefon ekrani kengligi — 390px. Qoida ishlasa 1, ishlamasa 0 kiriting.',
  1, '390 меньше 600, значит экран «уже 600px» — правило работает.', '390 600 dan kichik, demak ekran «600px dan tor» — qoida ishlaydi.'),
 screen('workshop', 'explanation',
  'Практика: страница для телефона\n'
  'Возьмите страницу с шапкой и карточками. Проверьте `meta viewport`, сделайте контейнер `max-width: 900px; margin: 0 auto`, картинкам — `max-width: 100%`.\n'
  'Добавьте `@media (max-width: 600px)`: шапка и карточки встают в колонку, меню прячется или уменьшается. Проверьте в Chrome через F12.',
  'Amaliyot: telefon uchun sahifa\n'
  'Sarlavha qismi va kartalari bor sahifani oling. `meta viewport` ni tekshiring, konteynerni `max-width: 900px; margin: 0 auto`, rasmlarni — `max-width: 100%` qiling.\n'
  '`@media (max-width: 600px)` qo‘shing: sarlavha qismi va kartalar ustunga turadi, menyu yashirinadi yoki kichrayadi. Chrome da F12 orqali tekshiring.'),
 screen('summary', 'summary',
  'Адаптивность\n'
  '`meta viewport` в head, `max-width` + `margin: 0 auto` вместо фиксированной ширины, `img { max-width: 100%; height: auto; }`, `@media (max-width: …)` для узких экранов, `flex-wrap: wrap` для каталогов.\n'
  'Следующая тема — итог: верстаем макет logoipsum целиком.',
  'Moslashuvchanlik\n'
  'head da `meta viewport`, qatʼiy kenglik o‘rniga `max-width` + `margin: 0 auto`, `img { max-width: 100%; height: auto; }`, tor ekranlar uchun `@media (max-width: …)`, kataloglar uchun `flex-wrap: wrap`.\n'
  'Keyingi mavzu — yakun: logoipsum maketini to‘liq yasaymiz.'),
])
