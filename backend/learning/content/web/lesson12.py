"""CSS 06 · Display and states — rewritten 2026-11-14 in the owner's style (slides css-03 pseudo-classes, css-05 display).

Owner decision: no float, no overflow; add transform next to hover/transition.
"""
from .common import lesson, screen, lab, check

LESSON = lesson(12, 'css-display', 'Display и состояния: hover, transition, transform', 'Display va holatlar: hover, transition, transform',
 'Разберём, как блоки встают на странице (block, inline, inline-block, none), и оживим кнопки: наведение, фокус, плавность и движение.',
 'Bloklar sahifada qanday joylashishini (block, inline, inline-block, none) ko‘ramiz va tugmalarni jonlantiramiz: olib borish, fokus, silliqlik va harakat.',
 'Размеры, отступы и рамки.', 'O‘lchamlar, oraliqlar va ramkalar.',
 'Применять display: block/inline/inline-block/none, псевдоклассы :hover, :focus, transition и transform: translate/scale/rotate.',
 'display: block/inline/inline-block/none, :hover, :focus psevdoklasslari, transition va transform: translate/scale/rotate ni qo‘llash.', [
 screen('intro', 'concept',
  'Два вида элементов\n'
  '**Блочные** (`div`, `p`, `h1`) занимают всю строку и встают друг под другом. **Строчные** (`span`, `a`, `strong`) стоят в строке рядом с текстом, как слова.\n'
  'Свойство **display** (способ показа) меняет это поведение. Запомните: блок — кирпич на всю ширину, строчный — слово в предложении.',
  'Ikki turdagi elementlar\n'
  '**Blokli** (`div`, `p`, `h1`) butun qatorni egallaydi va bir-birining ostida turadi. **Satr ichidagi** (`span`, `a`, `strong`) matn yonida, so‘zlar kabi qatorda turadi.\n'
  '**display** xususiyati (ko‘rsatish usuli) bu xatti-harakatni o‘zgartiradi. Eslab qoling: blok — butun kenglikdagi g‘isht, satr ichidagi — gapdagi so‘z.',
  '<div class="box">div</div>\n<div class="box">div</div>\n<p>Text with <span class="word">span</span> and <a href="#">a link</a> inside.</p>',
  '.box { background-color: #e8dbff; margin-bottom: 6px; padding: 6px; }\n.word { background-color: #ffd4ab; }'),
 lab('display',
  'display: block, inline, inline-block\n'
  '**block** — на всю ширину, с новой строки. **inline** — в строку, но ширину и высоту задать **нельзя**. **inline-block** — в строку, и ширину, высоту, padding задать **можно**.\n'
  'Переключайте значения у трёх пунктов меню. Для кнопок меню в ряд обычно берут inline-block (или flex — в следующем уроке).',
  'display: block, inline, inline-block\n'
  '**block** — butun kenglikda, yangi qatordan. **inline** — qatorda, lekin kenglik va balandlik berib **bo‘lmaydi**. **inline-block** — qatorda va kenglik, balandlik, padding berish **mumkin**.\n'
  'Menyuning uch bandida qiymatlarni almashtiring. Qatordagi menyu tugmalari uchun odatda inline-block olinadi (yoki flex — keyingi darsda).',
  '<a class="item">Home</a>\n<a class="item">Shop</a>\n<a class="item">Blog</a>',
  '.item { width: 90px; padding: 10px; margin: 4px; background-color: #e8dbff; text-align: center; }', property='display', values=('inline', 'inline-block', 'block'), selector='.item'),
 screen('none', 'comparison',
  'display: none — спрятать\n'
  '**display: none** полностью убирает элемент: его не видно, и **место он не занимает** — соседи сдвигаются (вариант B). У `opacity: 0` элемент невидим, но место остаётся (вариант A).\n'
  'display: none используют, чтобы прятать меню на телефоне или подсказку до наведения.',
  'display: none — yashirish\n'
  '**display: none** elementni butunlay olib tashlaydi: u ko‘rinmaydi va **joy egallamaydi** — qo‘shnilar suriladi (B varianti). `opacity: 0` da element ko‘rinmaydi, lekin joyi qoladi (A varianti).\n'
  'display: none telefonda menyuni yoki olib borishgacha maslahatni yashirish uchun ishlatiladi.',
  '<p>One</p>\n<p class="hide">Two</p>\n<p>Three</p>', 'p { background-color: #e8dbff; padding: 6px; }\n.hide { opacity: 0; }',
  other_html='<p>One</p>\n<p class="hide">Two</p>\n<p>Three</p>', other_css='p { background-color: #e8dbff; padding: 6px; }\n.hide { display: none; }'),
 screen('hover', 'code',
  ':hover — при наведении мыши\n'
  '**Псевдокласс** (состояние элемента) пишется через двоеточие **без пробела**: `a:hover`. **:hover** срабатывает, пока курсор над элементом.\n'
  'Наведите на ссылку и на кнопку в результате. Это пример из вашего слайда: ссылка становится красной.',
  ':hover — sichqoncha olib borilganda\n'
  '**Psevdoklass** (element holati) ikki nuqta bilan **bo‘sh joysiz** yoziladi: `a:hover`. **:hover** kursor element ustida turganda ishlaydi.\n'
  'Natijadagi havola va tugmaga sichqonchani olib boring. Bu slayddagi misol: havola qizil bo‘ladi.',
  '<p>Hover <a href="#">this link</a> and the button.</p>\n<button class="btn">Buy now</button>',
  'a { color: blue; }\na:hover { color: red; }\n.btn { background-color: #654296; color: white; border: 0; padding: 10px 20px; }\n.btn:hover { background-color: #e07a2e; }'),
 screen('focus', 'code',
  ':focus — поле, в котором мигает курсор\n'
  '**:focus** срабатывает, когда в поле кликнули или пришли клавишей Tab. Особенно полезно для форм: видно, куда сейчас печатаем.\n'
  'Кликните в поле в результате.',
  ':focus — kursor miltillayotgan maydon\n'
  '**:focus** maydon bosilganda yoki Tab tugmasi bilan kelinganda ishlaydi. Ayniqsa formalar uchun foydali: hozir qayerga yozayotganimiz ko‘rinadi.\n'
  'Natijadagi maydonni bosing.',
  '<input class="field" placeholder="Your name">',
  '.field { border: 2px solid gray; padding: 8px; }\n.field:focus { border-color: #654296; background-color: lightyellow; outline: none; }'),
 screen('transition', 'comparison',
  'transition — плавно, а не рывком\n'
  '**transition** (переход) задаёт, **за сколько секунд** меняется стиль: `transition: 0.3s`. Пишется у самого элемента, а не в `:hover`.\n'
  'Наведите на обе кнопки: A меняет цвет рывком, B — плавно. Запомните: 0.2–0.4s — комфортно, дольше — уже медленно.',
  'transition — keskin emas, silliq\n'
  '**transition** (o‘tish) uslub **necha soniyada** o‘zgarishini beradi: `transition: 0.3s`. `:hover` da emas, elementning o‘zida yoziladi.\n'
  'Ikkala tugmaga olib boring: A rangni keskin, B esa silliq almashtiradi. Eslab qoling: 0.2–0.4s — qulay, undan uzoq — sekin.',
  '<button class="btn">Without transition</button>', '.btn { background-color: #654296; color: white; border: 0; padding: 12px 20px; }\n.btn:hover { background-color: #e07a2e; }',
  other_html='<button class="btn">With transition</button>', other_css='.btn { background-color: #654296; color: white; border: 0; padding: 12px 20px; transition: 0.3s; }\n.btn:hover { background-color: #e07a2e; }'),
 lab('transform',
  'transform — сдвиг, размер, поворот\n'
  '**transform** (преобразование) двигает элемент, не трогая соседей: `translateY(-6px)` — поднять на 6px, `scale(1.1)` — увеличить на 10%, `rotate(10deg)` — повернуть.\n'
  'Переключайте значения. Вместе с `:hover` и `transition` получается «живая» карточка — следующий экран.',
  'transform — siljitish, o‘lcham, burish\n'
  '**transform** (o‘zgartirish) elementni qo‘shnilarga tegmasdan suradi: `translateY(-6px)` — 6px yuqoriga ko‘tarish, `scale(1.1)` — 10% kattalashtirish, `rotate(10deg)` — burish.\n'
  'Qiymatlarni almashtiring. `:hover` va `transition` bilan birga «jonli» karta chiqadi — keyingi ekran.',
  '<div class="card">Card</div>', 'body { padding: 30px; }\n.card { width: 140px; padding: 20px; background-color: #e8dbff; border-radius: 10px; text-align: center; }',
  property='transform', values=('none', 'translateY(-6px)', 'scale(1.1)', 'rotate(10deg)'), selector='.card'),
 screen('lift', 'code',
  'Карточка, которая приподнимается\n'
  'Соберём всё: у карточки `transition: 0.3s`, а при `:hover` — `transform: translateY(-6px)` и тень. Наведите на карточку.\n'
  'Так оформлены карточки товаров почти на каждом сайте.',
  'Ko‘tariladigan karta\n'
  'Hammasini yig‘amiz: kartada `transition: 0.3s`, `:hover` da esa — `transform: translateY(-6px)` va soya. Kartaga olib boring.\n'
  'Deyarli har bir saytda mahsulot kartalari shunday bezalgan.',
  '<div class="card">\n  <h3>Green tea</h3>\n  <p>5$</p>\n</div>',
  'body { padding: 30px; }\n.card {\n  width: 180px;\n  padding: 20px;\n  background-color: white;\n  border-radius: 12px;\n  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.1);\n  transition: 0.3s;\n}\n.card:hover {\n  transform: translateY(-6px);\n  box-shadow: 0 10px 20px rgba(0, 0, 0, 0.2);\n}'),
 check('hidden', 'Сколько видно?\nНа странице 4 абзаца. Одному дали `display: none`, другому — `opacity: 0`. Сколько абзацев **занимают место** на странице? Введите число.',
  'Nechtasi joy egallaydi?\nSahifada 4 ta abzats bor. Biriga `display: none`, boshqasiga `opacity: 0` berildi. Nechta abzats sahifada **joy egallaydi**? Sonni kiriting.',
  3, 'display: none убирает и место, opacity: 0 — только видимость.', 'display: none joyni ham olib tashlaydi, opacity: 0 — faqat ko‘rinishni.'),
 screen('workshop', 'explanation',
  'Практика: живое меню\n'
  'Сделайте меню из трёх ссылок с `display: inline-block` и `padding`. При наведении фон меняется плавно (`transition: 0.3s`).\n'
  'Добавьте кнопку, которая при `:hover` увеличивается через `transform: scale(1.05)`, и поле ввода с подсветкой в `:focus`.',
  'Amaliyot: jonli menyu\n'
  '`display: inline-block` va `padding` bilan uch havolali menyu yarating. Olib borilganda fon silliq o‘zgaradi (`transition: 0.3s`).\n'
  '`:hover` da `transform: scale(1.05)` orqali kattalashadigan tugma va `:focus` da yonadigan kiritish maydonini qo‘shing.'),
 screen('summary', 'summary',
  'Display и состояния\n'
  '`display`: `block`, `inline`, `inline-block`, `none`. Состояния: `:hover` (навели), `:focus` (в поле). `transition` — плавность, `transform` — сдвиг, размер, поворот.\n'
  'Следующая тема — Flexbox: блоки в ряд, по центру и с промежутками.',
  'Display va holatlar\n'
  '`display`: `block`, `inline`, `inline-block`, `none`. Holatlar: `:hover` (olib borildi), `:focus` (maydonda). `transition` — silliqlik, `transform` — siljitish, o‘lcham, burish.\n'
  'Keyingi mavzu — Flexbox: qatordagi, markazdagi va oraliqli bloklar.'),
])
