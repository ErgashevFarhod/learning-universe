"""CSS 05 · Sizes, spacing, borders — rewritten 2026-11-14 in the owner's style (slides css-03, css-04).

Adds margin: 0 auto, one-side borders and box-shadow (owner request).
"""
from .common import lesson, screen, lab, check

CARD = '<div class="card">Course card</div>'
BASE = '.card { background-color: #e8dbff; color: #25324a; border: 4px solid #654296; }'

LESSON = lesson(11, 'css-box-model', 'Размеры, отступы и рамки', 'O‘lchamlar, oraliqlar va ramkalar',
 'Зададим блоку ширину и высоту, внутренний и внешний отступ, рамку, скругление и тень, поставим блок по центру.',
 'Blokka kenglik va balandlik, ichki va tashqi oraliq, ramka, yumaloqlash va soya beramiz, blokni markazga qo‘yamiz.',
 'Селекторы, цвета, шрифты.', 'Selektorlar, ranglar, shriftlar.',
 'Применять width, height, max-width, padding, margin, margin: 0 auto, border и border-top/…, border-radius, box-shadow, box-sizing: border-box.',
 'width, height, max-width, padding, margin, margin: 0 auto, border va border-top/…, border-radius, box-shadow, box-sizing: border-box ni qo‘llash.', [
 screen('layers', 'concept',
  'Из чего состоит блок\n'
  'У каждого блока четыре слоя, как у коробки: **content** (содержимое), **padding** (внутренний отступ — поролон внутри коробки), **border** (рамка — стенки коробки) и **margin** (внешний отступ — расстояние до соседних коробок).\n'
  'Запомните: padding — внутри рамки, margin — снаружи.',
  'Blok nimalardan iborat\n'
  'Har bir blokda quti kabi to‘rt qatlam bor: **content** (mazmun), **padding** (ichki oraliq — quti ichidagi yumshoq qatlam), **border** (ramka — quti devorlari) va **margin** (tashqi oraliq — qo‘shni qutilargacha masofa).\n'
  'Eslab qoling: padding — ramka ichida, margin — tashqarida.',
  '<div class="card">One</div>\n<div class="card">Two</div>', '.card { padding: 20px; margin: 16px; border: 4px solid #654296; background-color: #e8dbff; }'),
 screen('size', 'code',
  'width и height — ширина и высота\n'
  '**width** (ширина) и **height** (высота) задают размер блока: в пикселях `200px` или в процентах `50%` от родителя.\n'
  'Высоту блокам с текстом лучше **не задавать**: если текста станет больше, он вылезет за край. Пусть высота считается сама (`height: auto` — так по умолчанию).',
  'width va height — kenglik va balandlik\n'
  '**width** (kenglik) va **height** (balandlik) blok o‘lchamini beradi: piksellarda `200px` yoki ota-blokdan foizda `50%`.\n'
  'Matnli bloklarga balandlik **bermagan** maʼqul: matn ko‘paysa, chetdan chiqib ketadi. Balandlik o‘zi hisoblansin (`height: auto` — sukut bo‘yicha shunday).',
  '<div class="a">width: 200px</div>\n<div class="b">width: 50%</div>', '.a, .b { background-color: #e8dbff; padding: 8px; margin-bottom: 8px; }\n.a { width: 200px; }\n.b { width: 50%; }'),
 lab('padding',
  'padding — внутренний отступ\n'
  '**padding** (поля внутри) отодвигает текст от рамки. Фон закрашивает и padding.\n'
  'Переключайте значения: текст отходит от рамки, а сама коробка становится больше.',
  'padding — ichki oraliq\n'
  '**padding** (ichki chegara) matnni ramkadan uzoqlashtiradi. Fon paddingni ham bo‘yaydi.\n'
  'Qiymatlarni almashtiring: matn ramkadan uzoqlashadi, quti esa kattalashadi.',
  CARD, BASE, property='padding', values=('0px', '12px', '24px', '40px'), selector='.card'),
 lab('margin',
  'margin — внешний отступ\n'
  '**margin** (поля снаружи) отодвигает блок от соседей и краёв. Margin всегда **прозрачный** — фон его не закрашивает.\n'
  'Переключайте значения и смотрите на расстояние между двумя карточками.',
  'margin — tashqi oraliq\n'
  '**margin** (tashqi chegara) blokni qo‘shnilardan va chetlardan uzoqlashtiradi. Margin doim **shaffof** — fon uni bo‘yamaydi.\n'
  'Qiymatlarni almashtiring va ikki karta orasidagi masofaga qarang.',
  '<div class="card">One</div>\n<div class="card">Two</div>', BASE + '\n.card { padding: 12px; }', property='margin', values=('0px', '8px', '24px'), selector='.card'),
 screen('shorthand', 'code',
  'Короткая запись: 1, 2, 3 или 4 значения\n'
  '`padding: 10px` — со всех сторон одинаково. `padding: 10px 20px` — сверху/снизу 10, слева/справа 20. `padding: 5px 10px 15px 20px` — по часовой стрелке: **верх, право, низ, лево**.\n'
  'Запомните: по часовой стрелке, начиная с 12 часов. Для margin всё так же. Можно и отдельно: `padding-top`, `margin-left` и т.д.',
  'Qisqa yozuv: 1, 2, 3 yoki 4 qiymat\n'
  '`padding: 10px` — hamma tomondan bir xil. `padding: 10px 20px` — tepa/past 10, chap/o‘ng 20. `padding: 5px 10px 15px 20px` — soat mili bo‘yicha: **tepa, o‘ng, past, chap**.\n'
  'Eslab qoling: soat mili bo‘yicha, soat 12 dan boshlab. margin uchun ham xuddi shunday. Alohida ham mumkin: `padding-top`, `margin-left` va h.k.',
  '<div class="one">padding: 10px</div>\n<div class="two">padding: 10px 40px</div>\n<div class="four">padding: 5px 10px 30px 60px</div>',
  'div { background-color: #e8dbff; border: 2px solid #654296; margin-bottom: 8px; }\n.one { padding: 10px; }\n.two { padding: 10px 40px; }\n.four { padding: 5px 10px 30px 60px; }'),
 screen('center', 'code',
  'margin: 0 auto — блок по центру\n'
  'Чтобы поставить блок **по центру страницы**, дайте ему ширину (`max-width` или `width`) и `margin: 0 auto`. `auto` сам делит свободное место слева и справа поровну.\n'
  '**max-width** (не шире чем) лучше, чем width: на узком экране блок станет уже, а не вылезет за край. Так делают контейнер почти у каждого сайта.',
  'margin: 0 auto — blok markazda\n'
  'Blokni **sahifa markaziga** qo‘yish uchun unga kenglik (`max-width` yoki `width`) va `margin: 0 auto` bering. `auto` chap va o‘ngdagi bo‘sh joyni o‘zi teng bo‘ladi.\n'
  '**max-width** (bundan keng emas) width dan yaxshiroq: tor ekranda blok chetdan chiqmaydi, toraya qoladi. Deyarli har bir saytda konteyner shunday qilinadi.',
  '<div class="page">\n  <h2>About us</h2>\n  <p>We teach web development.</p>\n</div>',
  '.page {\n  max-width: 320px;\n  margin: 0 auto;\n  padding: 20px;\n  background-color: #f3ebff;\n}'),
 screen('border', 'code',
  'border — рамка\n'
  '**border** пишется тремя словами в любом порядке: **толщина**, **стиль**, **цвет** — `border: 2px solid #654296`. Стили: `solid` (сплошная), `dashed` (штрихи), `dotted` (точки).\n'
  'Рамку можно поставить **с одной стороны**: `border-top`, `border-right`, `border-bottom`, `border-left`. Например, полоса слева у цитаты.',
  'border — ramka\n'
  '**border** istalgan tartibda uch so‘z bilan yoziladi: **qalinlik**, **uslub**, **rang** — `border: 2px solid #654296`. Uslublar: `solid` (yaxlit), `dashed` (shtrixlar), `dotted` (nuqtalar).\n'
  'Ramkani **bitta tomonga** qo‘yish mumkin: `border-top`, `border-right`, `border-bottom`, `border-left`. Masalan, iqtibosdagi chap chiziq.',
  '<p class="solid">solid</p>\n<p class="dashed">dashed</p>\n<p class="dotted">dotted</p>\n<p class="quote">border-left: a quote</p>',
  'p { padding: 8px; }\n.solid { border: 2px solid #654296; }\n.dashed { border: 2px dashed #654296; }\n.dotted { border: 2px dotted #654296; }\n.quote { border-left: 4px solid #e07a2e; background-color: #fff2d5; }'),
 lab('radius',
  'border-radius — скругление углов\n'
  '**border-radius** (радиус угла) скругляет углы: `8px` — чуть-чуть, `20px` — сильно. `50%` у квадрата делает **круг** — так делают круглые аватарки.\n'
  'Переключайте значения.',
  'border-radius — burchaklarni yumaloqlash\n'
  '**border-radius** (burchak radiusi) burchaklarni yumaloqlaydi: `8px` — ozgina, `20px` — kuchli. Kvadratda `50%` **doira** qiladi — dumaloq avatarlar shunday qilinadi.\n'
  'Qiymatlarni almashtiring.',
  '<div class="card">Avatar</div>', '.card { width: 120px; height: 120px; background-color: #e8dbff; border: 4px solid #654296; text-align: center; }',
  property='border-radius', values=('0px', '8px', '24px', '50%'), selector='.card'),
 lab('shadow',
  'box-shadow — тень\n'
  '**box-shadow** (тень блока) пишется так: `сдвиг-x сдвиг-y размытие цвет` — `0 4px 12px rgba(0, 0, 0, 0.2)`. Положительный x — тень вправо, положительный y — вниз.\n'
  'Мягкая тень с прозрачным `rgba` выглядит лучше, чем чёрная. Переключайте варианты.',
  'box-shadow — soya\n'
  '**box-shadow** (blok soyasi) shunday yoziladi: `siljish-x siljish-y xiralik rang` — `0 4px 12px rgba(0, 0, 0, 0.2)`. Musbat x — soya o‘ngga, musbat y — pastga.\n'
  'Shaffof `rgba` li yumshoq soya qoradan chiroyliroq ko‘rinadi. Variantlarni almashtiring.',
  '<div class="card">Green tea · 5$</div>', 'body { padding: 20px; }\n.card { width: 200px; padding: 20px; background-color: white; border-radius: 10px; }',
  property='box-shadow', values=('none', '0 2px 4px rgba(0, 0, 0, 0.2)', '0 4px 12px rgba(0, 0, 0, 0.2)', '8px 8px 0 #654296'), selector='.card'),
 screen('sizing', 'comparison',
  'box-sizing: border-box — честная ширина\n'
  'По умолчанию `width: 200px` — это ширина **только содержимого**: padding и рамка добавляются сверху, и блок получается шире (вариант A). С `box-sizing: border-box` ширина 200px — это **вся коробка** вместе с padding и рамкой (вариант B).\n'
  'Запомните: в начале своего style.css пишите `* { box-sizing: border-box; }` — так считать размеры намного проще.',
  'box-sizing: border-box — halol kenglik\n'
  'Sukut bo‘yicha `width: 200px` — **faqat mazmun** kengligi: padding va ramka ustiga qo‘shiladi va blok kengroq bo‘ladi (A varianti). `box-sizing: border-box` bilan 200px — padding va ramka bilan **butun quti** (B varianti).\n'
  'Eslab qoling: style.css boshida `* { box-sizing: border-box; }` yozing — o‘lchamlarni hisoblash ancha oson bo‘ladi.',
  CARD, BASE + '\n.card { width: 200px; padding: 20px; }',
  other_html=CARD, other_css=BASE + '\n.card { width: 200px; padding: 20px; box-sizing: border-box; }'),
 check('outer', 'Посчитайте ширину\nУ блока `width: 200px`, `padding: 10px`, `border: 5px solid` и **без** border-box. Какая полная ширина в пикселях? Введите число.',
  'Kenglikni hisoblang\nBlokda `width: 200px`, `padding: 10px`, `border: 5px solid` va border-box **yo‘q**. To‘liq kenglik necha piksel? Sonni kiriting.',
  230, '200 + 10 + 10 + 5 + 5 = 230: padding и рамка есть с двух сторон.', '200 + 10 + 10 + 5 + 5 = 230: padding va ramka ikki tomonda bor.'),
 screen('workshop', 'explanation',
  'Практика: карточка товара\n'
  'Сделайте карточку: `max-width: 260px`, по центру через `margin: 0 auto`, `padding: 20px`, рамка `1px solid`, скругление `12px` и мягкая тень.\n'
  'Внутри — круглая картинка `100px` на `100px` с `border-radius: 50%`. Не забудьте `* { box-sizing: border-box; }`.',
  'Amaliyot: mahsulot kartasi\n'
  'Karta yarating: `max-width: 260px`, `margin: 0 auto` orqali markazda, `padding: 20px`, `1px solid` ramka, `12px` yumaloqlash va yumshoq soya.\n'
  'Ichida — `border-radius: 50%` bilan `100px` ga `100px` dumaloq rasm. `* { box-sizing: border-box; }` ni unutmang.'),
 screen('summary', 'summary',
  'Размеры, отступы и рамки\n'
  '`width`/`max-width`/`height` — размер, `padding` — внутри, `margin` — снаружи, `margin: 0 auto` — по центру. `border` — рамка (и с одной стороны), `border-radius` — скругление, `box-shadow` — тень, `box-sizing: border-box` — честная ширина.\n'
  'Следующая тема — display и состояния: hover, transition, transform.',
  'O‘lchamlar, oraliqlar va ramkalar\n'
  '`width`/`max-width`/`height` — o‘lcham, `padding` — ichkarida, `margin` — tashqarida, `margin: 0 auto` — markazda. `border` — ramka (bitta tomonda ham), `border-radius` — yumaloqlash, `box-shadow` — soya, `box-sizing: border-box` — halol kenglik.\n'
  'Keyingi mavzu — display va holatlar: hover, transition, transform.'),
])
