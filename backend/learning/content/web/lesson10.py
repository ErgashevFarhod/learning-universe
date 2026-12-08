"""CSS 04 · Fonts and text — rewritten 2026-11-14 in the owner's style (slides css-02: font/text tables).

Owner decision: no rem/em details; px and line-height numbers only.
"""
from .common import lesson, screen, lab, check

ARTICLE = '<h2>Why we read</h2>\n<p>Books help us think. A good book teaches new words and new ideas every day.</p>'
THREE = '<p id="p1">Lorem ipsum dolor sit amet.</p>\n<p id="p2">Lorem ipsum dolor sit amet.</p>\n<p id="p3">Lorem ipsum dolor sit amet.</p>'

LESSON = lesson(10, 'css-typography', 'Шрифты и текст', 'Shriftlar va matn',
 'Поменяем шрифт, размер, жирность и наклон текста, выровняем строки, уберём подчёркивание у ссылок.',
 'Shrift, o‘lcham, qalinlik va matn qiyaligini o‘zgartiramiz, qatorlarni tekislaymiz, havolalar tagidagi chiziqni olib tashlaymiz.',
 'Селекторы и цвета.', 'Selektorlar va ranglar.',
 'Применять font-family, font-size, font-weight, font-style, line-height, text-align и text-decoration.',
 'font-family, font-size, font-weight, font-style, line-height, text-align va text-decoration ni qo‘llash.', [
 screen('intro', 'concept',
  'Свойства шрифта и текста\n'
  'Свойства, которые начинаются с **font-**, меняют **сами буквы**: шрифт, размер, жирность, наклон. Свойства на **text-** меняют **строку**: выравнивание, линии.\n'
  'Запомните: font — буква, text — строка.',
  'Shrift va matn xususiyatlari\n'
  '**font-** bilan boshlanadigan xususiyatlar **harflarning o‘zini** o‘zgartiradi: shrift, o‘lcham, qalinlik, qiyalik. **text-** dagilar **qatorni** o‘zgartiradi: tekislash, chiziqlar.\n'
  'Eslab qoling: font — harf, text — qator.',
  ARTICLE, 'h2 { font-family: Arial, sans-serif; font-size: 28px; }\np { font-size: 18px; line-height: 1.6; text-align: justify; }'),
 screen('family', 'code',
  'font-family — какой шрифт\n'
  '**font-family** (название шрифта) задаётся **списком через запятую**: `Arial, sans-serif`. Если первого шрифта нет на компьютере, браузер берёт следующий.\n'
  'В конце всегда пишите общее семейство: `sans-serif` (без засечек), `serif` (с засечками) или `monospace` (как в коде). Название из нескольких слов — в кавычках: `"Times New Roman"`.',
  'font-family — qaysi shrift\n'
  '**font-family** (shrift nomi) **vergul bilan ro‘yxat** qilib beriladi: `Arial, sans-serif`. Birinchi shrift kompyuterda bo‘lmasa, brauzer keyingisini oladi.\n'
  'Oxirida doim umumiy oilani yozing: `sans-serif` (kertiksiz), `serif` (kertikli) yoki `monospace` (koddagi kabi). Bir necha so‘zli nom — qo‘shtirnoqda: `"Times New Roman"`.',
  '<p class="sans">Sans-serif text</p>\n<p class="serif">Serif text</p>\n<p class="mono">Monospace text</p>',
  'p { font-size: 22px; }\n.sans { font-family: Arial, sans-serif; }\n.serif { font-family: Georgia, serif; }\n.mono { font-family: "Courier New", monospace; }'),
 lab('size',
  'font-size — размер букв\n'
  '**font-size** (размер шрифта) чаще всего пишут в пикселях: `16px` — обычный текст, `24px` и больше — заголовки.\n'
  'Переключайте размер и смотрите, как меняется высота блока. Для основного текста не делайте меньше `16px`.',
  'font-size — harflar o‘lchami\n'
  '**font-size** (shrift o‘lchami) ko‘pincha piksellarda yoziladi: `16px` — oddiy matn, `24px` va undan katta — sarlavhalar.\n'
  'O‘lchamni almashtiring va blok balandligi qanday o‘zgarishini kuzating. Asosiy matnni `16px` dan kichik qilmang.',
  ARTICLE, 'p { line-height: 1.5; }', property='font-size', values=('14px', '16px', '20px', '28px'), selector='p'),
 lab('weight',
  'font-weight — жирность\n'
  '**font-weight** (толщина букв): `normal` — обычный, `bold` — жирный. Можно числом от `100` (тонкий) до `900` (самый жирный); `400` = normal, `700` = bold.\n'
  'Переключайте значения. Не каждый шрифт умеет все толщины — тогда браузер берёт ближайшую.',
  'font-weight — qalinlik\n'
  '**font-weight** (harflar qalinligi): `normal` — oddiy, `bold` — qalin. `100` (ingichka) dan `900` (eng qalin) gacha son bilan ham yozish mumkin; `400` = normal, `700` = bold.\n'
  'Qiymatlarni almashtiring. Har shrift barcha qalinliklarni bilmaydi — unda brauzer eng yaqinini oladi.',
  ARTICLE, 'p { font-size: 20px; }', property='font-weight', values=('normal', 'bold', '300', '900'), selector='p'),
 lab('style',
  'font-style — наклон\n'
  '**font-style** (начертание): `normal` — прямой, `italic` — курсив (наклонный).\n'
  'Курсивом часто оформляют цитаты и подписи. Это то же, что тег `em`/`i` в HTML, только через CSS.',
  'font-style — qiyalik\n'
  '**font-style** (yozilish turi): `normal` — tik, `italic` — kursiv (qiya).\n'
  'Kursiv bilan ko‘pincha iqtiboslar va izohlar bezaladi. Bu HTML dagi `em`/`i` tegi bilan bir xil, faqat CSS orqali.',
  '<p>Learning never exhausts the mind.</p>', 'p { font-size: 22px; }', property='font-style', values=('normal', 'italic'), selector='p'),
 lab('line-height',
  'line-height — расстояние между строками\n'
  '**line-height** (межстрочный интервал) пишут **числом без единиц**: `1.5` значит «полтора размера шрифта». Для чтения хорошо от `1.4` до `1.8`.\n'
  'Переключайте значения на длинном абзаце: при `1` строки слипаются, при `2` текст рассыпается.',
  'line-height — qatorlar orasidagi masofa\n'
  '**line-height** (qatorlararo oraliq) **birliksiz son** bilan yoziladi: `1.5` — «shrift o‘lchamining bir yarimi». O‘qish uchun `1.4` dan `1.8` gacha yaxshi.\n'
  'Uzun abzatsda qiymatlarni almashtiring: `1` da qatorlar yopishadi, `2` da matn sochilib ketadi.',
  '<p>Books help us think. A good book teaches new words and new ideas every day. Read a little every evening and you will see the difference in a month.</p>',
  'p { font-size: 18px; }', property='line-height', values=('1', '1.5', '1.8', '2'), selector='p'),
 lab('align',
  'text-align — выравнивание строк\n'
  '**text-align** (выравнивание): `left` — по левому краю, `center` — по центру, `right` — по правому, `justify` — по ширине (ровные края с обеих сторон).\n'
  'Запомните: text-align двигает **текст внутри блока**, а не сам блок.',
  'text-align — qatorlarni tekislash\n'
  '**text-align** (tekislash): `left` — chap chet bo‘yicha, `center` — markazda, `right` — o‘ng chet bo‘yicha, `justify` — kenglik bo‘yicha (ikki tomonda tekis chetlar).\n'
  'Eslab qoling: text-align blokning o‘zini emas, **blok ichidagi matnni** suradi.',
  '<p>Books help us think. A good book teaches new words and new ideas every day.</p>',
  'p { font-size: 18px; background-color: #f3ebff; }', property='text-align', values=('left', 'center', 'right', 'justify'), selector='p'),
 screen('decoration', 'code',
  'text-decoration — линии у текста\n'
  '**text-decoration** (оформление линией): `underline` — подчёркнутый, `overline` — линия сверху, `line-through` — зачёркнутый, `none` — без линий.\n'
  'Чаще всего нужен `text-decoration: none` — убрать подчёркивание у ссылок в меню. Это пример из вашего слайда с `#p1`, `#p2`, `#p3`.',
  'text-decoration — matn chiziqlari\n'
  '**text-decoration** (chiziq bilan bezash): `underline` — tagiga chizilgan, `overline` — ustida chiziq, `line-through` — ustidan chizilgan, `none` — chiziqsiz.\n'
  'Ko‘pincha `text-decoration: none` kerak — menyudagi havolalar tagidagi chiziqni olib tashlash uchun. Bu slayddagi `#p1`, `#p2`, `#p3` misoli.',
  THREE, 'p { text-align: center; font-size: 20px; }\n#p1 { text-decoration: underline; }\n#p2 { text-decoration: overline; }\n#p3 { text-decoration: line-through; }'),
 screen('links', 'code',
  'Меню без подчёркиваний\n'
  'Соберём всё вместе: ссылки меню без линий (`text-decoration: none`), жирные и цветные.\n'
  'Так оформлено меню почти на каждом сайте.',
  'Tagiga chiziqsiz menyu\n'
  'Hammasini birlashtiramiz: menyu havolalari chiziqsiz (`text-decoration: none`), qalin va rangli.\n'
  'Deyarli har bir saytda menyu shunday bezalgan.',
  '<a href="#">Home</a>\n<a href="#">Courses</a>\n<a href="#">Contact</a>',
  'a {\n  text-decoration: none;\n  font-weight: bold;\n  color: #654296;\n}'),
 check('line-height-check', 'Посчитайте интервал\nУ абзаца `font-size: 20px` и `line-height: 1.5`. Какая высота одной строки в пикселях? Введите число.',
  'Oraliqni hisoblang\nAbzatsda `font-size: 20px` va `line-height: 1.5`. Bitta qator balandligi necha piksel? Sonni kiriting.',
  30, '20 × 1.5 = 30: число в line-height умножается на размер шрифта.', '20 × 1.5 = 30: line-height dagi son shrift o‘lchamiga ko‘paytiriladi.'),
 screen('workshop', 'explanation',
  'Практика: оформите статью\n'
  'Возьмите свою статью из уроков HTML. Задайте `body` шрифт `Arial, sans-serif`, абзацам — `18px` и `line-height: 1.6`, заголовок — по центру.\n'
  'Ссылки сделайте без подчёркивания, а цитату — курсивом.',
  'Amaliyot: maqolani bezang\n'
  'HTML darslaridagi maqolangizni oling. `body` ga `Arial, sans-serif` shriftini, abzatslarga `18px` va `line-height: 1.6` bering, sarlavhani markazga qo‘ying.\n'
  'Havolalarni tagiga chiziqsiz, iqtibosni esa kursiv qiling.'),
 screen('summary', 'summary',
  'Шрифт и текст\n'
  '`font-family`, `font-size`, `font-weight`, `font-style` — буквы. `line-height` — расстояние между строками, `text-align` — выравнивание, `text-decoration` — линии.\n'
  'Следующая тема — размеры, отступы и рамки блоков.',
  'Shrift va matn\n'
  '`font-family`, `font-size`, `font-weight`, `font-style` — harflar. `line-height` — qatorlar orasidagi masofa, `text-align` — tekislash, `text-decoration` — chiziqlar.\n'
  'Keyingi mavzu — bloklarning o‘lchamlari, oraliqlari va ramkalari.'),
])
