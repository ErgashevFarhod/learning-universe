"""One practical task per implemented lesson; Evol-style target + code help.
No arbitrary server-side execution or claims of automatic layout grading.
"""
TASKS = []

def task(n, slug, title_ru, title_uz, ru, uz, hint_ru, hint_uz, criteria_ru, criteria_uz, html, css='', starter='<main>\n  <!-- Your HTML here -->\n</main>', starter_css='', topics=()):
    TASKS.append(dict(number=n, slug=slug, subject='html' if n<=6 else 'css',
        title_ru=title_ru, title_uz=title_uz, ru=ru, uz=uz, hint_ru=hint_ru, hint_uz=hint_uz,
        criteria_ru=criteria_ru, criteria_uz=criteria_uz, html=html, css=css,
        starter=starter, starter_css=starter_css, topics=list(topics)))

task(1,'html-task-document','Первая страница','Birinchi sahifa',
 'Создайте index.html с doctype, html lang="en", head, meta charset="utf-8", title My journal и body. В body разместите один h1 и два абзаца как на образце. Сохраните файл и откройте его в браузере. Встроенный preview показывает только body; title проверяйте во вкладке своего браузера.',
 'Doctype, html lang="en", head, meta charset="utf-8", title My journal va body bilan index.html yarating. Bodyga namunadagi kabi bitta h1 va ikkita abzats yozing. Faylni saqlab brauzerda oching. Ichki preview faqat bodyni ko‘rsatadi; titleni o‘z brauzeringiz varag‘ida tekshiring.',
 'head хранит метаданные, body — видимый текст. title и h1 — разные элементы.',
 'Head metamaʼlumot, body ko‘rinadigan matnni saqlaydi. Title va h1 boshqa elementlar.',
 ['Файл имеет расширение .html; кодировка UTF-8.','Название вкладки — My journal.','В body один h1 и два соседних p.'],
 ['Fayl kengaytmasi .html; kodlash UTF-8.','Varaq nomi — My journal.','Bodyda bitta h1 va yonma-yon ikkita p bor.'],
 '<h1>My journal</h1>\n<p>I am learning HTML.</p>\n<p>My next step is CSS.</p>',
 starter='<!doctype html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <title></title>\n</head>\n<body>\n\n</body>\n</html>', topics=['document-doctype','document-title','document-body'])
task(2,'html-task-article','Статья: заголовки и текст','Maqola: sarlavhalar va matn',
 'Повторите статью на образце: один главный заголовок, две секции с h2, обычные абзацы, смысловое выделение strong и em. В адресе используйте br для двух строк; разделите статью и адрес элементом hr. Не создавайте интервалы цепочкой br.',
 'Namunadagi maqolani takrorlang: bitta asosiy sarlavha, h2li ikkita bo‘lim, oddiy abzatslar, strong va em bilan maʼnoviy ajratish. Manzilda ikki satr uchun br ishlating; maqola va manzilni hr bilan ajrating. Masofani ketma-ket br bilan yaratmang.',
 'h2 подчинены h1. strong обозначает важность, em — акцент; br — осмысленный перенос строки.',
 'h2 h1ga bo‘ysunadi. strong muhimlikni, em urg‘uni bildiradi; br maʼnoli satr ko‘chirishdir.',
 ['Уровни заголовков h1 → h2 без пропуска.','Есть strong и em; абзацы закрыты правильно.','Адрес занимает две строки, hr отделяет его от статьи.'],
 ['Sarlavha darajalari h1 → h2 ketma-ketligida.','strong va em bor; abzatslar to‘g‘ri yopilgan.','Manzil ikki satrda, hr uni maqoladan ajratadi.'],
 '<h1>Learning journal</h1>\n<h2>Today</h2>\n<p>I learned <strong>HTML structure</strong>.</p>\n<h2>Tomorrow</h2>\n<p>I will <em>practise</em> with CSS.</p>\n<hr>\n<p>Learning Universe<br>Samarkand, Uzbekistan</p>', topics=['text-headings','text-paragraph','text-break'])
task(3,'html-task-navigation','Списки и работающие якоря','Ro‘yxatlar va ishlaydigan yakorlar',
 'Соберите содержание из трёх ссылок на разделы HTML, CSS и Python. У каждого раздела должен быть уникальный id. Добавьте маркированный список инструментов и нумерованный список из трёх шагов запуска страницы. Проверьте все якоря в своём файле.',
 'HTML, CSS va Python bo‘limlariga uchta havoladan mundarija tuzing. Har bo‘limning noyob idsi bo‘lsin. Asboblar uchun belgili ro‘yxat va sahifani ishga tushirishning uch bosqichli raqamli ro‘yxatini qo‘shing. Faylingizdagi barcha yakorlarni tekshiring.',
 'href="#html" ведёт к id="html". В ul/ol непосредственно вкладывают li.',
 'href="#html" id="html"ga olib boradi. ul/ol ichiga bevosita li joylanadi.',
 ['Три href совпадают с тремя уникальными id.','Инструменты размечены ul/li.','Шаги размечены ol/li и идут в нужном порядке.'],
 ['Uchta href uchta noyob idga mos.','Asboblar ul/li bilan belgilangan.','Bosqichlar ol/li bilan kerakli tartibda berilgan.'],
 '<h1>Contents</h1>\n<ul><li><a href="#html">HTML</a></li><li><a href="#css">CSS</a></li><li><a href="#python">Python</a></li></ul>\n<h2 id="html">HTML</h2><p>Structure</p>\n<h2 id="css">CSS</h2><p>Presentation</p>\n<h2 id="python">Python</h2><p>Logic</p>\n<h2>Tools</h2><ul><li>Editor</li><li>Browser</li></ul>\n<h2>Steps</h2><ol><li>Create</li><li>Save</li><li>Open</li></ol>', topics=['links-ul','links-ol','links-anchor'])
task(4,'html-task-paths','Картинка и две страницы','Rasm va ikkita sahifa',
 'Создайте index.html, папку pages с about.html и папку images с course.svg. На главной разместите картинку шириной 220 с осмысленным alt и ссылку на about. На about добавьте обратную ссылку ../index.html. В preview доступна встроенная демонстрационная images/course.svg; проверку переходов сделайте в своих файлах.',
 'index.html, about.htmlli pages papkasi va course.svgli images papkasini yarating. Asosiy sahifaga mazmunli alt bilan kengligi 220 rasm va aboutga havola qo‘ying. Aboutga ../index.html qaytish havolasini qo‘shing. Previewda ichki images/course.svg namunasi bor; sahifalar o‘tishini o‘z fayllaringizda tekshiring.',
 'src считается от HTML-файла: images/course.svg с главной; ../images/course.svg из pages. Размер width записывается числом без px.',
 'src HTML faylidan hisoblanadi: bosh sahifadan images/course.svg; pagesdan ../images/course.svg. Width pxsiz son bilan yoziladi.',
 ['Обе страницы и папки существуют в указанной структуре.','Картинка загрузилась; alt описывает смысл изображения.','Переход туда и обратно работает из файлов, не только в редакторе.'],
 ['Ikkala sahifa va papkalar ko‘rsatilgan tuzilishda mavjud.','Rasm yuklandi; alt rasm maʼnosini tasvirlaydi.','Fayllarda ikki tomonga o‘tish ishlaydi.'],
 '<h1>Our course</h1>\n<img src="images/course.svg" width="220" alt="Learning Universe course emblem">\n<p><a href="pages/about.html">About the course</a></p>', topics=['media-img','media-paths'])
# Adapted from the colleague-authorized Evol table target. Border moved to CSS; no legacy mark dependency.
FINANCIAL='''<table>
  <caption>Report</caption>
  <thead>
    <tr><th rowspan="2">Item</th><th colspan="4">Quarters</th><th rowspan="2">Total</th></tr>
    <tr><th>Q1</th><th>Q2</th><th>Q3</th><th>Q4</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">Income</th><td>500 000</td><td>100 000</td><td>300 000</td><td>100 000</td><td>1 000 000</td></tr>
    <tr><th scope="row">Costs</th><td>200 000</td><td>150 000</td><td>100 000</td><td>50 000</td><td>500 000</td></tr>
  </tbody>
</table>'''
task(5,'html-task-table','Финансовая таблица','Moliyaviy jadval',
 'Воспроизведите таблицу коллеги Evol: подпись, два ряда заголовков, кварталы и две строки данных. Item и Total объединяют два ряда; Quarters объединяет четыре столбца. Сохраните значения и проверьте суммы. Для наглядных границ уже дан CSS: сейчас ваша задача — структура HTML.',
 'Evol hamkasbimiz jadvalini takrorlang: nom, ikki qator sarlavha, kvartallar va ikki maʼlumot qatori. Item va Total ikki qatorni; Quarters to‘rt ustunni birlashtiradi. Qiymatlarni saqlab yig‘indilarni tekshiring. Ko‘rinadigan chegaralar uchun CSS berilgan: hozirgi vazifa HTML tuzilmasidir.',
 'rowspan и colspan задают ячейке th/td. Под объединённой ячейкой не создавайте лишнюю ячейку. caption — внутри table.',
 'rowspan va colspan th/td katakka beriladi. Birlashtirilgan katak ostida ortiqcha katak yaratmang. caption table ichida bo‘ladi.',
 ['caption находится внутри table.','Есть colspan="4" и два rowspan="2".','Каждая строка данных имеет шесть ячеек; суммы 1 000 000 и 500 000.'],
 ['caption table ichida.','colspan="4" va ikkita rowspan="2" bor.','Har maʼlumot qatorida olti katak; yig‘indilar 1 000 000 va 500 000.'],
 FINANCIAL, 'table { border-collapse: collapse; }\nth, td { border: 1px solid #444; padding: 6px; }',
 starter='<table>\n  <caption></caption>\n  <thead></thead>\n  <tbody></tbody>\n</table>', starter_css='table { border-collapse: collapse; }\nth, td { border: 1px solid #444; padding: 6px; }', topics=['table-table','table-caption','table-th','table-spans'])
FORM='''<form>
  <p><label for="name">Name</label><br><input id="name" name="name" required></p>
  <p><label for="email">Email</label><br><input id="email" name="email" type="email" required></p>
  <p><label for="course">Course</label><br><select id="course" name="course"><option>HTML</option><option>Python</option></select></p>
  <p><label for="message">Message</label><br><textarea id="message" name="message" rows="3"></textarea></p>
  <p><label><input type="checkbox" name="consent" required> I agree</label></p>
  <button type="submit">Send</button>
</form>'''
task(6,'html-task-form','Заявка на курс','Kursga ariza',
 'Повторите форму заявки: имя, email, выбор курса, сообщение, согласие и кнопка отправки. Каждое поле должно иметь label и name. Имя, email и согласие обязательны. В preview отправка отключена; в отдельном файле проверьте пустые поля и некорректный email. Серверную обработку здесь не создаём.',
 'Ariza formasini takrorlang: ism, email, kurs tanlash, xabar, rozilik va yuborish tugmasi. Har bir maydonda label va name bo‘lsin. Ism, email va rozilik majburiy. Previewda yuborish o‘chirilgan; alohida faylda bo‘sh maydonlar va noto‘g‘ri emailni tekshiring. Bu yerda server ishlovi yaratilmaydi.',
 'for у label совпадает с id поля. name задаёт имя отправляемого значения. required не заменяет серверную валидацию.',
 'Labelning fori maydon idsi bilan mos. name yuboriladigan qiymat nomini belgilaydi. required server tekshiruvini almashtirmaydi.',
 ['Клик по подписи фокусирует соответствующее поле.','У всех полей name, у обязательных required.','email имеет type="email"; кнопка имеет type="submit".'],
 ['Yozuv bosilganda tegishli maydon fokuslanadi.','Barcha maydonlarda name, majburiylarida required bor.','email type="email"; tugma type="submit"ga ega.'],
 FORM, topics=['form-form','form-label','form-input','form-select','form-textarea'])
task(7,'css-task-connect','Подключите CSS','CSSni ulang',
 'Создайте index.html и styles.css рядом. Подключите styles.css через link в head. Повторите образец: Hello World оранжевым на тёмном фоне. Встроенный редактор применяет CSS автоматически; связь файлов проверьте в своей папке.',
 'index.html va styles.cssni yonma-yon yarating. styles.cssni headdagi link bilan ulang. Namunani takrorlang: to‘q fonda to‘q sariq Hello World. Ichki muharrir CSSni avtomatik qo‘llaydi; fayllar bog‘lanishini o‘z papkangizda tekshiring.',
 'В head: <link rel="stylesheet" href="styles.css">. Фон назначьте body, цвет — h1. Это тот же базовый приём, что в первой задаче CSS Evol.',
 'Headda: <link rel="stylesheet" href="styles.css">. Fonni bodyga, rangni h1ga bering. Bu Evolning birinchi CSS mashqidagi asosiy usul.',
 ['styles.css подключён относительным путём.','body имеет фон #222, h1 — цвет #ff9b64.','После изменения CSS и обновления браузера цвет меняется.'],
 ['styles.css nisbiy yo‘l bilan ulangan.','body foni #222, h1 rangi #ff9b64.','CSS o‘zgartirilib brauzer yangilanganda rang o‘zgaradi.'],
 '<h1>Hello World</h1>', 'body { background-color: #222; }\nh1 { color: #ff9b64; }', starter='<h1>Hello World</h1>', topics=['basics-rule','color-color','color-background'])
CARD='<article class="card"><h2>HTML course</h2><p>Learn to build clear pages.</p><a href="#start">Start learning</a></article>'
task(8,'css-task-selectors','Точный селектор','Aniq selektor',
 'Сделайте только второй абзац фиолетовым с левой границей и внутренним отступом. Первый и третий должны сохранить обычный цвет. Используйте класс note; не меняйте порядок HTML и не добавляйте inline-style.',
 'Faqat ikkinchi abzatsni binafsha rangga, chap chegara va ichki masofaga ega qiling. Birinchi va uchinchisi oddiy rangda qolsin. note klassidan foydalaning; HTML tartibini o‘zgartirmang va inline-style qo‘shmang.',
 '.note выбирает класс. Если p и .note задают color, класс специфичнее. Не нужен !important.',
 '.note klassni tanlaydi. p va .note color bersa, klass spetsifikroq. !important kerak emas.',
 ['Только второй абзац оформлен как note.','Селектор .note использует точку.','Нет inline-style и !important.'],
 ['Faqat ikkinchi abzats note sifatida bezatilgan.','.note selektorida nuqta bor.','Inline-style va !important yo‘q.'],
 '<p>First paragraph</p><p class="note">Important note</p><p>Last paragraph</p>',
 '.note { color: #654296; border-left: 4px solid #654296; padding: 12px; background: #eee4ff; }',
 starter='<p>First paragraph</p>\n<p class="note">Important note</p>\n<p>Last paragraph</p>', topics=['basics-selectors','basics-cascade'])
task(9,'css-task-colors','Цветная карточка','Rangli karta',
 'Повторите карточку: фон #eee4ff, основной текст #30243d, ссылка #55317c. Добавьте 20px внутреннего отступа. Фон страницы оставьте белым. Не используйте opacity на всей карточке.',
 'Kartani takrorlang: fon #eee4ff, asosiy matn #30243d, havola #55317c. 20px ichki masofa qo‘shing. Sahifa foni oq qolsin. Butun kartaga opacity ishlatmang.',
 'color наследуется, background-color — нет. Прозрачность родителя сделает бледным и текст.',
 'color meros bo‘ladi, background-color yo‘q. Ota shaffofligi matnni ham xiralashtiradi.',
 ['Фон и цвета соответствуют образцу.','Внутренний отступ 20px.','Текст остаётся непрозрачным и читаемым.'],
 ['Fon va ranglar namunaga mos.','Ichki masofa 20px.','Matn shaffoflashmagan va o‘qiladi.'], CARD,
 '.card { background-color: #eee4ff; color: #30243d; padding: 20px; }\n.card a { color: #55317c; }', starter=CARD, topics=['color-color','color-background','color-opacity'])
task(10,'css-task-type','Читаемый текст','O‘qilishi qulay matn',
 'Оформите карточку: Georgia с запасным serif, основной текст 18px с line-height:1.6, заголовок 28px/700, ссылка подчёркнута. Не задавайте фиксированную высоту: текст должен помещаться и при увеличении масштаба.',
 'Kartani bezating: zaxira serif bilan Georgia, asosiy matn 18px va line-height:1.6, sarlavha 28px/700, havola tagiga chiziq. Qatʼiy balandlik bermang: masshtab kattalashganda ham matn sig‘sin.',
 'font-size задаёт размер, line-height — высоту строки. Не путайте line-height с margin между абзацами.',
 'font-size o‘lchamni, line-height satr balandligini belgilaydi. line-heightni abzatslar orasidagi margin bilan adashtirmang.',
 ['Задан запасной serif.','Размеры 18px и 28px; line-height без единицы 1.6.','При масштабе 200% текст не обрезается.'],
 ['Zaxira serif berilgan.','O‘lchamlar 18px va 28px; birliksiz line-height 1.6.','200% masshtabda matn qirqilmaydi.'], CARD,
 '.card { font-family: Georgia, serif; font-size: 18px; line-height: 1.6; }\n.card h2 { font-size: 28px; font-weight: 700; }\n.card a { text-decoration: underline; }', starter=CARD, topics=['text-family','text-size','text-weight','text-line'])
task(11,'css-task-box','Блочная модель','Blok modeli',
 'Соберите карточку шириной 300px вместе с padding 20px и border 2px. На узком экране она должна сжиматься до доступной ширины. Внешний отступ сверху/снизу 20px; по горизонтали центрирование. Скругление 12px.',
 'Padding 20px va border 2px bilan jami kengligi 300px karta yarating. Tor ekranda mavjud kenglikkacha qisqarsin. Yuqori/past tashqi masofa 20px; gorizontal markazlash. Yumaloqlik 12px.',
 'box-sizing:border-box включает границу и padding в width; max-width:100% защищает узкий контейнер.',
 'box-sizing:border-box chegara va paddingni widthga kiritadi; max-width:100% tor konteynerni himoya qiladi.',
 ['Внешняя ширина при достаточном месте — 300px.','Есть box-sizing:border-box и max-width:100%.','Углы 12px, margin:20px auto.'],
 ['Joy yetganda tashqi kenglik 300px.','box-sizing:border-box va max-width:100% bor.','Burchaklar 12px, margin:20px auto.'], CARD,
 '.card { box-sizing: border-box; width: 300px; max-width: 100%; padding: 20px; border: 2px solid #654296; margin: 20px auto; border-radius: 12px; background: #eee4ff; }', starter=CARD, topics=['box-sizing','box-width','box-padding','box-margin','box-border','box-radius'])
task(12,'css-task-states','Кнопка: мышь и клавиатура','Tugma: sichqoncha va klaviatura',
 'Создайте кнопку с отступами 12px 20px, белым текстом и фиолетовым фоном. При наведении фон темнее; при Tab появляется оранжевая рамка outline. Фон меняется плавно за 200ms; для reduced-motion отключите переход. Проверьте мышь и клавиатуру.',
 '12px 20px masofa, oq matn va binafsha fonli tugma yarating. Hoverda fon to‘qlashsin; Tabda to‘q sariq outline chiqsin. Fon 200msda silliq o‘zgarsin; reduced-motion uchun o‘tishni o‘chiring. Sichqoncha va klaviaturani tekshiring.',
 'Используйте :hover и :focus-visible. Outline не занимает место как border. Не удаляйте индикацию фокуса.',
 ':hover va :focus-visible ishlating. Outline border kabi joy egallamaydi. Fokus ko‘rsatkichini olib tashlamang.',
 ['Кнопка доступна клавишей Tab.','Hover и фокус различимы.','Переход только background-color; reduced-motion учитывается.'],
 ['Tugmaga Tab bilan o‘tish mumkin.','Hover va fokus ajralib turadi.','Faqat background-color o‘tadi; reduced-motion hisobga olingan.'], '<button type="button">Start learning</button>',
 'button { padding: 12px 20px; color: white; background: #654296; border: 2px solid transparent; transition: background-color 200ms ease; }\nbutton:hover { background: #422466; }\nbutton:focus-visible { outline: 3px solid #d77a25; outline-offset: 3px; }\n@media (prefers-reduced-motion: reduce) { button { transition: none; } }', starter='<button type="button">Start learning</button>', topics=['layout-display','states-hover','states-transition'])
CARDS='<div class="cards"><div class="card">HTML</div><div class="card">CSS</div><div class="card">Python</div></div>'
task(13,'css-task-flex','Три карточки Flexbox','Uchta Flexbox kartasi',
 'Разместите три карточки в ряд по центру контейнера высотой не менее 220px. По поперечной оси тоже центр. Зазор 12px, у карточки padding 16px. На узком экране разрешите перенос, не обрезая карточки. Затем замените row на column и объясните, какая ось изменилась.',
 'Uch kartani kamida 220px baland konteynerda satr bo‘ylab markazlang. Ko‘ndalang o‘qda ham markaz bo‘lsin. Oraliq 12px, karta paddingi 16px. Tor ekranda kartalarni qirqmay keyingi satrga ko‘chiring. Keyin rowni columnga almashtirib qaysi o‘q o‘zgarganini tushuntiring.',
 'display:flex, justify-content и align-items задаются .cards, а не .card. gap задаёт промежутки, flex-wrap разрешает перенос.',
 'display:flex, justify-content va align-items .cardga emas, .cardsga beriladi. gap oraliq beradi, flex-wrap ko‘chirishga ruxsat beradi.',
 ['Flex включён у родителя.','Карточки центрированы по обеим осям.','При ширине 320px все карточки видны, есть wrap и gap:12px.'],
 ['Flex ota elementda yoqilgan.','Kartalar ikkala o‘qda markazlangan.','320px kenglikda barcha kartalar ko‘rinadi, wrap va gap:12px bor.'], CARDS,
 '.cards { display: flex; justify-content: center; align-items: center; flex-wrap: wrap; gap: 12px; min-height: 220px; border: 2px dashed #7960a8; padding: 12px; }\n.card { padding: 16px; background: #eee4ff; border: 1px solid #654296; }', starter=CARDS, topics=['flex-display','flex-justify','flex-align','flex-wrap','flex-gap'])
task(14,'css-task-position','Метка на карточке','Kartadagi belgi',
 'Поставьте метку NEW в правый верхний угол карточки: 8px от верхнего и правого края. Карточка — position:relative, метка — absolute. Оставьте достаточно padding, чтобы метка не закрывала заголовок. Не используйте fixed.',
 'NEW belgisini kartaning yuqori o‘ng burchagiga qo‘ying: yuqori va o‘ng chetdan 8px. Karta position:relative, belgi absolute. Belgi sarlavhani yopmasligi uchun yetarli padding qoldiring. Fixed ishlatmang.',
 'Ближайший позиционированный предок задаёт содержащий блок для absolute. Метка не должна уезжать к углу страницы.',
 'Eng yaqin joylashtirilgan ajdod absolute uchun tutuvchi blokni belgilaydi. Belgi sahifa burchagiga ketmasin.',
 ['Родитель relative, метка absolute.','top/right по 8px, контент не перекрыт.','При изменении ширины метка остаётся на карточке.'],
 ['Ota relative, belgi absolute.','top/right 8pxdan, mazmun yopilmagan.','Kenglik o‘zgarganda belgi kartada qoladi.'],
 '<article class="card"><span class="badge">NEW</span><h2>HTML course</h2><p>First lesson</p></article>',
 '.card { position: relative; padding: 48px 20px 20px; min-height: 140px; background: #eee4ff; }\n.badge { position: absolute; top: 8px; right: 8px; padding: 4px 8px; background: #654296; color: white; }',
 starter='<article class="card"><span class="badge">NEW</span><h2>HTML course</h2><p>First lesson</p></article>', topics=['layout-position','layout-z-index'])
task(15,'css-task-responsive','Одна и две колонки','Bir va ikki ustun',
 'Соберите каталог карточек. По умолчанию одна колонка; от ширины 560px внутри примера — две одинаковые колонки. Gap 12px, padding карточек 16px. Проверьте 320px и 640px в собственном браузере. Ни текст, ни карточки не должны выходить за контейнер.',
 'Kartalar katalogini tuzing. Odatda bir ustun; namuna ichida 560pxdan boshlab ikkita teng ustun. Gap 12px, karta paddingi 16px. O‘z brauzeringizda 320px va 640pxni tekshiring. Matn ham, kartalar ham konteynerdan chiqmasin.',
 'Начните с grid-template-columns:1fr. В min-width:560px задайте repeat(2,minmax(0,1fr)). Порог относится к viewport iframe.',
 'grid-template-columns:1frdan boshlang. min-width:560pxda repeat(2,minmax(0,1fr)) yozing. Chegara iframe viewportiga tegishli.',
 ['На 320px одна колонка.','На 640px две колонки.','Нет горизонтального переполнения и фиксированного большого min-width.'],
 ['320pxda bitta ustun.','640pxda ikkita ustun.','Gorizontal toshish va katta qatʼiy min-width yo‘q.'], CARDS,
 '.cards { display: grid; grid-template-columns: 1fr; gap: 12px; }\n.card { min-width: 0; padding: 16px; background: #eee4ff; overflow-wrap: anywhere; }\n@media (min-width: 560px) { .cards { grid-template-columns: repeat(2, minmax(0, 1fr)); } }', starter=CARDS, topics=['responsive-media','box-width','layout-grid'])
task(16,'css-task-project','Мини-сайт: курс и заявка','Mini sayt: kurs va ariza',
 'Объедините пройденное: семантические header/main/footer, карточка курса, преимущества списком и форма заявки. До 640px — одна колонка, от 640px — описание рядом с формой. Ограничьте общую ширину 960px, используйте box-sizing, читаемые шрифты, видимый фокус и подписи полей. Форма не должна отправлять реальные данные из preview.',
 'O‘tilganlarni birlashtiring: semantik header/main/footer, kurs kartasi, afzalliklar ro‘yxati va ariza formasi. 640pxgacha bir ustun, 640pxdan tavsif forma yonida. Umumiy kenglikni 960px bilan cheklang, box-sizing, o‘qilishi qulay shriftlar, ko‘rinadigan fokus va maydon yozuvlarini ishlating. Previewdan haqiqiy maʼlumot yuborilmasin.',
 'Сначала правильный HTML, затем mobile-first CSS. На широком экране grid задайте 1fr 1fr. Поля width:100% должны включать padding.',
 'Avval to‘g‘ri HTML, keyin mobile-first CSS. Keng ekranda gridga 1fr 1fr bering. width:100% maydonlar paddingni o‘z ichiga olsin.',
 ['Есть header/main/footer и один h1.','Форма имеет label/name/required; фокус видим.','На 320px одна колонка, на 800px две; контент не обрезается.','В отдельном проекте созданы index.html и styles.css, пути работают.'],
 ['header/main/footer va bitta h1 bor.','Formada label/name/required bor; fokus ko‘rinadi.','320pxda bir, 800pxda ikki ustun; mazmun qirqilmaydi.','Alohida loyihada index.html va styles.css yaratilgan, yo‘llar ishlaydi.'],
 '<header><h1>Learning Universe</h1><p>Your first web course</p></header><main class="layout"><article class="card"><h2>HTML + CSS</h2><ul><li>Structure</li><li>Readable design</li><li>Responsive pages</li></ul></article><section class="card"><h2>Join the course</h2>'+FORM+'</section></main><footer><p>Samarkand · Learning Universe</p></footer>',
 '* { box-sizing: border-box; }\nbody { margin: 0; font-family: sans-serif; color: #30243d; }\nheader, main, footer { width: 100%; max-width: 960px; margin: auto; padding: 16px; }\n.layout { display: grid; grid-template-columns: 1fr; gap: 16px; }\n.card { min-width: 0; padding: 20px; border-radius: 12px; background: #eee4ff; }\ninput:not([type="checkbox"]), select, textarea { width: 100%; padding: 8px; }\nbutton { padding: 12px; background: #654296; color: white; border: 0; }\n:focus-visible { outline: 3px solid #d77a25; outline-offset: 2px; }\n@media (min-width: 640px) { .layout { grid-template-columns: 1fr 1fr; } }',
 topics=['responsive-media','layout-grid','states-hover'])
