"""CSS 02 · Selectors — rewritten 2026-11-14 in the owner's style (slides css-01: selector types).

Owner decision: no attribute selectors. Specificity as (id, class, tag) added 2026-11-25 at the owner's request.
"""
from .common import lesson, screen, check

MENU = '<a href="#">Home</a>\n<a href="#" class="active">Shop</a>\n<a href="#">Blog</a>'

LESSON = lesson(8, 'css-selectors', 'Селекторы: теги, классы и id', 'Selektorlar: teglar, klasslar va id',
 'Научимся выбирать нужные элементы: все теги сразу, группу по классу, один элемент по id и элементы внутри блока.',
 'Kerakli elementlarni tanlashni o‘rganamiz: barcha teglarni birdan, klass bo‘yicha guruhni, id bo‘yicha bitta elementni va blok ichidagi elementlarni.',
 'Правило CSS и подключение style.css.', 'CSS qoidasi va style.css ulash.',
 'Использовать селекторы тега, .класса, #id, потомка (через пробел) и группы (через запятую); понимать, что правило ниже перекрывает правило выше.',
 'Teg, .klass, #id, avlod (bo‘sh joy orqali) va guruh (vergul orqali) selektorlarini ishlatish; pastdagi qoida yuqoridagini almashtirishini tushunish.', [
 screen('intro', 'concept',
  'Селектор — кого меняем\n'
  '**Селектор** (выбор элемента) стоит перед `{ }` и говорит, к каким элементам применить стиль. Сегодня пять видов: тег, класс, id, «внутри блока» и группа.\n'
  'Запомните: сначала выбираем, потом меняем.',
  'Selektor — kimni o‘zgartiramiz\n'
  '**Selektor** (elementni tanlash) `{ }` dan oldin turadi va uslub qaysi elementlarga qo‘llanishini aytadi. Bugun besh turi: teg, klass, id, «blok ichida» va guruh.\n'
  'Eslab qoling: avval tanlaymiz, keyin o‘zgartiramiz.',
  MENU, 'a { color: #555555; }\n.active { color: #e07a2e; font-size: 20px; }'),
 screen('tag', 'code',
  'Селектор тега\n'
  '**Селектор тега** (имя тега без скобок) выбирает **все** такие элементы на странице. `p` — все абзацы, `h2` — все заголовки второго уровня.\n'
  'Удобно для общего вида: например, один шрифт и цвет для всех абзацев.',
  'Teg selektori\n'
  '**Teg selektori** (qavssiz teg nomi) sahifadagi **barcha** shunday elementlarni tanlaydi. `p` — barcha abzatslar, `h2` — barcha ikkinchi daraja sarlavhalar.\n'
  'Umumiy ko‘rinish uchun qulay: masalan, barcha abzatslar uchun bitta shrift va rang.',
  '<h2>Tea</h2>\n<p>Green tea.</p>\n<h2>Coffee</h2>\n<p>Black coffee.</p>', 'h2 { color: #654296; }\np { color: #444444; }'),
 screen('class', 'code',
  'Селектор класса: точка\n'
  '**Класс** (общее имя для группы элементов) задаётся в HTML: `class="btn"`. В CSS перед ним ставим **точку**: `.btn`.\n'
  'Один класс можно дать многим элементам. Запомните: точка = класс, это самый частый селектор в работе.',
  'Klass selektori: nuqta\n'
  '**Klass** (elementlar guruhi uchun umumiy nom) HTML da beriladi: `class="btn"`. CSS da undan oldin **nuqta** qo‘yamiz: `.btn`.\n'
  'Bitta klassni ko‘p elementga berish mumkin. Eslab qoling: nuqta = klass, bu ishda eng ko‘p ishlatiladigan selektor.',
  '<a class="btn">Buy</a>\n<a class="btn">Read</a>\n<a>Help</a>', '.btn {\n  background-color: #654296;\n  color: white;\n}'),
 screen('id', 'code',
  'Селектор id: решётка\n'
  '**id** (уникальное имя одного элемента) задаётся так: `id="logo"`. В CSS перед ним ставим **решётку**: `#logo`.\n'
  'id должен быть один на странице. Для оформления чаще берут класс, а id — для якорей и особых элементов.',
  'id selektori: panjara\n'
  '**id** (bitta elementning yagona nomi) shunday beriladi: `id="logo"`. CSS da undan oldin **panjara** qo‘yamiz: `#logo`.\n'
  'id sahifada bitta bo‘lishi kerak. Bezash uchun ko‘pincha klass olinadi, id esa langarlar va maxsus elementlar uchun.',
  '<h1 id="logo">Book Club</h1>\n<h1>News</h1>', '#logo { color: #e07a2e; }'),
 screen('class-vs-id', 'comparison',
  'Класс или id\n'
  'Вариант A: класс `.card` у трёх блоков — все три одинаковые. Вариант B: `#main-card` только у одного блока.\n'
  'Запомните: **класс** — для многих («все карточки»), **id** — для одного («эта карточка»).',
  'Klass yoki id\n'
  'A varianti: uchta blokda `.card` klassi — uchalasi bir xil. B varianti: `#main-card` faqat bitta blokda.\n'
  'Eslab qoling: **klass** — ko‘pchilik uchun («barcha kartalar»), **id** — bittasi uchun («shu karta»).',
  '<div class="card">One</div>\n<div class="card">Two</div>\n<div class="card">Three</div>', '.card { background-color: #f3ebff; }',
  other_html='<div>One</div>\n<div id="main-card">Two</div>\n<div>Three</div>', other_css='#main-card { background-color: #f3ebff; }'),
 screen('descendant', 'code',
  'Внутри блока: селектор через пробел\n'
  '**Селектор потомка** (элемент внутри другого) пишется через **пробел**: `.card p` — «все абзацы внутри `.card`».\n'
  'Абзац снаружи карточки не меняется. Это удобно, чтобы не придумывать класс каждому элементу.',
  'Blok ichida: bo‘sh joyli selektor\n'
  '**Avlod selektori** (boshqa element ichidagi element) **bo‘sh joy** bilan yoziladi: `.card p` — «`.card` ichidagi barcha abzatslar».\n'
  'Karta tashqarisidagi abzats o‘zgarmaydi. Bu har elementga klass o‘ylab topmaslik uchun qulay.',
  '<div class="card">\n  <p>Inside the card</p>\n</div>\n<p>Outside the card</p>', '.card p {\n  color: #654296;\n  font-size: 20px;\n}'),
 screen('group', 'code',
  'Несколько селекторов сразу: запятая\n'
  '**Группа** (одинаковый стиль для разных селекторов) пишется через **запятую**: `h1, h2 { ... }`.\n'
  'Не путайте: пробел — «внутри», запятая — «и тот, и другой».',
  'Bir nechta selektor birdan: vergul\n'
  '**Guruh** (turli selektorlar uchun bir xil uslub) **vergul** bilan yoziladi: `h1, h2 { ... }`.\n'
  'Adashtirmang: bo‘sh joy — «ichida», vergul — «u ham, bu ham».',
  '<h1>Our school</h1>\n<h2>Courses</h2>\n<p>We teach HTML and CSS.</p>', 'h1, h2 { color: #654296; }\np { color: #444444; }'),
 screen('order', 'code',
  'Если два правила спорят\n'
  'Здесь абзац получает два цвета. Побеждает правило, которое **ниже** в файле, — абзац зелёный.\n'
  'Правило с классом сильнее правила с тегом, а id сильнее класса. Запомните простой порядок: тег < класс < id.',
  'Ikki qoida bahslashsa\n'
  'Bu yerda abzats ikki rang oladi. Faylda **pastroqdagi** qoida yutadi — abzats yashil.\n'
  'Klassli qoida tegli qoidadan kuchli, id esa klassdan kuchli. Oddiy tartibni eslab qoling: teg < klass < id.',
  '<p>Which color am I?</p>', 'p { color: red; }\np { color: green; }'),
 screen('specificity', 'code',
  'Кто сильнее: приоритет селектора\n'
  'Силу селектора называют **специфичностью** (приоритетом). Её записывают тремя числами: **(id, класс, тег)**. В VS Code наведите мышку на селектор — увидите эти числа.\n'
  '`h1` — (0, 0, 1): один тег.\n'
  '`.title` — (0, 1, 0): один класс.\n'
  '`#main` — (1, 0, 0): один id.\n'
  '`#main .title h1` — (1, 1, 1): h1 внутри .title внутри #main.\n'
  'Сравниваем слева направо: сначала id, потом классы, потом теги. Один id сильнее любого количества классов. Поэтому заголовок зелёный, хотя правило `#main` написано первым.\n'
  'Числа равны — побеждает правило ниже в файле. Атрибут `style="..."` сильнее всех.',
  'Kim kuchli: selektor ustuvorligi\n'
  'Selektor kuchi **spetsifiklik** (ustuvorlik) deyiladi. U uchta son bilan yoziladi: **(id, klass, teg)**. VS Code da sichqonchani selektor ustiga olib boring — shu sonlarni ko‘rasiz.\n'
  '`h1` — (0, 0, 1): bitta teg.\n'
  '`.title` — (0, 1, 0): bitta klass.\n'
  '`#main` — (1, 0, 0): bitta id.\n'
  '`#main .title h1` — (1, 1, 1): #main ichidagi .title ichidagi h1.\n'
  'Chapdan o‘ngga solishtiramiz: avval id, keyin klasslar, keyin teglar. Bitta id istalgan miqdordagi klassdan kuchli. Shuning uchun sarlavha yashil, garchi `#main` qoidasi birinchi yozilgan bo‘lsa ham.\n'
  'Sonlar teng bo‘lsa — faylda pastdagi qoida yutadi. `style="..."` atributi hammadan kuchli.',
  '<h1 id="main" class="title">Which color am I?</h1>', '#main { color: green; }\n.title { color: red; }\nh1 { color: blue; }'),
 check('matches', 'Сколько элементов выберет селектор?\nНа странице: `<p class="note">`, `<p>`, `<div class="note">`. Сколько элементов выберет `.note`? Введите число.',
  'Selektor nechta elementni tanlaydi?\nSahifada: `<p class="note">`, `<p>`, `<div class="note">`. `.note` nechta elementni tanlaydi? Sonni kiriting.',
  2, '.note выбирает все элементы с классом note, неважно какой это тег.', '.note teg qanday bo‘lishidan qatʼi nazar, note klassli barcha elementlarni tanlaydi.'),
 screen('workshop', 'explanation',
  'Практика: меню с активным пунктом\n'
  'Сделайте меню из трёх ссылок. Все ссылки серые через селектор тега `a`. Текущая страница получает класс `active` — она оранжевая и крупнее (`font-size`).\n'
  'Добавьте блок `.card` с абзацем внутри и покрасьте только этот абзац через `.card p`.',
  'Amaliyot: faol bandli menyu\n'
  'Uchta havoladan menyu yarating. Barcha havolalar `a` teg selektori orqali kulrang. Joriy sahifa `active` klassini oladi — u to‘q sariq va kattaroq (`font-size`).\n'
  'Ichida abzats bor `.card` bloki qo‘shing va faqat shu abzatsni `.card p` orqali bo‘yang.'),
 screen('summary', 'summary',
  'Пять селекторов\n'
  '`p` — все теги, `.btn` — класс (точка), `#logo` — id (решётка), `.card p` — внутри блока (пробел), `h1, h2` — группа (запятая).\n'
  'Если правила спорят: тег < класс < id, при равенстве побеждает нижнее. Следующая тема — цвета и фоны.',
  'Beshta selektor\n'
  '`p` — barcha teglar, `.btn` — klass (nuqta), `#logo` — id (panjara), `.card p` — blok ichida (bo‘sh joy), `h1, h2` — guruh (vergul).\n'
  'Qoidalar bahslashsa: teg < klass < id, teng bo‘lsa pastdagisi yutadi. Keyingi mavzu — ranglar va fonlar.'),
])
