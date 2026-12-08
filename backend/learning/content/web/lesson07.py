"""CSS 01 · Connecting CSS and rules — rewritten 2026-11-14 in the owner's style (slides css-01)."""
from .common import lesson, screen, lab, check

PAGE = '<h1>My Blog</h1>\n<p>Hello! This is my first page.</p>'

HEAD = ('<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="UTF-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Document</title>\n')


def page(style='', body=''):
    """Full standard page; `style` goes into head, `body` into body. New lines are marked (config.added)."""
    return HEAD + style + '</head>\n<body>\n' + body + '</body>\n</html>'

LESSON = lesson(7, 'css-start', 'Подключение и правила CSS', 'CSS ulash va qoidalari',
 'Узнаем, что такое CSS, из каких частей состоит правило и тремя способами подключим стили к странице.',
 'CSS nima ekanini, qoida qanday qismlardan iboratligini bilib olamiz va uslublarni sahifaga uch usulda ulaymiz.',
 'HTML-страница из уроков HTML.', 'HTML darslaridagi HTML sahifa.',
 'Читать правило CSS (селектор, свойство, значение), подключать style.css через link, писать style и inline-стиль, находить ошибки в : и ;.',
 'CSS qoidasini o‘qish (selektor, xususiyat, qiymat), style.css ni link orqali ulash, style va inline uslub yozish, : va ; dagi xatolarni topish.', [
 screen('intro', 'concept',
  'Что такое CSS\n'
  '**CSS** (Cascading Style Sheets — таблица стилей) отвечает за то, **как выглядит** страница: цвета, размеры, шрифты, расположение. HTML говорит, что на странице, CSS — как это показать.\n'
  'Это правило делает все абзацы красными. Запомните: HTML — скелет и содержимое, CSS — одежда.',
  'CSS nima\n'
  '**CSS** (Cascading Style Sheets — uslublar jadvali) sahifa **qanday ko‘rinishi** uchun javob beradi: ranglar, o‘lchamlar, shriftlar, joylashuv. HTML sahifada nima borligini, CSS uni qanday ko‘rsatishni aytadi.\n'
  'Bu qoida barcha abzatslarni qizil qiladi. Eslab qoling: HTML — skelet va mazmun, CSS — kiyim.',
  PAGE, 'p {\n  color: red;\n}'),
 screen('anatomy', 'code',
  'Из чего состоит правило\n'
  '**Селектор** (кого меняем) — `p`. Внутри фигурных скобок `{ }` — **объявления**. Каждое объявление — это **свойство** (что меняем, `color`) и **значение** (на что меняем, `red`).\n'
  'Запомните формулу: `селектор { свойство: значение; }`.',
  'Qoida nimalardan iborat\n'
  '**Selektor** (kimni o‘zgartiramiz) — `p`. Jingalak qavslar `{ }` ichida — **eʼlonlar**. Har bir eʼlon — **xususiyat** (nimani o‘zgartiramiz, `color`) va **qiymat** (nimaga o‘zgartiramiz, `red`).\n'
  'Formulani eslab qoling: `selektor { xususiyat: qiymat; }`.',
  PAGE, 'h1 {\n  color: blue;\n}\np {\n  color: red;\n}'),
 screen('syntax', 'code',
  'Двоеточие и точка с запятой\n'
  'Между свойством и значением ставим **двоеточие** `:`. После каждого объявления — **точку с запятой** `;`. Так можно написать несколько объявлений в одном правиле.\n'
  'Если забыть `;`, следующее объявление сломается. Это самая частая ошибка новичков.',
  'Ikki nuqta va nuqtali vergul\n'
  'Xususiyat va qiymat orasiga **ikki nuqta** `:` qo‘yamiz. Har bir eʼlondan keyin — **nuqtali vergul** `;`. Shunday qilib bitta qoidada bir nechta eʼlon yozish mumkin.\n'
  '`;` ni unutsangiz, keyingi eʼlon buziladi. Bu yangi boshlovchilarning eng ko‘p uchraydigan xatosi.',
  '<p>Read every day.</p>', 'p {\n  color: red;\n  font-size: 24px;\n  background-color: lightyellow;\n}'),
 screen('link', 'explanation',
  'Способ 1: отдельный файл style.css\n'
  'Рядом с `index.html` создайте файл `style.css` и напишите в нём правила. Потом в `index.html` внутри `<head>` добавьте строку:\n'
  '`<link rel="stylesheet" href="style.css">`\n'
  '**link** (связь) подключает файл стилей, **href** — путь к нему, как в ссылках. Это **главный способ**: один файл стилей — для всех страниц сайта.',
  '1-usul: alohida style.css fayli\n'
  '`index.html` yonida `style.css` faylini yarating va qoidalarni unga yozing. Keyin `index.html` dagi `<head>` ichiga quyidagi qatorni qo‘shing:\n'
  '`<link rel="stylesheet" href="style.css">`\n'
  '**link** (bog‘lanish) uslublar faylini ulaydi, **href** — unga yo‘l, havolalardagi kabi. Bu **asosiy usul**: bitta uslublar fayli — saytning barcha sahifalari uchun.'),
 screen('style-tag', 'code',
  'Способ 2: тег style в head\n'
  'Правила можно написать прямо в HTML, внутри тега `<style>` в `<head>`. Они действуют только на **эту** страницу.\n'
  'Удобно для быстрого примера, но для сайта лучше отдельный файл.',
  '2-usul: head ichidagi style tegi\n'
  'Qoidalarni to‘g‘ridan-to‘g‘ri HTML da, `<head>` dagi `<style>` tegi ichida yozish mumkin. Ular faqat **shu** sahifaga taʼsir qiladi.\n'
  'Tezkor misol uchun qulay, lekin sayt uchun alohida fayl yaxshiroq.',
  page(style='  <style>\n    p { color: green; }\n  </style>\n', body='  <p>Styles inside the page.</p>\n')),
 screen('inline', 'code',
  'Способ 3: атрибут style\n'
  '**Inline-стиль** (стиль в строке) пишется прямо в теге через атрибут `style`. Он действует только на **один** элемент.\n'
  'Запомните порядок по силе: inline сильнее всех, но так писать неудобно — каждый элемент приходится менять вручную.',
  '3-usul: style atributi\n'
  '**Inline uslub** (qatordagi uslub) to‘g‘ridan-to‘g‘ri tegga `style` atributi orqali yoziladi. U faqat **bitta** elementga taʼsir qiladi.\n'
  'Kuch tartibini eslab qoling: inline hammadan kuchli, lekin bunday yozish noqulay — har elementni qo‘lda o‘zgartirish kerak.',
  page(body='  <p style="color: red;">Only this paragraph is red.</p>\n  <p>This one is normal.</p>\n')),
 screen('check-link', 'explanation',
  'Стили не работают? Проверьте три вещи\n'
  '1. Файл называется именно `style.css` и лежит **рядом** с `index.html`.\n'
  '2. В `<link>` правильный `href` — путь считается от HTML-файла.\n'
  '3. Файлы сохранены (Cmd+S / Ctrl+S) и страница обновлена.\n'
  'Быстрая проверка: напишите `body { background-color: yellow; }`. Если фон не пожелтел — CSS не подключён.',
  'Uslublar ishlamayaptimi? Uch narsani tekshiring\n'
  '1. Fayl aynan `style.css` deb nomlangan va `index.html` ning **yonida** turibdi.\n'
  '2. `<link>` da `href` to‘g‘ri — yo‘l HTML faylidan hisoblanadi.\n'
  '3. Fayllar saqlangan (Cmd+S / Ctrl+S) va sahifa yangilangan.\n'
  'Tezkor tekshiruv: `body { background-color: yellow; }` yozing. Fon sarg‘aymasa — CSS ulanmagan.'),
 screen('broken', 'comparison',
  'Найдите ошибку\n'
  'В варианте A пропущена `;` после `color: red` — из-за этого не сработал и размер шрифта. В варианте B всё записано правильно.\n'
  'Если одно свойство не работает, сначала смотрите на `:` и `;` в строке перед ним.',
  'Xatoni toping\n'
  'A variantida `color: red` dan keyin `;` tushib qolgan — shu sabab shrift o‘lchami ham ishlamadi. B variantida hammasi to‘g‘ri yozilgan.\n'
  'Bitta xususiyat ishlamasa, avval undan oldingi qatordagi `:` va `;` ga qarang.',
  '<p>Check the CSS.</p>', 'p {\n  color: red\n  font-size: 28px;\n}',
  other_html='<p>Check the CSS.</p>', other_css='p {\n  color: red;\n  font-size: 28px;\n}'),
 lab('try-color',
  'Попробуйте сами\n'
  'Переключайте значение `color` у абзаца и смотрите на результат. Меняется только значение — селектор и свойство остаются теми же.',
  'O‘zingiz sinab ko‘ring\n'
  'Abzatsdagi `color` qiymatini almashtiring va natijaga qarang. Faqat qiymat o‘zgaradi — selektor va xususiyat o‘sha-o‘sha qoladi.',
  PAGE, 'p { font-size: 20px; }', property='color', values=('red', 'blue', 'green', '#654296'), selector='p'),
 check('count', 'Сколько объявлений?\nВ правиле `p { color: red; font-size: 20px; background-color: yellow; }` сколько объявлений? Введите число.',
  'Nechta eʼlon?\n`p { color: red; font-size: 20px; background-color: yellow; }` qoidasida nechta eʼlon bor? Sonni kiriting.',
  3, 'Каждая пара «свойство: значение;» — одно объявление.', 'Har bir «xususiyat: qiymat;» jufti — bitta eʼlon.'),
 screen('workshop', 'explanation',
  'Практика: подключите стили\n'
  'Создайте `style.css` рядом с `index.html` из уроков HTML и подключите его через `<link>`. Сделайте заголовок синим, абзацы — серыми и размером `18px`.\n'
  'Проверьте себя: поменяйте цвет в `style.css`, сохраните и обновите страницу.',
  'Amaliyot: uslublarni ulang\n'
  'HTML darslaridagi `index.html` yonida `style.css` yarating va uni `<link>` orqali ulang. Sarlavhani ko‘k, abzatslarni kulrang va `18px` o‘lchamli qiling.\n'
  'O‘zingizni tekshiring: `style.css` da rangni o‘zgartiring, saqlang va sahifani yangilang.'),
 screen('summary', 'summary',
  'Правило CSS и три способа подключения\n'
  '`селектор { свойство: значение; }` — не забывайте `:` и `;`. Подключение: отдельный файл через `<link>` (главный способ), тег `<style>`, атрибут `style`.\n'
  'Следующая тема — как выбрать нужный элемент: теги, классы и id.',
  'CSS qoidasi va ulashning uch usuli\n'
  '`selektor { xususiyat: qiymat; }` — `:` va `;` ni unutmang. Ulash: `<link>` orqali alohida fayl (asosiy usul), `<style>` tegi, `style` atributi.\n'
  'Keyingi mavzu — kerakli elementni qanday tanlash: teglar, klasslar va id.'),
])


# Way 2 and way 3: mark the new lines green (owner, 2026-11-25).
for _block in LESSON['blocks']:
    if _block['key'] == 'style-tag':
        _block['config']['added'] = [7, 8, 9]
    elif _block['key'] == 'inline':
        _block['config']['added'] = [9]
