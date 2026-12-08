"""CSS 09 · Colors and backgrounds — rewritten 2026-11-14 in the owner's style.

Source: teacher's slides css-02 (background-*) and css-03 (opacity).
Format: «**term** (plain words)», code, result, «Запомните…». No contrast ratios,
no shorthand-reset subtleties (owner: keep CSS practical for backend students).
"""
from .common import lesson, screen, lab, check

CARD = '<div class="card">\n  <h2>Python basics</h2>\n  <p>Start with clear examples.</p>\n</div>'
BOX = '<div class="box">\n  <h2>Space week</h2>\n  <p>Look at the stars.</p>\n  <p>Learn about planets.</p>\n  <p>Join our space club.</p>\n</div>'  # text gives the block its height (height is CSS 05)
BOX_CSS = '.box { background-color: #f3ebff; background-image: url("images/course.svg"); }'

LESSON = lesson(9, 'css-colors', 'Цвета и фоны', 'Ranglar va fonlar',
 'Поменяем цвет текста и фона, запишем цвет разными способами, сделаем общий цвет сайта через переменную и поставим картинку на фон.',
 'Matn va fon rangini o‘zgartiramiz, rangni turli usulda yozamiz, o‘zgaruvchi orqali saytning umumiy rangini beramiz va fonga rasm qo‘yamiz.',
 'Селекторы и подключение CSS.', 'Selektorlar va CSS ulash.',
 'Применять color и background-color, записывать цвет словом, HEX, rgb и rgba, использовать CSS-переменные, opacity и свойства background-image.',
 'color va background-color ni qo‘llash, rangni so‘z, HEX, rgb va rgba bilan yozish, CSS o‘zgaruvchilari, opacity va background-image xususiyatlaridan foydalanish.', [
 screen('intro', 'concept',
  'Цвет текста и цвет фона\n'
  'У каждого блока два слоя цвета: **текст** и **фон** (то, что за текстом). За текст отвечает `color`, за фон — `background-color`.\n'
  'Запомните: color — буквы, background — подложка под ними.',
  'Matn rangi va fon rangi\n'
  'Har bir blokda ikki rang qatlami bor: **matn** va **fon** (matn orqasidagi narsa). Matn uchun `color`, fon uchun `background-color` javob beradi.\n'
  'Eslab qoling: color — harflar, background — ularning ostidagi qatlam.',
  CARD, '.card { color: #25324a; background-color: #f3ebff; }', topics=('color-color',)),
 screen('foreground', 'code',
  'color — цвет текста\n'
  '**color** (цвет букв) меняет только текст. Если задать color у `.card`, его получат и h2, и p внутри — это называется **наследование** (дети берут цвет у родителя).\n'
  'Отдельное правило для h2 перекрывает цвет родителя только у заголовка.',
  'color — matn rangi\n'
  '**color** (harflar rangi) faqat matnni o‘zgartiradi. color ni `.card` ga bersangiz, ichidagi h2 ham, p ham uni oladi — bu **meros** deyiladi (bolalar rangni otasidan oladi).\n'
  'h2 uchun alohida qoida ota rangini faqat sarlavhada almashtiradi.',
  CARD, '.card { color: #25324a; }\nh2 { color: #654296; }', topics=('color-color',)),
 screen('formats', 'code',
  'Четыре способа записать цвет\n'
  '**Слово**: `red`, `blue`, `lightblue`. **HEX** (код из 6 знаков после #): `#ff0000`. **rgb** (сколько красного, зелёного и синего от 0 до 255): `rgb(255, 0, 0)`. **rgba** — то же плюс прозрачность от 0 до 1: `rgba(255, 0, 0, 0.3)`.\n'
  'Первые три строки — один и тот же красный. Коды запоминать не нужно: их копируют из Figma или из палитры в VS Code.',
  'Rangni yozishning to‘rt usuli\n'
  '**So‘z**: `red`, `blue`, `lightblue`. **HEX** (# dan keyin 6 belgili kod): `#ff0000`. **rgb** (0 dan 255 gacha qancha qizil, yashil va ko‘k): `rgb(255, 0, 0)`. **rgba** — xuddi shu va 0 dan 1 gacha shaffoflik: `rgba(255, 0, 0, 0.3)`.\n'
  'Birinchi uch qator — bir xil qizil. Kodlarni yodlash shart emas: ular Figma dan yoki VS Code palitrasidan nusxalanadi.',
  '<p class="word">red</p>\n<p class="hex">#ff0000</p>\n<p class="rgb">rgb(255, 0, 0)</p>\n<p class="rgba">rgba(255, 0, 0, 0.3)</p>',
  'p { color: white; font-size: 20px; }\n.word { background-color: red; }\n.hex { background-color: #ff0000; }\n.rgb { background-color: rgb(255, 0, 0); }\n.rgba { background-color: rgba(255, 0, 0, 0.3); }',
  topics=('color-color',)),
 lab('background',
  'background-color — цвет фона\n'
  '**background-color** (цвет подложки) закрашивает всю площадь блока. Текст при этом не меняется.\n'
  'Переключайте цвета и смотрите: фон меняется, буквы — нет.',
  'background-color — fon rangi\n'
  '**background-color** (qatlam rangi) blokning butun maydonini bo‘yaydi. Matn esa o‘zgarmaydi.\n'
  'Ranglarni almashtiring va qarang: fon o‘zgaradi, harflar — yo‘q.',
  CARD, '.card { color: #25324a; }', property='background-color', values=('#f3ebff', '#e6f4ed', '#fff2d5', 'lightblue'), selector='.card'),
 screen('variables', 'code',
  'CSS-переменные: один цвет на весь сайт\n'
  '**Переменная** (имя для значения) пишется в `:root` и начинается с двух дефисов: `--main: #654296;`. Использовать — через `var(--main)`.\n'
  'Здесь заголовок, кнопка и рамка берут один и тот же цвет. Запомните: поменяли цвет в одной строке `:root` — он поменялся везде.',
  'CSS o‘zgaruvchilari: butun sayt uchun bitta rang\n'
  '**O‘zgaruvchi** (qiymat uchun nom) `:root` ichida yoziladi va ikki chiziqcha bilan boshlanadi: `--main: #654296;`. Ishlatish — `var(--main)` orqali.\n'
  'Bu yerda sarlavha, tugma va ramka bir xil rangni oladi. Eslab qoling: `:root` dagi bitta qatorda rangni o‘zgartirsangiz — u hamma joyda o‘zgaradi.',
  '<div class="card">\n  <h2>Python basics</h2>\n  <button>Join</button>\n</div>',
  ':root {\n  --main: #654296;\n  --light: #f3ebff;\n}\n.card { background-color: var(--light); }\nh2 { color: var(--main); }\nbutton { color: white; background-color: var(--main); }'),
 screen('transparent', 'comparison',
  'Прозрачный фон или прозрачный блок\n'
  '**rgba** в фоне делает прозрачным только фон — текст остаётся чётким (вариант A). **opacity** (прозрачность всего блока) делает бледным всё: фон, текст и всё внутри (вариант B).\n'
  'Запомните: нужна лёгкая подложка — берите rgba. Нужно «потушить» весь блок — opacity.',
  'Shaffof fon yoki shaffof blok\n'
  'Fondagi **rgba** faqat fonni shaffof qiladi — matn aniq qoladi (A varianti). **opacity** (butun blok shaffofligi) hammasini xira qiladi: fon, matn va ichidagi hamma narsa (B varianti).\n'
  'Eslab qoling: yengil qatlam kerak — rgba ni oling. Butun blokni «xiralashtirish» kerak — opacity.',
  CARD, '.card { background-color: rgba(101, 66, 150, 0.2); }',
  other_html=CARD, other_css='.card { background-color: #654296; color: white; opacity: 0.4; }', topics=('color-opacity',)),
 lab('opacity',
  'opacity — от 0 до 1\n'
  '**opacity** принимает число: `1` — обычный блок, `0.5` — наполовину прозрачный, `0` — невидимый, но место на странице он всё равно занимает.\n'
  'Переключайте значения. Обычно opacity используют для неактивной кнопки или эффекта при наведении.',
  'opacity — 0 dan 1 gacha\n'
  '**opacity** son qabul qiladi: `1` — oddiy blok, `0.5` — yarim shaffof, `0` — ko‘rinmaydi, lekin sahifada joyni baribir egallaydi.\n'
  'Qiymatlarni almashtiring. Odatda opacity faol bo‘lmagan tugma yoki sichqoncha olib borilgandagi effekt uchun ishlatiladi.',
  CARD, '.card { background-color: #654296; color: white; }', property='opacity', values=('1', '0.7', '0.4', '0'), selector='.card'),
 screen('image', 'code',
  'background-image — картинка на фоне\n'
  '**background-image** ставит картинку под содержимое блока: `url("images/course.svg")`. Путь пишется так же, как в `img src`, но считается от файла CSS.\n'
  'Обратите внимание: по умолчанию маленькая картинка **повторяется** и заполняет весь блок плиткой.',
  'background-image — fondagi rasm\n'
  '**background-image** rasmni blok mazmuni ostiga qo‘yadi: `url("images/course.svg")`. Yo‘l `img src` dagi kabi yoziladi, lekin CSS faylidan hisoblanadi.\n'
  'Eʼtibor bering: sukut bo‘yicha kichik rasm **takrorlanadi** va butun blokni plitka kabi to‘ldiradi.',
  BOX, BOX_CSS, topics=('color-image',)),
 lab('position',
  'background-repeat и background-position — один раз и на своём месте\n'
  '**background-repeat: no-repeat** (не повторять) — картинка рисуется один раз, без плитки. **background-position** (положение) ставит её внутри блока: два слова — по горизонтали и по вертикали, например `right top` или `center center`.\n'
  'Переключайте положение. Запомните: без `no-repeat` плитка закроет весь блок, и положение не будет видно.',
  'background-repeat va background-position — bir marta va o‘z joyida\n'
  '**background-repeat: no-repeat** (takrorlamaslik) — rasm plitkasiz bir marta chiziladi. **background-position** (joylashuv) uni blok ichiga qo‘yadi: ikki so‘z — gorizontal va vertikal bo‘yicha, masalan `right top` yoki `center center`.\n'
  'Joylashuvni almashtiring. Eslab qoling: `no-repeat` bo‘lmasa, plitka butun blokni yopadi va joylashuv ko‘rinmaydi.',
  BOX, BOX_CSS + '\n.box { background-repeat: no-repeat; }', property='background-position', values=('left top', 'center center', 'right bottom', 'right top'), selector='.box'),
 lab('size',
  'background-size: cover и contain\n'
  '**background-size** меняет размер картинки на фоне. **cover** (накрыть) — картинка заполняет весь блок, края могут обрезаться. **contain** (вместить) — картинка видна целиком, но могут остаться пустые места.\n'
  'Запомните: cover — без пустот, но с обрезкой; contain — без обрезки, но с пустотами. Для большого фона сайта обычно берут cover.',
  'background-size: cover va contain\n'
  '**background-size** fondagi rasm o‘lchamini o‘zgartiradi. **cover** (yopish) — rasm butun blokni to‘ldiradi, chetlari kesilishi mumkin. **contain** (sig‘dirish) — rasm to‘liq ko‘rinadi, lekin bo‘sh joylar qolishi mumkin.\n'
  'Eslab qoling: cover — bo‘shliqsiz, lekin kesilgan; contain — kesilmagan, lekin bo‘shliqli. Saytning katta foni uchun odatda cover olinadi.',
  BOX, BOX_CSS + '\n.box { background-repeat: no-repeat; background-position: center center; }', property='background-size', values=('auto', 'contain', 'cover'), selector='.box'),
 screen('shorthand', 'code',
  'background — всё в одну строку\n'
  '**background** (короткая запись) собирает цвет, картинку, повтор и положение в одно свойство: `background: #f3ebff url("images/course.svg") no-repeat right center;`.\n'
  'Порядок слов не важен. Если картинка не загрузится, останется цвет.',
  'background — hammasi bir qatorda\n'
  '**background** (qisqa yozuv) rang, rasm, takror va joyni bitta xususiyatga yig‘adi: `background: #f3ebff url("images/course.svg") no-repeat right center;`.\n'
  'So‘zlar tartibi muhim emas. Rasm yuklanmasa, rang qoladi.',
  CARD, '.card { background: #f3ebff url("images/course.svg") no-repeat right center; background-size: 120px; }',
  topics=('color-image',)),
 check('opacity-check',
  'Что станет прозрачным?\nУ div стоит opacity: 0.5, внутри него h2 и p. Сколько из этих двух элементов станут бледными вместе с div? Введите число.',
  'Nima shaffoflashadi?\ndiv da opacity: 0.5 turibdi, ichida h2 va p bor. Shu ikki elementdan nechtasi div bilan birga xiralashadi? Sonni kiriting.',
  2, 'opacity действует на блок целиком вместе со всем, что внутри.', 'opacity blokka ichidagi hamma narsa bilan birga taʼsir qiladi.'),
 screen('workshop', 'explanation',
  'Практика: карточка в цветах сайта\n'
  'Сделайте карточку курса: в `:root` задайте две переменные — основной и светлый цвет. Заголовок и кнопка берут основной цвет, фон карточки — светлый.\n'
  'Справа в карточке поставьте картинку `images/course.svg` через background: один раз, справа по центру. Поменяйте основной цвет в `:root` и проверьте, что изменилось всё сразу.',
  'Amaliyot: sayt ranglaridagi karta\n'
  'Kurs kartasini yarating: `:root` da ikkita o‘zgaruvchi bering — asosiy va och rang. Sarlavha va tugma asosiy rangni, karta foni och rangni oladi.\n'
  'Kartaning o‘ng tomoniga background orqali `images/course.svg` rasmini qo‘ying: bir marta, o‘ngda o‘rtada. `:root` da asosiy rangni o‘zgartiring va hammasi birdan o‘zgarganini tekshiring.'),
 screen('summary', 'summary',
  'Цвета и фоны\n'
  '`color` — текст, `background-color` — фон. Цвет пишем словом, HEX, rgb или rgba. Общие цвета сайта — в переменных `:root` и `var(--имя)`. rgba делает прозрачным фон, opacity — весь блок.\n'
  'Картинка на фоне: `background-image`, `no-repeat`, `background-position`, `cover`/`contain`. Следующая тема — шрифты и текст.',
  'Ranglar va fonlar\n'
  '`color` — matn, `background-color` — fon. Rangni so‘z, HEX, rgb yoki rgba bilan yozamiz. Saytning umumiy ranglari — `:root` o‘zgaruvchilarida va `var(--nom)` da. rgba fonni, opacity butun blokni shaffof qiladi.\n'
  'Fondagi rasm: `background-image`, `no-repeat`, `background-position`, `cover`/`contain`. Keyingi mavzu — shriftlar va matn.'),
])
