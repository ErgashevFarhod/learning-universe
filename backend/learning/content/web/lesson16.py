"""CSS 10 · Final project: the owner's logoipsum landing — rewritten 2026-11-14.

Students style the semantic HTML from HTML lesson 03 step by step with what the
CSS block taught: variables, flex + gap, margin/padding, border-radius, shadow,
hover + transition + transform, @media. Mock-up and illustrations belong to the owner.
"""
from .common import lesson, screen, check

HEADER = ('<header>\n  <b class="logo">logoipsum</b>\n  <nav>\n    <a href="#">Home</a>\n    <a href="#">Features</a>\n'
          '    <a href="#">Pricing</a>\n    <a href="#">Blog</a>\n  </nav>\n  <button class="btn orange">Get Started</button>\n</header>')
HERO = ('<section class="hero">\n  <div>\n    <h1>Grow your subscription business</h1>\n'
        '    <p>Outcome-centered products that reduce churn, optimize pricing, and grow your subscription business end-to-end.</p>\n'
        '    <button class="btn blue">Get Started</button>\n    <button class="btn ghost">Try</button>\n  </div>\n'
        '  <img src="images/course.svg" alt="Boy on a skateboard" width="320">\n</section>')
SUBSCRIBE = ('<section class="subscribe">\n  <h2>Subscription index</h2>\n  <form class="row">\n'
             '    <input placeholder="Email">\n    <button class="btn blue">Try</button>\n  </form>\n</section>')
FOOTER = ('<footer>\n  <b class="logo">logoipsum</b>\n  <nav>\n    <a href="#">Support</a>\n    <a href="#">Premium</a>\n'
          '    <a href="#">Pricing</a>\n    <a href="#">Blog</a>\n  </nav>\n</footer>')
PAGE = HEADER + '\n<main>\n' + HERO + '\n' + SUBSCRIBE + '\n</main>\n' + FOOTER

BASE = (':root {\n  --pink: #f8d9cf;\n  --orange: #ef7b52;\n  --blue: #5653d0;\n  --text: #222222;\n}\n'
        '* { box-sizing: border-box; }\nbody { margin: 0; font-family: Arial, sans-serif; color: var(--text); }\n'
        'img { max-width: 100%; height: auto; }')
NAV = ('header, footer {\n  display: flex;\n  justify-content: space-between;\n  align-items: center;\n  padding: 20px 40px;\n  background-color: var(--pink);\n}\n'
       '.logo { font-size: 22px; }\nnav { display: flex; gap: 32px; }\nnav a { color: var(--text); text-decoration: none; }')
BUTTONS = ('.btn {\n  padding: 12px 28px;\n  border: 0;\n  border-radius: 6px;\n  font-size: 16px;\n  color: white;\n  transition: 0.3s;\n}\n'
           '.btn:hover { transform: translateY(-3px); box-shadow: 0 6px 14px rgba(0, 0, 0, 0.2); }\n'
           '.orange { background-color: var(--orange); }\n.blue { background-color: var(--blue); }\n'
           '.ghost { background-color: white; color: var(--blue); border: 1px solid var(--blue); }')
HERO_CSS = ('.hero {\n  display: flex;\n  align-items: center;\n  gap: 40px;\n  max-width: 1100px;\n  margin: 0 auto;\n  padding: 60px 40px;\n}\n'
            'h1 { font-size: 52px; line-height: 1.1; margin: 0 0 20px; }\n.hero p { font-size: 18px; line-height: 1.6; }')
SUB_CSS = ('.subscribe { max-width: 1100px; margin: 0 auto; padding: 40px; }\nh2 { font-size: 40px; }\n'
           '.row { display: flex; gap: 16px; }\ninput { padding: 12px; border: 1px solid var(--blue); border-radius: 6px; }')
MEDIA = ('@media (max-width: 700px) {\n  header, footer, .hero, .row { flex-direction: column; }\n  nav { gap: 16px; }\n'
         '  h1 { font-size: 32px; }\n}')
ALL = '\n'.join((BASE, NAV, BUTTONS, HERO_CSS, SUB_CSS, MEDIA))

LESSON = lesson(16, 'html-css-project', 'Итог: верстаем макет logoipsum', 'Yakun: logoipsum maketini yasaymiz',
 'Сверстаем лендинг logoipsum из урока 03 HTML: переменные, шапка и подвал на flex, первый экран, кнопки с hover, блок подписки и версия для телефона.',
 'HTML 03-darsidagi logoipsum landingini yasaymiz: o‘zgaruvchilar, flex dagi sarlavha va pastki qism, birinchi ekran, hover li tugmalar, obuna bloki va telefon versiyasi.',
 'Все уроки CSS и семантический HTML из урока 03 HTML.', 'Barcha CSS darslari va HTML 03-darsidagi semantik HTML.',
 'Собрать страницу по макету, используя переменные, flex + gap, отступы, скругления, тени, hover/transition/transform и @media.',
 'O‘zgaruvchilar, flex + gap, oraliqlar, yumaloqlash, soya, hover/transition/transform va @media dan foydalanib, maket bo‘yicha sahifa yig‘ish.', [
 screen('goal', 'concept',
  'Что верстаем\n'
  'В уроке 03 HTML мы разобрали макет logoipsum на `header`, `nav`, `main`, `section` и `footer`. Теперь сделаем его **красивым** с помощью CSS — шаг за шагом.\n'
  'Справа — HTML без единой строки CSS: так выглядит «голая» структура. К концу урока она станет как в макете.',
  'Nimani yasaymiz\n'
  'HTML 03-darsida logoipsum maketini `header`, `nav`, `main`, `section` va `footer` ga ajratgan edik. Endi uni CSS yordamida **chiroyli** qilamiz — qadamma-qadam.\n'
  'O‘ngda — bitta qator CSS siz HTML: «yalang‘och» tuzilma shunday ko‘rinadi. Dars oxirida u maketdagidek bo‘ladi.',
  PAGE),
 screen('base', 'code',
  'Шаг 1. Переменные и общие правила\n'
  'Цвета макета записываем в **переменные** `:root` — дальше пишем `var(--blue)`, а не код цвета. Сразу ставим `box-sizing: border-box`, шрифт для `body` и резиновые картинки.\n'
  'Запомните порядок файла: переменные → общие правила → блоки страницы → @media в конце.',
  '1-qadam. O‘zgaruvchilar va umumiy qoidalar\n'
  'Maket ranglarini `:root` **o‘zgaruvchilariga** yozamiz — keyin rang kodini emas, `var(--blue)` ni yozamiz. Darhol `box-sizing: border-box`, `body` uchun shrift va moslashuvchi rasmlarni qo‘yamiz.\n'
  'Fayl tartibini eslab qoling: o‘zgaruvchilar → umumiy qoidalar → sahifa bloklari → oxirida @media.',
  PAGE, BASE),
 screen('header', 'code',
  'Шаг 2. Шапка и подвал на flex\n'
  'У `header` и `footer` одинаковое оформление — пишем их **через запятую**. `display: flex` + `space-between` разносит логотип и кнопку по краям, `align-items: center` ровняет по высоте.\n'
  'Меню `nav` — свой flex с `gap: 32px`, ссылки без подчёркивания.',
  '2-qadam. Flex dagi sarlavha va pastki qism\n'
  '`header` va `footer` bezagi bir xil — ularni **vergul bilan** yozamiz. `display: flex` + `space-between` logotip va tugmani chetlarga suradi, `align-items: center` balandlik bo‘yicha tekislaydi.\n'
  '`nav` menyusi — `gap: 32px` li o‘z flex i, havolalar tagiga chiziqsiz.',
  HEADER + '\n' + FOOTER, BASE + '\n' + NAV),
 screen('buttons', 'code',
  'Шаг 3. Кнопки\n'
  'Общий класс `.btn` — размеры, скругление, плавность. Цвет — отдельными классами `.orange`, `.blue`, `.ghost`. Так одну кнопку легко перекрасить, не трогая остальное.\n'
  'При наведении кнопка чуть поднимается и получает тень: `transform` + `box-shadow` + `transition`. Наведите на кнопки.',
  '3-qadam. Tugmalar\n'
  'Umumiy `.btn` klassi — o‘lchamlar, yumaloqlash, silliqlik. Rang — alohida `.orange`, `.blue`, `.ghost` klasslari bilan. Shunday qilib bitta tugmani qolganlariga tegmasdan qayta bo‘yash oson.\n'
  'Olib borilganda tugma biroz ko‘tariladi va soya oladi: `transform` + `box-shadow` + `transition`. Tugmalarga olib boring.',
  '<button class="btn orange">Get Started</button>\n<button class="btn blue">Get Started</button>\n<button class="btn ghost">Try</button>',
  BASE + '\nbody { padding: 30px; }\n' + BUTTONS),
 screen('hero', 'code',
  'Шаг 4. Первый экран\n'
  '`.hero` — flex из двух колонок: текст и картинка, `gap: 40px`. `max-width` + `margin: 0 auto` держат содержимое по центру страницы, как в макете.\n'
  'Большой заголовок `52px` с плотным `line-height: 1.1`, у абзаца — удобный для чтения `1.6`.',
  '4-qadam. Birinchi ekran\n'
  '`.hero` — ikki ustunli flex: matn va rasm, `gap: 40px`. `max-width` + `margin: 0 auto` mazmunni maketdagidek sahifa markazida ushlaydi.\n'
  'Zich `line-height: 1.1` li katta `52px` sarlavha, abzatsda esa o‘qish uchun qulay `1.6`.',
  HERO, BASE + '\n' + BUTTONS + '\n' + HERO_CSS),
 screen('subscribe', 'code',
  'Шаг 5. Блок подписки\n'
  'Поле и кнопка стоят в ряд: у формы `.row` — `display: flex` и `gap: 16px`. У поля синяя рамка и скругление, как у кнопок.\n'
  'Это та же форма из уроков HTML — CSS меняет только вид, а данные в Django будут приходить так же.',
  '5-qadam. Obuna bloki\n'
  'Maydon va tugma qatorda turadi: `.row` formasida — `display: flex` va `gap: 16px`. Maydonda tugmalardagidek ko‘k ramka va yumaloqlash.\n'
  'Bu HTML darslaridagi o‘sha forma — CSS faqat ko‘rinishni o‘zgartiradi, Django da maʼlumotlar xuddi shunday keladi.',
  SUBSCRIBE, BASE + '\n' + BUTTONS + '\n' + SUB_CSS),
 screen('mobile', 'code',
  'Шаг 6. Версия для телефона\n'
  'Один блок `@media (max-width: 700px)` в конце файла: шапка, подвал, первый экран и форма встают **в колонку**, заголовок становится меньше.\n'
  'Проверьте на узком экране: в Chrome F12 → значок телефона.',
  '6-qadam. Telefon versiyasi\n'
  'Fayl oxirida bitta `@media (max-width: 700px)` bloki: sarlavha qismi, pastki qism, birinchi ekran va forma **ustunga** turadi, sarlavha kichrayadi.\n'
  'Tor ekranda tekshiring: Chrome da F12 → telefon belgisi.',
  HEADER + '\n' + HERO, BASE + '\n' + NAV + '\n' + BUTTONS + '\n' + HERO_CSS + '\n' + MEDIA),
 screen('complete', 'code',
  'Вся страница целиком\n'
  'Весь HTML и весь CSS вместе. Сравните результат с макетом из урока 03 HTML: те же блоки, но теперь с цветами, отступами и расположением.\n'
  'Скопируйте код к себе в `index.html` и `style.css` и замените картинку на свою иллюстрацию из макета.',
  'Butun sahifa\n'
  'Butun HTML va butun CSS birga. Natijani HTML 03-darsidagi maket bilan solishtiring: o‘sha bloklar, lekin endi ranglar, oraliqlar va joylashuv bilan.\n'
  'Kodni o‘zingizdagi `index.html` va `style.css` ga nusxalang va rasmni maketdagi o‘z rasmingizga almashtiring.',
  PAGE, ALL),
 check('flex-count', 'Сколько flex-контейнеров?\nПосчитайте в итоговом CSS селекторы, у которых есть `display: flex`: `header, footer` считаем как 2, плюс `nav`, `.hero`, `.row`. Сколько всего? Введите число.',
  'Nechta flex konteyner?\nYakuniy CSS da `display: flex` bor selektorlarni sanang: `header, footer` ni 2 deb hisoblang, yana `nav`, `.hero`, `.row`. Hammasi nechta? Sonni kiriting.',
  5, 'header, footer, nav, .hero и .row — пять flex-контейнеров.', 'header, footer, nav, .hero va .row — beshta flex konteyner.'),
 screen('workshop', 'explanation',
  'Самостоятельно: блок тарифов\n'
  'Добавьте в `main` ещё одну секцию из макета — «Get the right plan»: три карточки тарифов в ряд (flex + gap), белые, со скруглением и тенью, средняя выделена оранжевой рамкой.\n'
  'При наведении карточки поднимаются. На телефоне встают в колонку. Используйте переменные `:root`.',
  'Mustaqil: tariflar bloki\n'
  '`main` ga maketdagi yana bir bo‘limni qo‘shing — «Get the right plan»: qatorda uchta tarif kartasi (flex + gap), oq, yumaloqlangan va soyali, o‘rtadagisi to‘q sariq ramka bilan ajratilgan.\n'
  'Olib borilganda kartalar ko‘tariladi. Telefonda ustunga turadi. `:root` o‘zgaruvchilaridan foydalaning.'),
 screen('next', 'summary',
  'HTML и CSS готовы — дальше backend\n'
  'Вы умеете: размечать страницу семантическими тегами, подключать CSS, работать с цветами, шрифтами, отступами, flex, position, hover и @media.\n'
  'Дальше — Bulma (готовые стили) и Python. А в Django эта же страница станет шаблоном `base.html`, и данные в неё будут приходить из базы.',
  'HTML va CSS tayyor — keyin backend\n'
  'Siz bilasiz: sahifani semantik teglar bilan belgilash, CSS ulash, ranglar, shriftlar, oraliqlar, flex, position, hover va @media bilan ishlash.\n'
  'Keyin — Bulma (tayyor uslublar) va Python. Django da esa shu sahifa `base.html` shabloniga aylanadi va unga maʼlumotlar bazadan keladi.'),
])
