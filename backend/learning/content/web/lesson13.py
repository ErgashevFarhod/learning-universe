"""CSS 07 · Flexbox — rewritten 2026-11-14 in the owner's style (slides css-05: display: flex, direction, wrap, justify/align).

Replaces the old CSS dict from web_lessons.py in the registry; the interactive
flexbox lab is kept.
"""
from .common import lesson, screen, check

CARDS = '<div class="cards">\n  <div class="card">HTML</div>\n  <div class="card">CSS</div>\n  <div class="card">Python</div>\n</div>'
BASE = '.cards { height: 160px; border: 2px dashed #7960a8; padding: 12px; }\n.card { background-color: #e8dbff; padding: 16px; border: 1px solid #654296; }'
FLEX = BASE + '\n.cards { display: flex; gap: 12px; }'
SIX = '<div class="cards">\n  <div class="card">Tea</div>\n  <div class="card">Coffee</div>\n  <div class="card">Juice</div>\n  <div class="card">Water</div>\n  <div class="card">Milk</div>\n  <div class="card">Cocoa</div>\n</div>'

LESSON = lesson(13, 'css-flexbox', 'Flexbox: блоки в ряд', 'Flexbox: qatordagi bloklar',
 'Поставим блоки в ряд, разнесём их по краям и по центру, добавим промежутки и перенос — это основа почти любой вёрстки.',
 'Bloklarni qatorga qo‘yamiz, chetlarga va markazga suramiz, oraliq va ko‘chirish qo‘shamiz — bu deyarli har qanday maketning asosi.',
 'display, отступы, классы.', 'display, oraliqlar, klasslar.',
 'Включать display: flex у родителя, применять flex-direction, justify-content, align-items, gap и flex-wrap; собирать шапку сайта и ряд карточек.',
 'Ota elementda display: flex yoqish, flex-direction, justify-content, align-items, gap va flex-wrap ni qo‘llash; sayt sarlavha qismi va kartalar qatorini yig‘ish.', [
 screen('problem', 'comparison',
  'Как поставить блоки в ряд\n'
  'Блоки `div` по умолчанию встают **друг под другом** (вариант A). Одна строка `display: flex` у **родителя** ставит всех его детей **в ряд** (вариант B).\n'
  'Запомните: flex пишем **родителю** (контейнеру), а двигаются его **дети**. Это написано и в вашем слайде: «применяется только к родительскому блоку».',
  'Bloklarni qanday qatorga qo‘yish\n'
  '`div` bloklari sukut bo‘yicha **bir-birining ostida** turadi (A varianti). **Ota-blokdagi** bitta `display: flex` qatori uning barcha bolalarini **qatorga** qo‘yadi (B varianti).\n'
  'Eslab qoling: flex **ota-blokka** (konteynerga) yoziladi, uning **bolalari** esa siljiydi. Slaydda ham shunday yozilgan: «faqat ota blokka qo‘llanadi».',
  CARDS, BASE, other_html=CARDS, other_css=BASE + '\n.cards { display: flex; }'),
 screen('gap', 'code',
  'gap — промежуток между блоками\n'
  '**gap** (зазор) задаёт расстояние **между** детьми flex: `gap: 12px`. Это удобнее, чем margin у каждой карточки: у краёв лишнего отступа не появляется.\n'
  'Запомните: flex + gap — самая частая пара в вёрстке.',
  'gap — bloklar orasidagi oraliq\n'
  '**gap** (tirqish) flex bolalari **orasidagi** masofani beradi: `gap: 12px`. Bu har kartaga margin berishdan qulayroq: chetlarda ortiqcha oraliq paydo bo‘lmaydi.\n'
  'Eslab qoling: flex + gap — maketdagi eng ko‘p uchraydigan juftlik.',
  CARDS, FLEX),
 screen('direction', 'visualization',
  'Попробуйте все настройки flex\n'
  'В лаборатории меняйте направление, выравнивание, промежуток и перенос — и сразу смотрите на результат и на CSS.\n'
  '**flex-direction**: `row` — в ряд (по умолчанию), `column` — в колонку. Дальше разберём каждое свойство по отдельности.',
  'Flex ning barcha sozlamalarini sinang\n'
  'Laboratoriyada yo‘nalish, tekislash, oraliq va ko‘chirishni o‘zgartiring — natija va CSS ni darhol ko‘ring.\n'
  '**flex-direction**: `row` — qatorga (sukut bo‘yicha), `column` — ustunga. Keyin har bir xususiyatni alohida ko‘ramiz.',
  CARDS, FLEX, lab='flexbox'),
 screen('justify', 'code',
  'justify-content — по главной линии\n'
  '**justify-content** двигает блоки **вдоль ряда**: `flex-start` — в начало, `center` — по центру, `flex-end` — в конец, `space-between` — первый в начале, последний в конце, остальные между ними.\n'
  '`space-between` — то, что нужно для шапки сайта: логотип слева, кнопка справа.',
  'justify-content — asosiy chiziq bo‘yicha\n'
  '**justify-content** bloklarni **qator bo‘ylab** suradi: `flex-start` — boshiga, `center` — markazga, `flex-end` — oxiriga, `space-between` — birinchisi boshida, oxirgisi oxirida, qolganlari orasida.\n'
  '`space-between` — sayt sarlavha qismi uchun kerakli narsa: logotip chapda, tugma o‘ngda.',
  CARDS, FLEX + '\n.cards { justify-content: space-between; }'),
 screen('align', 'code',
  'align-items — поперёк ряда\n'
  '**align-items** выравнивает блоки **по высоте** ряда: `flex-start` — сверху, `center` — посередине, `flex-end` — снизу, `stretch` — растянуть на всю высоту (по умолчанию).\n'
  'Запомните пару: justify-content — вдоль, align-items — поперёк. Вместе с `center` они ставят блок **точно в центр**.',
  'align-items — qatorga ko‘ndalang\n'
  '**align-items** bloklarni qator **balandligi bo‘yicha** tekislaydi: `flex-start` — tepada, `center` — o‘rtada, `flex-end` — pastda, `stretch` — butun balandlikka cho‘zish (sukut bo‘yicha).\n'
  'Juftlikni eslab qoling: justify-content — bo‘ylab, align-items — ko‘ndalang. `center` bilan birga ular blokni **aniq markazga** qo‘yadi.',
  CARDS, FLEX + '\n.cards { justify-content: center; align-items: center; }'),
 screen('column', 'code',
  'flex-direction: column — в колонку\n'
  'С `flex-direction: column` блоки встают **друг под другом**, а `gap` работает между ними по вертикали.\n'
  'Внимание: в колонке justify-content и align-items **меняются ролями** — justify-content работает сверху вниз. Для телефона ряд часто превращают в колонку.',
  'flex-direction: column — ustunga\n'
  '`flex-direction: column` bilan bloklar **bir-birining ostida** turadi, `gap` esa ular orasida vertikal ishlaydi.\n'
  'Diqqat: ustunda justify-content va align-items **rollarini almashtiradi** — justify-content tepadan pastga ishlaydi. Telefon uchun qator ko‘pincha ustunga aylantiriladi.',
  CARDS, FLEX + '\n.cards { flex-direction: column; }'),
 screen('wrap', 'comparison',
  'flex-wrap — перенос на новую строку\n'
  'По умолчанию flex старается уместить **всех в одну строку** и сжимает блоки (вариант A). **flex-wrap: wrap** (переносить) разрешает блокам, которые не помещаются, **уйти на следующую строку** (вариант B).\n'
  'Запомните: wrap = «не влезло — перенеси». Так делают каталог товаров: на компьютере 3 в ряд, на телефоне 1.',
  'flex-wrap — yangi qatorga ko‘chirish\n'
  'Sukut bo‘yicha flex **hammani bitta qatorga** sig‘dirishga harakat qiladi va bloklarni siqadi (A varianti). **flex-wrap: wrap** (ko‘chirish) sig‘magan bloklarga **keyingi qatorga o‘tishga** ruxsat beradi (B varianti).\n'
  'Eslab qoling: wrap = «sig‘madi — ko‘chir». Mahsulotlar katalogi shunday qilinadi: kompyuterda qatorda 3 ta, telefonda 1 ta.',
  SIX, FLEX + '\n.card { width: 120px; }', other_html=SIX, other_css=FLEX + '\n.card { width: 120px; }\n.cards { flex-wrap: wrap; }'),
 screen('header', 'code',
  'Шапка сайта на flex\n'
  'Шапка из урока HTML (logoipsum): у `header` — `display: flex`, `justify-content: space-between` и `align-items: center`. У `nav` — свой flex с `gap`.\n'
  'Это два flex, вложенных друг в друга: внешний раскладывает логотип, меню и кнопку, внутренний — ссылки меню.',
  'Flex dagi sayt sarlavha qismi\n'
  'HTML darsidagi sarlavha qismi (logoipsum): `header` da — `display: flex`, `justify-content: space-between` va `align-items: center`. `nav` da — `gap` li o‘z flex i.\n'
  'Bu bir-birining ichidagi ikki flex: tashqisi logotip, menyu va tugmani, ichkisi — menyu havolalarini joylaydi.',
  '<header>\n  <b>logoipsum</b>\n  <nav>\n    <a href="#">Home</a>\n    <a href="#">Features</a>\n    <a href="#">Pricing</a>\n  </nav>\n  <button>Get Started</button>\n</header>',
  'header {\n  display: flex;\n  justify-content: space-between;\n  align-items: center;\n  padding: 16px;\n  background-color: #f8d9cf;\n}\nnav {\n  display: flex;\n  gap: 24px;\n}'),
 check('wrap-rows', 'Сколько рядов?\nВ контейнере шириной `400px` с `flex-wrap: wrap` лежат 5 карточек по `120px` без промежутков. Сколько рядов получится? Введите число.',
  'Nechta qator?\n`flex-wrap: wrap` li `400px` kenglikdagi konteynerda oraliqsiz `120px` dan 5 ta karta bor. Nechta qator bo‘ladi? Sonni kiriting.',
  2, 'В ряд помещается 3 карточки (360px), оставшиеся 2 переносятся во второй ряд.', 'Qatorga 3 ta karta sig‘adi (360px), qolgan 2 tasi ikkinchi qatorga ko‘chadi.'),
 screen('workshop', 'explanation',
  'Практика: блок курсов\n'
  'Сделайте ряд из трёх карточек курсов: контейнер `display: flex`, `gap: 16px`, `flex-wrap: wrap`. У карточек ширина `200px`, `padding`, скругление и тень.\n'
  'Над ними — шапка сайта: логотип слева, меню посередине, кнопка справа.',
  'Amaliyot: kurslar bloki\n'
  'Uchta kurs kartasidan qator yarating: konteyner `display: flex`, `gap: 16px`, `flex-wrap: wrap`. Kartalar kengligi `200px`, `padding`, yumaloqlash va soya.\n'
  'Ularning ustida — sayt sarlavha qismi: logotip chapda, menyu o‘rtada, tugma o‘ngda.'),
 screen('summary', 'summary',
  'Flexbox\n'
  '`display: flex` — родителю. `gap` — промежуток, `flex-direction` — ряд или колонка, `justify-content` — вдоль (часто `space-between`), `align-items` — поперёк (часто `center`), `flex-wrap: wrap` — перенос.\n'
  'Следующая тема — position: значок в углу карточки.',
  'Flexbox\n'
  '`display: flex` — ota-blokka. `gap` — oraliq, `flex-direction` — qator yoki ustun, `justify-content` — bo‘ylab (ko‘pincha `space-between`), `align-items` — ko‘ndalang (ko‘pincha `center`), `flex-wrap: wrap` — ko‘chirish.\n'
  'Keyingi mavzu — position: karta burchagidagi belgi.'),
])
