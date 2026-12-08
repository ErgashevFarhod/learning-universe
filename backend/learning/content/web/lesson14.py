"""CSS 08 · Position (+ one Grid intro screen) — rewritten 2026-11-14 in the owner's style.

Owner decision: relative/absolute only (no sticky/fixed/z-index); Grid as a single
"good to know" screen.
"""
from .common import lesson, screen, check

CARD = '<div class="card">\n  <span class="badge">NEW</span>\n  <h3>CSS course</h3>\n  <p>12 lessons</p>\n</div>'
CARD_CSS = '.card { width: 220px; padding: 24px; background-color: #f3ebff; border-radius: 10px; }\n.badge { background-color: #e07a2e; color: white; padding: 2px 8px; border-radius: 6px; }'

LESSON = lesson(14, 'css-position', 'Position: значок в углу и основы Grid', 'Position: burchakdagi belgi va Grid asoslari',
 'Научимся ставить маленький элемент в нужное место блока — значок «NEW», крестик, подпись на картинке — и коротко познакомимся с Grid.',
 'Kichik elementni blokning kerakli joyiga qo‘yishni o‘rganamiz — «NEW» belgisi, xoch, rasmdagi yozuv — va Grid bilan qisqacha tanishamiz.',
 'Flexbox, отступы, рамки.', 'Flexbox, oraliqlar, ramkalar.',
 'Применять position: relative у родителя и position: absolute с top/right/bottom/left у ребёнка; узнавать grid-template-columns.',
 'Ota-blokda position: relative va bolada top/right/bottom/left bilan position: absolute qo‘llash; grid-template-columns ni tanish.', [
 screen('intro', 'concept',
  'Зачем нужен position\n'
  'Flex раскладывает блоки по порядку. А иногда маленький элемент нужно поставить **в точное место** поверх блока: значок «NEW» в углу карточки, крестик в окне, число на иконке корзины.\n'
  'Для этого есть **position**. Запомните: flex — для общей раскладки, position — для маленьких деталей.',
  'position nima uchun kerak\n'
  'Flex bloklarni tartib bilan joylaydi. Lekin ba’zan kichik elementni blok ustida **aniq joyga** qo‘yish kerak: karta burchagidagi «NEW» belgisi, oynadagi xoch, savatcha belgisidagi son.\n'
  'Buning uchun **position** bor. Eslab qoling: flex — umumiy joylashuv uchun, position — kichik detallar uchun.',
  CARD, CARD_CSS + '\n.card { position: relative; }\n.badge { position: absolute; top: 10px; right: 10px; }'),
 screen('relative-absolute', 'comparison',
  'relative у родителя, absolute у ребёнка\n'
  '**position: absolute** (абсолютно) вынимает элемент из потока и ставит его по координатам **top / right / bottom / left**. Отсчёт идёт от ближайшего родителя с **position: relative**.\n'
  'В варианте A у карточки нет relative — значок улетел в угол **всей страницы**. В варианте B у карточки `position: relative` — значок в углу **карточки**. Запомните пару: родителю relative, ребёнку absolute.',
  'Ota-blokka relative, bolaga absolute\n'
  '**position: absolute** (mutlaq) elementni oqimdan chiqaradi va uni **top / right / bottom / left** koordinatalari bo‘yicha qo‘yadi. Hisob **position: relative** li eng yaqin ota-blokdan boshlanadi.\n'
  'A variantida kartada relative yo‘q — belgi **butun sahifa** burchagiga uchib ketdi. B variantida kartada `position: relative` — belgi **karta** burchagida. Juftlikni eslab qoling: ota-blokka relative, bolaga absolute.',
  CARD, 'body { padding: 30px; }\n' + CARD_CSS + '\n.badge { position: absolute; top: 10px; right: 10px; }',
  other_html=CARD, other_css='body { padding: 30px; }\n' + CARD_CSS + '\n.card { position: relative; }\n.badge { position: absolute; top: 10px; right: 10px; }'),
 screen('corners', 'code',
  'Координаты: top, right, bottom, left\n'
  '`top: 10px` — 10 пикселей от **верхнего** края родителя, `right: 10px` — от **правого**, `bottom` — от нижнего, `left` — от левого. Обычно пишут два: один по вертикали, один по горизонтали.\n'
  'Здесь четыре значка в четырёх углах одной карточки — сравните их координаты в CSS.',
  'Koordinatalar: top, right, bottom, left\n'
  '`top: 10px` — ota-blokning **yuqori** chetidan 10 piksel, `right: 10px` — **o‘ng** chetidan, `bottom` — pastki chetidan, `left` — chap chetidan. Odatda ikkitasi yoziladi: bittasi vertikal, bittasi gorizontal.\n'
  'Bu yerda bitta kartaning to‘rt burchagida to‘rtta belgi — ularning CSS dagi koordinatalarini solishtiring.',
  '<div class="card">\n  <span class="tl">top left</span>\n  <span class="tr">top right</span>\n  <span class="bl">bottom left</span>\n  <span class="br">bottom right</span>\n</div>',
  '.card { position: relative; height: 160px; background-color: #f3ebff; }\nspan { position: absolute; background-color: #e07a2e; color: white; padding: 2px 6px; font-size: 12px; }\n.tl { top: 10px; left: 10px; }\n.tr { top: 10px; right: 10px; }\n.bl { bottom: 10px; left: 10px; }\n.br { bottom: 10px; right: 10px; }'),
 screen('close', 'code',
  'Крестик в окне\n'
  'Окно `.modal` — `position: relative`. Кнопка-крестик `.close` — `position: absolute; top: 8px; right: 8px`.\n'
  'Текст окна при этом стоит как обычно: absolute-элемент **не толкает** соседей.',
  'Oynadagi xoch\n'
  '`.modal` oynasi — `position: relative`. `.close` xoch tugmasi — `position: absolute; top: 8px; right: 8px`.\n'
  'Oyna matni odatdagidek turadi: absolute element qo‘shnilarni **surmaydi**.',
  '<div class="modal">\n  <button class="close">X</button>\n  <p>Your order is ready.</p>\n</div>',
  '.modal {\n  position: relative;\n  width: 260px;\n  padding: 24px;\n  border: 1px solid #c7bed6;\n}\n.close {\n  position: absolute;\n  top: 8px;\n  right: 8px;\n}'),
 screen('caption', 'code',
  'Подпись поверх картинки\n'
  'Подпись `.caption` прижата к **низу** картинки: `bottom: 0`, а `left: 0; right: 0` растягивают её на всю ширину. Полупрозрачный фон `rgba` оставляет картинку видной.\n'
  'Так делают подписи в галереях и на баннерах.',
  'Rasm ustidagi yozuv\n'
  '`.caption` yozuvi rasmning **pastiga** taqalgan: `bottom: 0`, `left: 0; right: 0` esa uni butun kenglikka cho‘zadi. Yarim shaffof `rgba` fon rasmni ko‘rinadigan qoldiradi.\n'
  'Galereya va bannerlardagi yozuvlar shunday qilinadi.',
  '<div class="photo">\n  <img src="images/course.svg" alt="Planet" width="240">\n  <p class="caption">Our planet</p>\n</div>',
  '.photo { position: relative; width: 240px; }\n.caption {\n  position: absolute;\n  bottom: 0;\n  left: 0;\n  right: 0;\n  margin: 0;\n  padding: 6px;\n  background-color: rgba(0, 0, 0, 0.6);\n  color: white;\n}'),
 screen('cart', 'code',
  'Число на иконке корзины\n'
  'Отрицательные координаты выносят элемент **за край** родителя: `top: -8px; right: -8px`. Кружок из `width`, `height` и `border-radius: 50%`.\n'
  'Такой счётчик есть почти в каждом интернет-магазине — пригодится в Django-проекте.',
  'Savatcha belgisidagi son\n'
  'Manfiy koordinatalar elementni ota-blok **chetidan tashqariga** chiqaradi: `top: -8px; right: -8px`. Doiracha `width`, `height` va `border-radius: 50%` dan.\n'
  'Bunday hisoblagich deyarli har bir internet-do‘konda bor — Django loyihasida kerak bo‘ladi.',
  '<button class="cart">\n  Cart\n  <span class="count">3</span>\n</button>',
  'body { padding: 20px; }\n.cart { position: relative; padding: 10px 20px; }\n.count {\n  position: absolute;\n  top: -8px;\n  right: -8px;\n  width: 20px;\n  height: 20px;\n  border-radius: 50%;\n  background-color: red;\n  color: white;\n  font-size: 12px;\n}'),
 screen('grid', 'code',
  'Для знакомства: Grid\n'
  '**Grid** (сетка) делит блок на колонки: `display: grid` и `grid-template-columns: 1fr 1fr 1fr` — три одинаковые колонки (`1fr` — «одна доля»). Похоже на колонки Bootstrap.\n'
  'Всё это можно сделать и через flex + wrap + gap, поэтому мы используем flex. Grid просто полезно узнавать, если встретите его в чужом коде.',
  'Tanishish uchun: Grid\n'
  '**Grid** (to‘r) blokni ustunlarga bo‘ladi: `display: grid` va `grid-template-columns: 1fr 1fr 1fr` — uchta bir xil ustun (`1fr` — «bitta ulush»). Bootstrap ustunlariga o‘xshaydi.\n'
  'Bularning hammasini flex + wrap + gap orqali ham qilish mumkin, shuning uchun biz flex ishlatamiz. Grid ni boshqalarning kodida uchratsangiz, tanib olish foydali.',
  '<div class="grid">\n  <div>HTML</div>\n  <div>CSS</div>\n  <div>Python</div>\n  <div>OOP</div>\n  <div>Django</div>\n  <div>Git</div>\n</div>',
  '.grid {\n  display: grid;\n  grid-template-columns: 1fr 1fr 1fr;\n  gap: 10px;\n}\n.grid div { padding: 16px; background-color: #f3ebff; }'),
 check('parent', 'Кому relative?\nЗначок `.badge` (absolute) лежит внутри `.card`, а `.card` — внутри `body`. Значок должен стоять в углу карточки. Сколько элементов должны получить `position: relative`? Введите число.',
  'Kimga relative?\n`.badge` belgisi (absolute) `.card` ichida, `.card` esa `body` ichida. Belgi karta burchagida turishi kerak. Nechta element `position: relative` olishi kerak? Sonni kiriting.',
  1, 'Только карточке: отсчёт идёт от ближайшего родителя с relative.', 'Faqat kartaga: hisob relative li eng yaqin ota-blokdan boshlanadi.'),
 screen('workshop', 'explanation',
  'Практика: карточка товара со значками\n'
  'Сделайте карточку товара с картинкой. В левом верхнем углу — значок `-20%`, в правом верхнем — сердечко ♥. Внизу картинки — полупрозрачная подпись с названием.\n'
  'Не забудьте: карточке `position: relative`, всем значкам — `position: absolute`.',
  'Amaliyot: belgili mahsulot kartasi\n'
  'Rasmli mahsulot kartasini yarating. Chap yuqori burchakda — `-20%` belgisi, o‘ng yuqorida — yurakcha ♥. Rasm pastida — nomli yarim shaffof yozuv.\n'
  'Unutmang: kartaga `position: relative`, barcha belgilarga — `position: absolute`.'),
 screen('summary', 'summary',
  'Position и Grid\n'
  'Родителю `position: relative`, ребёнку `position: absolute` и координаты `top`, `right`, `bottom`, `left` (можно отрицательные). Absolute не толкает соседей.\n'
  'Grid — `display: grid` и `grid-template-columns`, для знакомства. Следующая тема — адаптивность: сайт на телефоне.',
  'Position va Grid\n'
  'Ota-blokka `position: relative`, bolaga `position: absolute` va `top`, `right`, `bottom`, `left` koordinatalari (manfiy ham mumkin). Absolute qo‘shnilarni surmaydi.\n'
  'Grid — `display: grid` va `grid-template-columns`, tanishish uchun. Keyingi mavzu — moslashuvchanlik: telefondagi sayt.'),
])
