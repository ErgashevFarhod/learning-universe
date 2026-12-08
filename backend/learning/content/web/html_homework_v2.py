"""2026-11-14 owner-approved homework redesign, Evol-style.

Each task is a realistic mini page: a short statement of what the finished page
must contain (no step-by-step recipe), a visual sample, and a «Помощь» list of
the tags the student will need. Tags are stored in the instructions block hint.
Only lessons listed in REDESIGNED are replaced; others keep html_homework.py.
"""
from .html_practice import TABLE, task


def hw(ru, uz, ru_steps, uz_steps, html, tags, css=''):
    data = task(ru, uz, ru_steps, uz_steps, html, css)
    data['tags'] = tags.replace('table ', 'table border ', 1) if tags.startswith('table ') else tags
    return data


DOCUMENT = (
    hw('Визитка IT-школы', 'IT-maktab vizitkasi',
       ('Сверстайте визитку школы Code Lab: название, короткий девиз и два раздела — Courses и Contacts.',
        'В каждом разделе по одному абзацу. Текст возьмите из образца.'),
       ('Code Lab maktabi vizitkasini yarating: nom, qisqa shior va ikkita bo‘lim — Courses va Contacts.',
        'Har bo‘limda bittadan abzats. Matnni namunadan oling.'),
       '<h1>Code Lab</h1>\n<p>Learn to build websites.</p>\n<h2>Courses</h2>\n<p>HTML, CSS, Python and Django.</p>\n'
       '<h2>Contacts</h2>\n<p>Phone: +998 90 123 45 67</p>',
       'h1 h2 p'),
    hw('Рецепт зелёного чая', 'Ko‘k choy retsepti',
       ('Сделайте страницу рецепта Green Tea. Под названием — одно предложение о чае.',
        'Дальше два раздела: Ingredients и Steps. Каждый ингредиент и каждый шаг — отдельный абзац.'),
       ('Green Tea retsepti sahifasini yarating. Nom tagida choy haqida bitta gap.',
        'Keyin ikkita bo‘lim: Ingredients va Steps. Har bir masalliq va har bir qadam — alohida abzats.'),
       '<h1>Green Tea</h1>\n<p>A warm drink for a cold day.</p>\n<h2>Ingredients</h2>\n<p>1 spoon of green tea</p>\n'
       '<p>1 cup of hot water</p>\n<h2>Steps</h2>\n<p>Put the tea in a cup.</p>\n<p>Add hot water and wait 3 minutes.</p>',
       'h1 h2 p'),
    hw('Новость на сайте школы', 'Maktab saytidagi yangilik',
       ('Сверстайте новость School Robot Wins. Под заголовком — дата обычным абзацем.',
        'У новости два подраздела уровня h2: The Contest и The Team. В разделе The Team есть ещё уровень ниже — h3 Our Coach.',
        'Подберите уровни заголовков так, чтобы по ним был понятен план новости.'),
       ('School Robot Wins yangiligini yarating. Sarlavha tagida — oddiy abzatsda sana.',
        'Yangilikda h2 darajasidagi ikkita bo‘lim bor: The Contest va The Team. The Team ichida yana bir past daraja — h3 Our Coach.',
        'Sarlavha darajalarini yangilik rejasi tushunarli bo‘ladigan qilib tanlang.'),
       '<h1>School Robot Wins</h1>\n<p>May 12, 2026</p>\n<h2>The Contest</h2>\n<p>Twenty schools came to the city contest.</p>\n'
       '<h2>The Team</h2>\n<p>Four students built the robot.</p>\n<h3>Our Coach</h3>\n<p>Mr. Karimov helped every day.</p>',
       'h1 h2 h3 p'),
    hw('Страница курса с переходом к цене', 'Narxga o‘tish havolali kurs sahifasi',
       ('Сделайте страницу курса Web Basics. Сразу под названием — ссылка See the price.',
        'Ссылка должна переносить к разделу Price внизу страницы. Между ними два раздела: About и Teacher.'),
       ('Web Basics kursi sahifasini yarating. Nom tagida darhol See the price havolasi.',
        'Havola sahifa pastidagi Price bo‘limiga olib borishi kerak. Ular orasida ikkita bo‘lim: About va Teacher.'),
       '<h1>Web Basics</h1>\n<a href="#price">See the price</a>\n<h2>About</h2>\n<p>Make your first site in 8 weeks.</p>\n'
       '<h2>Teacher</h2>\n<p>Lessons with a real web developer.</p>\n<p>Three lessons every week.</p>\n'
       '<h2 id="price">Price</h2>\n<p>50$ per month</p>',
       'h1 h2 p a href id'),
    hw('Мой профиль — страница целиком', 'Mening profilim — to‘liq sahifa',
       ('Создайте файл profile.html с полным каркасом: DOCTYPE, html с lang="en", head с meta charset и title My profile.',
        'В body: ваше имя, абзац о себе, ссылка My hobby, которая ведёт к разделу Hobby внизу, и сам этот раздел.',
        'В образце видна только часть body. Проверьте, что название My profile появилось на вкладке браузера.'),
       ('To‘liq tuzilmali profile.html fayl yarating: DOCTYPE, lang="en" bilan html, meta charset va My profile title bor head.',
        'body ichida: ismingiz, o‘zingiz haqingizda abzats, pastdagi Hobby bo‘limiga olib boradigan My hobby havolasi va shu bo‘limning o‘zi.',
        'Namunada faqat body qismi ko‘rinadi. My profile nomi brauzer varag‘ida chiqqanini tekshiring.'),
       '<h1>Ali Valiev</h1>\n<p>I am a student. I learn HTML.</p>\n<a href="#hobby">My hobby</a>\n'
       '<h2>About me</h2>\n<p>I live in Tashkent.</p>\n<h2 id="hobby">Hobby</h2>\n<p>I play chess.</p>',
       '!DOCTYPE html head meta title body h1 h2 p a href id'),
)


STRUCTURE = (
    hw('Меню школьной столовой', 'Maktab oshxonasi menyusi',
       ('Сверстайте меню School Lunch на два дня: Monday и Tuesday.',
        'Под каждым днём — маркированный список из трёх блюд. Дни разделите горизонтальной линией.'),
       ('School Lunch menyusini ikki kunga yarating: Monday va Tuesday.',
        'Har bir kun tagida — uchta taomdan iborat belgili ro‘yxat. Kunlarni gorizontal chiziq bilan ajrating.'),
       '<h1>School Lunch</h1>\n<h2>Monday</h2>\n<ul>\n  <li>Rice with chicken</li>\n  <li>Salad</li>\n  <li>Apple juice</li>\n</ul>\n<hr>\n'
       '<h2>Tuesday</h2>\n<ul>\n  <li>Soup</li>\n  <li>Bread</li>\n  <li>Green tea</li>\n</ul>',
       'h1 h2 ul li hr'),
    hw('Как посадить дерево', 'Daraxtni qanday ekish kerak',
       ('Напишите инструкцию How to Plant a Tree из четырёх шагов по порядку.',
        'У второго шага есть свой маленький список: что взять с собой. Он должен быть внутри этого шага.'),
       ('How to Plant a Tree yo‘riqnomasini tartib bilan to‘rt qadamda yozing.',
        'Ikkinchi qadamning o‘z kichik ro‘yxati bor: o‘zingiz bilan nima olish kerak. U shu qadam ichida bo‘lishi kerak.'),
       '<h1>How to Plant a Tree</h1>\n<ol>\n  <li>Choose a sunny place.</li>\n  <li>Take your tools:\n    <ul>\n      <li>a shovel</li>\n      <li>a bucket of water</li>\n    </ul>\n  </li>\n'
       '  <li>Dig a hole and put the tree in it.</li>\n  <li>Water the tree every day.</li>\n</ol>',
       'h1 ol ul li'),
    hw('Топ фильмов недели', 'Haftaning eng yaxshi filmlari',
       ('Сделайте рейтинг Top Movies из двух частей: Gold (места 1–3) и Silver (места 4–5).',
        'Нумерация во второй части должна продолжиться с 4, а не начаться заново.'),
       ('Ikki qismli Top Movies reytingini yarating: Gold (1–3-o‘rinlar) va Silver (4–5-o‘rinlar).',
        'Ikkinchi qismda raqamlash qaytadan boshlanmasdan, 4 dan davom etishi kerak.'),
       '<h1>Top Movies</h1>\n<h2>Gold</h2>\n<ol>\n  <li>The Lion King</li>\n  <li>Toy Story</li>\n  <li>Cars</li>\n</ol>\n'
       '<h2>Silver</h2>\n<ol start="4">\n  <li>Frozen</li>\n  <li>Up</li>\n</ol>',
       'h1 h2 ol li start'),
    hw('Вики-статья с оглавлением', 'Mundarijali viki-maqola',
       ('Сверстайте статью Cats: сразу под названием — оглавление из трёх ссылок на разделы Food, Sleep и Games.',
        'Каждая ссылка переносит к своему разделу. В конце статьи — ссылка Back to top, которая возвращает к названию.'),
       ('Cats maqolasini yarating: nom tagida darhol Food, Sleep va Games bo‘limlariga uchta havoladan iborat mundarija.',
        'Har bir havola o‘z bo‘limiga olib boradi. Maqola oxirida nomga qaytaradigan Back to top havolasi bo‘lsin.'),
       '<h1 id="top">Cats</h1>\n<ol>\n  <li><a href="#food">Food</a></li>\n  <li><a href="#sleep">Sleep</a></li>\n  <li><a href="#games">Games</a></li>\n</ol>\n'
       '<h2 id="food">Food</h2>\n<p>Cats like fish and meat.</p>\n<h2 id="sleep">Sleep</h2>\n<p>A cat sleeps 15 hours a day.</p>\n'
       '<h2 id="games">Games</h2>\n<p>Cats love to play with a ball.</p>\n<a href="#top">Back to top</a>',
       'h1 h2 p ol li a href id'),
    hw('Карточка контакта', 'Aloqa kartochkasi',
       ('Соберите карточку контакта в одном div: имя заголовком, адрес в одном абзаце на трёх строках, затем линия и телефон.',
        'Строки адреса переносите без новых абзацев. Перед div оставьте комментарий Contact card — в результате его быть не должно.'),
       ('Aloqa kartochkasini bitta div ichida yig‘ing: ism sarlavha bilan, manzil bitta abzatsda uch qatorda, keyin chiziq va telefon.',
        'Manzil qatorlarini yangi abzatssiz ko‘chiring. div dan oldin Contact card izohini qoldiring — natijada u ko‘rinmasligi kerak.'),
       '<!-- Contact card -->\n<div>\n  <h2>Aziza Karimova</h2>\n  <p>Navoi Street 5<br>Tashkent<br>Uzbekistan</p>\n  <hr>\n  <p>+998 90 765 43 21</p>\n</div>',
       'div h2 p br hr <!--…-->'),
)

PATHS = (
    hw('Страница учебника физики', 'Fizika darsligi sahifasi',
       ('Сверстайте страницу Physics Notes с тремя правилами: формула E = mc² (двойка сверху), формула воды H₂O (двойка снизу) и скорость 10 m/s².',
        'Название закона сделайте важным, одно слово выделите ударением, а под всем — мелкое примечание.'),
       ('Uchta qoidali Physics Notes sahifasini yarating: E = mc² formulasi (ikki yuqorida), suv formulasi H₂O (ikki pastda) va 10 m/s² tezlanish.',
        'Qonun nomini muhim qiling, bitta so‘zni urg‘u bilan ajrating, hammasining tagida esa mayda izoh bo‘lsin.'),
       '<h1>Physics Notes</h1>\n<p><strong>Einstein law:</strong> E = mc<sup>2</sup></p>\n<p>Water is H<sub>2</sub>O.</p>\n'
       '<p>The car speeds up by 10 m/s<sup>2</sup>. It is <em>very</em> fast.</p>\n<p><small>Read page 12 for more.</small></p>',
       'h1 p strong em sub sup small'),
    hw('Галерея проекта', 'Loyiha galereyasi',
       ('Вы работаете в файле pages/gallery.html, картинка лежит в images/course.svg в корне проекта.',
        'Покажите одну и ту же картинку дважды: маленькую (ширина 80) и большую (ширина 160), у каждой свой alt. Внизу — ссылка Home на index.html в корне.'),
       ('Siz pages/gallery.html faylida ishlayapsiz, rasm loyiha ildizidagi images/course.svg da turibdi.',
        'Bitta rasmni ikki marta ko‘rsating: kichik (kengligi 80) va katta (kengligi 160), har birining o‘z alt matni bo‘lsin. Pastda — ildizdagi index.html ga Home havolasi.'),
       '<h1>Gallery</h1>\n<img src="../images/course.svg" alt="Small planet" width="80">\n<img src="../images/course.svg" alt="Big planet" width="160">\n'
       '<p><a href="../index.html">Home</a></p>',
       'h1 img src ../ alt width a href'),
    hw('Шпаргалка по тегам', 'Teglar bo‘yicha shpargalka',
       ('Сделайте шпаргалку HTML Cheat Sheet: список, где каждый пункт — имя тега и что он делает, например: h1 — main heading.',
        'Самое важное слово в каждом пункте выделите маркером. Внизу — год мелким текстом.'),
       ('HTML Cheat Sheet shpargalkasini yarating: har bir band — teg nomi va u nima qilishi, masalan: h1 — main heading.',
        'Har banddagi eng muhim so‘zni marker bilan ajrating. Pastda — yil mayda matn bilan.'),
       '<h1>HTML Cheat Sheet</h1>\n<ul>\n  <li>h1 — <mark>main</mark> heading</li>\n  <li>p — <mark>paragraph</mark></li>\n  <li>a — <mark>link</mark></li>\n</ul>\n'
       '<p><small>2026</small></p>',
       'h1 ul li mark small'),
    hw('Полезные ссылки', 'Foydali havolalar',
       ('Соберите страницу Useful Links из двух списков: Our Site и Other Sites.',
        'Ссылки на свои страницы (pages/about.html, images/course.svg) открываются в той же вкладке. Ссылки на чужие сайты — в новой вкладке.'),
       ('Ikki ro‘yxatli Useful Links sahifasini yarating: Our Site va Other Sites.',
        'O‘z sahifalaringizga havolalar (pages/about.html, images/course.svg) shu oynada ochiladi. Boshqa saytlarga havolalar — yangi oynada.'),
       '<h1>Useful Links</h1>\n<h2>Our Site</h2>\n<ul>\n  <li><a href="pages/about.html">About us</a></li>\n  <li><a href="images/course.svg">Our logo</a></li>\n</ul>\n'
       '<h2>Other Sites</h2>\n<ul>\n  <li><a href="https://www.w3schools.com" target="_blank">W3Schools</a></li>\n  <li><a href="https://developer.mozilla.org" target="_blank">MDN</a></li>\n</ul>',
       'h1 h2 ul li a href target'),
    hw('Блог: страница из блоков', 'Blog: bloklardan sahifa',
       ('Сверстайте страницу блога My Travel Blog из семантических блоков: шапка с названием и меню из двух ссылок-якорей, main с двумя разделами, подвал.',
        'В каждом разделе — заголовок, абзац и картинка images/course.svg шириной 100. В подвале — мелкий текст с годом.'),
       ('My Travel Blog sahifasini semantik bloklardan yarating: nom va ikkita langar havolali menyuga ega sarlavha qismi, ikki bo‘limli main, pastki qism.',
        'Har bo‘limda — sarlavha, abzats va kengligi 100 bo‘lgan images/course.svg rasmi. Pastki qismda — yil bilan mayda matn.'),
       '<header>\n  <h1>My Travel Blog</h1>\n  <nav>\n    <a href="#samarkand">Samarkand</a>\n    <a href="#bukhara">Bukhara</a>\n  </nav>\n</header>\n<main>\n'
       '  <section id="samarkand">\n    <h2>Samarkand</h2>\n    <p>The blue city.</p>\n    <img src="images/course.svg" alt="Samarkand" width="100">\n  </section>\n'
       '  <section id="bukhara">\n    <h2>Bukhara</h2>\n    <p>The old city.</p>\n    <img src="images/course.svg" alt="Bukhara" width="100">\n  </section>\n</main>\n'
       '<footer>\n  <p><small>2026 My Travel Blog</small></p>\n</footer>',
       'header nav main section footer h1 h2 p img a small'),
)

TABLES = (
    hw('Финансовый отчёт', 'Moliyaviy hisobot',
       ('Сверстайте таблицу Money Report с названием над таблицей.',
        'Шапка: Item, Q1, Q2, Q3, Q4, Total. Две строки данных: Income и Expenses — числа возьмите из образца.'),
       ('Jadval ustida nomi bor Money Report jadvalini yarating.',
        'Sarlavha qatori: Item, Q1, Q2, Q3, Q4, Total. Ikkita maʼlumot qatori: Income va Expenses — sonlarni namunadan oling.'),
       '<table>\n  <caption>Money Report</caption>\n  <thead>\n    <tr><th>Item</th><th>Q1</th><th>Q2</th><th>Q3</th><th>Q4</th><th>Total</th></tr>\n  </thead>\n'
       '  <tbody>\n    <tr><td>Income</td><td>500</td><td>100</td><td>300</td><td>100</td><td>1000</td></tr>\n'
       '    <tr><td>Expenses</td><td>200</td><td>150</td><td>100</td><td>50</td><td>500</td></tr>\n  </tbody>\n</table>',
       'table caption thead tbody tr th td', TABLE),
    hw('Результаты футбольного турнира', 'Futbol turniri natijalari',
       ('Сделайте таблицу турнира: Team, Wins, Points — четыре команды.',
        'Последняя строка — итог Total games: 12. Она лежит в tfoot и одна ячейка занимает всю ширину таблицы.'),
       ('Turnir jadvalini yarating: Team, Wins, Points — to‘rtta jamoa.',
        'Oxirgi qator — Total games: 12 yakuni. U tfoot ichida va bitta katak jadvalning butun kengligini egallaydi.'),
       '<table>\n  <thead>\n    <tr><th>Team</th><th>Wins</th><th>Points</th></tr>\n  </thead>\n  <tbody>\n'
       '    <tr><td>Lions</td><td>5</td><td>15</td></tr>\n    <tr><td>Tigers</td><td>4</td><td>12</td></tr>\n'
       '    <tr><td>Eagles</td><td>2</td><td>6</td></tr>\n    <tr><td>Sharks</td><td>1</td><td>3</td></tr>\n  </tbody>\n'
       '  <tfoot>\n    <tr><td colspan="3">Total games: 12</td></tr>\n  </tfoot>\n</table>',
       'table thead tbody tfoot tr th td colspan', TABLE),
    hw('Расписание уроков на два дня', 'Ikki kunlik dars jadvali',
       ('Сделайте расписание: колонки Day, Time, Subject. В понедельник три урока, во вторник два.',
        'Название дня пишется один раз и занимает по высоте все строки своего дня.'),
       ('Dars jadvalini yarating: Day, Time, Subject ustunlari. Dushanbada uchta dars, seshanbada ikkita.',
        'Kun nomi bir marta yoziladi va balandligi bo‘yicha o‘z kunining barcha qatorlarini egallaydi.'),
       '<table>\n  <tr><th>Day</th><th>Time</th><th>Subject</th></tr>\n'
       '  <tr><td rowspan="3">Monday</td><td>9:00</td><td>Math</td></tr>\n  <tr><td>10:00</td><td>English</td></tr>\n  <tr><td>11:00</td><td>Art</td></tr>\n'
       '  <tr><td rowspan="2">Tuesday</td><td>9:00</td><td>History</td></tr>\n  <tr><td>10:00</td><td>Music</td></tr>\n</table>',
       'table tr th td rowspan', TABLE),
    hw('Прайс-лист кофейни', 'Qahvaxona narxlari',
       ('Сверстайте прайс-лист Coffee Prices с двухэтажной шапкой.',
        'Ячейка Drink занимает обе строки шапки. Над колонками Small и Large стоит общая ячейка Price. Ниже — три напитка с ценами.'),
       ('Ikki qavatli sarlavhali Coffee Prices narxlar ro‘yxatini yarating.',
        'Drink katagi sarlavhaning ikkala qatorini egallaydi. Small va Large ustunlari ustida umumiy Price katagi turadi. Pastda — narxli uchta ichimlik.'),
       '<table>\n  <caption>Coffee Prices</caption>\n  <thead>\n    <tr><th rowspan="2">Drink</th><th colspan="2">Price</th></tr>\n    <tr><th>Small</th><th>Large</th></tr>\n  </thead>\n'
       '  <tbody>\n    <tr><td>Latte</td><td>3$</td><td>4$</td></tr>\n    <tr><td>Tea</td><td>1$</td><td>2$</td></tr>\n    <tr><td>Cocoa</td><td>2$</td><td>3$</td></tr>\n  </tbody>\n</table>',
       'table caption thead tbody tr th td rowspan colspan', TABLE),
    hw('Журнал оценок', 'Baholar jurnali',
       ('Сделайте журнал Class Marks: Student, Math, English, Art — четыре ученика.',
        'Лучшую оценку в каждой колонке сделайте важной. В подвале таблицы — строка Class average, где подпись занимает одну ячейку, а средние оценки — по одной на предмет.'),
       ('Class Marks jurnalini yarating: Student, Math, English, Art — to‘rtta o‘quvchi.',
        'Har ustundagi eng yaxshi bahoni muhim qiling. Jadval pastida — Class average qatori: yozuv bitta katakda, o‘rtacha baholar esa har fanga bittadan.'),
       '<table>\n  <thead>\n    <tr><th>Student</th><th>Math</th><th>English</th><th>Art</th></tr>\n  </thead>\n  <tbody>\n'
       '    <tr><td>Ali</td><td><strong>5</strong></td><td>4</td><td>3</td></tr>\n    <tr><td>Malika</td><td>4</td><td><strong>5</strong></td><td>4</td></tr>\n'
       '    <tr><td>Timur</td><td>3</td><td>4</td><td><strong>5</strong></td></tr>\n    <tr><td>Lola</td><td>4</td><td>3</td><td>4</td></tr>\n  </tbody>\n'
       '  <tfoot>\n    <tr><td>Class average</td><td>4</td><td>4</td><td>4</td></tr>\n  </tfoot>\n</table>',
       'table thead tbody tfoot tr th td strong', TABLE),
)

FIELDS = (
    hw('Регистрация на марафон', 'Marafonga ro‘yxatdan o‘tish',
       ('Сверстайте форму City Run: имя, почта и возраст. Все три поля обязательные.',
        'Возраст — только число от 12 до 80. У каждого поля подпись, по клику на которую курсор встаёт в поле. Внизу — кнопка Register.'),
       ('City Run formasini yarating: ism, pochta va yosh. Uchala maydon ham majburiy.',
        'Yosh — faqat 12 dan 80 gacha son. Har bir maydonning yozuvi bor, uni bosganda kursor maydonga tushadi. Pastda — Register tugmasi.'),
       '<h1>City Run</h1>\n<form>\n  <p>\n    <label for="name">Name</label>\n    <input type="text" id="name" name="name" required>\n  </p>\n'
       '  <p>\n    <label for="email">Email</label>\n    <input type="email" id="email" name="email" required>\n  </p>\n'
       '  <p>\n    <label for="age">Age</label>\n    <input type="number" id="age" name="age" min="12" max="80" required>\n  </p>\n'
       '  <button type="submit">Register</button>\n</form>',
       'form p label for input type id name required min max button'),
    hw('Форма обратной связи', 'Fikr-mulohaza formasi',
       ('Сделайте форму Contact Us: имя, почта и тема письма.',
        'В каждом поле — серая подсказка-пример (например, Your name). Внизу две кнопки: Send отправляет форму, Clear очищает поля.'),
       ('Contact Us formasini yarating: ism, pochta va xat mavzusi.',
        'Har maydonda kulrang namuna-maslahat bo‘lsin (masalan, Your name). Pastda ikkita tugma: Send formani yuboradi, Clear maydonlarni tozalaydi.'),
       '<h1>Contact Us</h1>\n<form>\n  <p>\n    <label for="name">Name</label>\n    <input type="text" id="name" name="name" placeholder="Your name">\n  </p>\n'
       '  <p>\n    <label for="email">Email</label>\n    <input type="email" id="email" name="email" placeholder="you@mail.com">\n  </p>\n'
       '  <p>\n    <label for="topic">Topic</label>\n    <input type="text" id="topic" name="topic" placeholder="Question about the course">\n  </p>\n'
       '  <button type="submit">Send</button>\n  <button type="reset">Clear</button>\n</form>',
       'form label input placeholder button submit reset'),
    hw('Смена пароля', 'Parolni almashtirish',
       ('Сверстайте форму Change Password: старый пароль, новый пароль и повтор нового. Символы скрыты, все поля обязательные.',
        'Внизу две кнопки: Save отправляет форму, а Cancel — обычная кнопка, которая форму не отправляет.'),
       ('Change Password formasini yarating: eski parol, yangi parol va yangisini takrorlash. Belgilar yashirin, hamma maydonlar majburiy.',
        'Pastda ikkita tugma: Save formani yuboradi, Cancel esa formani yubormaydigan oddiy tugma.'),
       '<h1>Change Password</h1>\n<form>\n  <p>\n    <label for="old">Old password</label>\n    <input type="password" id="old" name="old_password" required>\n  </p>\n'
       '  <p>\n    <label for="new">New password</label>\n    <input type="password" id="new" name="new_password" required>\n  </p>\n'
       '  <p>\n    <label for="repeat">Repeat new password</label>\n    <input type="password" id="repeat" name="repeat_password" required>\n  </p>\n'
       '  <button type="submit">Save</button>\n  <button type="button">Cancel</button>\n</form>',
       'form label input password required button type'),
    hw('Заказ пиццы', 'Pitsa buyurtmasi',
       ('Сделайте форму Pizza Order: три пиццы — Margherita, Pepperoni, Veggie. Для каждой поле количества.',
        'Количество от 0 до 10, а по умолчанию уже стоит 1. Внизу кнопка Order.'),
       ('Pizza Order formasini yarating: uchta pitsa — Margherita, Pepperoni, Veggie. Har biriga miqdor maydoni.',
        'Miqdor 0 dan 10 gacha, sukut bo‘yicha esa 1 turadi. Pastda Order tugmasi.'),
       '<h1>Pizza Order</h1>\n<form>\n  <p>\n    <label for="margherita">Margherita</label>\n    <input type="number" id="margherita" name="margherita" min="0" max="10" value="1">\n  </p>\n'
       '  <p>\n    <label for="pepperoni">Pepperoni</label>\n    <input type="number" id="pepperoni" name="pepperoni" min="0" max="10" value="1">\n  </p>\n'
       '  <p>\n    <label for="veggie">Veggie</label>\n    <input type="number" id="veggie" name="veggie" min="0" max="10" value="1">\n  </p>\n'
       '  <button type="submit">Order</button>\n</form>',
       'form label input number min max value button'),
    hw('Читательский билет', 'Kitobxon chiptasi',
       ('Сверстайте форму Library Card: номер билета (число), имя и почта.',
        'Сделайте подписи вторым способом из урока — поле внутри label, без for и id. Поле города уже заполнено значением Tashkent. Внизу кнопка Get card.'),
       ('Library Card formasini yarating: chipta raqami (son), ism va pochta.',
        'Yozuvlarni darsdagi ikkinchi usulda qiling — maydon label ichida, for va id siz. Shahar maydoni Tashkent qiymati bilan to‘ldirilgan. Pastda Get card tugmasi.'),
       '<h1>Library Card</h1>\n<form>\n  <p><label>Card number <input type="number" name="card"></label></p>\n'
       '  <p><label>Name <input type="text" name="name"></label></p>\n  <p><label>Email <input type="email" name="email"></label></p>\n'
       '  <p><label>City <input type="text" name="city" value="Tashkent"></label></p>\n  <button type="submit">Get card</button>\n</form>',
       'form label input name value button'),
)

CHOICES = (
    hw('Заказ такси', 'Taksi buyurtmasi',
       ('Сверстайте форму Taxi: выбор класса Economy, Comfort или Business — выбрать можно только один, по умолчанию Economy.',
        'Отдельно — галочка Child seat. Форма отправляется методом POST, кнопка Call a taxi.'),
       ('Taxi formasini yarating: Economy, Comfort yoki Business klassini tanlash — faqat bittasini tanlash mumkin, sukut bo‘yicha Economy.',
        'Alohida — Child seat belgisi. Forma POST usulida yuboriladi, tugma Call a taxi.'),
       '<h1>Taxi</h1>\n<form method="post">\n  <p>\n    <label><input type="radio" name="class" value="economy" checked> Economy</label>\n'
       '    <label><input type="radio" name="class" value="comfort"> Comfort</label>\n    <label><input type="radio" name="class" value="business"> Business</label>\n  </p>\n'
       '  <p><label><input type="checkbox" name="child_seat"> Child seat</label></p>\n  <button type="submit">Call a taxi</button>\n</form>',
       'form method radio checkbox name value checked label button'),
    hw('Анкета летнего лагеря', 'Yozgi lager anketasi',
       ('Сделайте анкету Summer Camp: смена из выпадающего списка (June, July, August).',
        'Интересы — несколько галочек: Sport, Music, Art, можно выбрать любые. В конце — большое поле About you на несколько строк.'),
       ('Summer Camp anketasini yarating: smena ochiladigan ro‘yxatdan (June, July, August).',
        'Qiziqishlar — bir nechta belgi: Sport, Music, Art, istalganini tanlash mumkin. Oxirida — bir necha qatorli katta About you maydoni.'),
       '<h1>Summer Camp</h1>\n<form>\n  <p>\n    <label for="shift">Shift</label>\n    <select id="shift" name="shift">\n'
       '      <option value="june">June</option>\n      <option value="july">July</option>\n      <option value="august">August</option>\n    </select>\n  </p>\n'
       '  <p>\n    <label><input type="checkbox" name="sport"> Sport</label>\n    <label><input type="checkbox" name="music"> Music</label>\n    <label><input type="checkbox" name="art"> Art</label>\n  </p>\n'
       '  <p>\n    <label for="about">About you</label><br>\n    <textarea id="about" name="about" rows="4"></textarea>\n  </p>\n  <button type="submit">Send</button>\n</form>',
       'form select option checkbox textarea label button'),
    hw('Форма регистрации', 'Ro‘yxatdan o‘tish formasi',
       ('Сверстайте форму Sign Up точь-в-точь как в образце: имя, фамилия, пол (выпадающий список), дата рождения, номер телефона, аватар, почта, пароль и повтор пароля, галочка Remember me и две кнопки.',
        'Для каждого поля подберите подходящий type и свою подпись label. Подсказки внутри полей — через placeholder.',
        'Обязательными сделайте Name, Number, Mail, Password и Repeat password. Форма отправляет файл, поэтому нужны `method="post"` и `enctype`.'),
       ('Sign Up formasini namunadagidek yarating: ism, familiya, jins (ochiladigan ro‘yxat), tug‘ilgan sana, telefon raqami, avatar, pochta, parol va parolni takrorlash, Remember me katagi va ikkita tugma.',
        'Har bir maydonga mos type va o‘z label yozuvini tanlang. Maydon ichidagi maslahatlar — placeholder orqali.',
        'Name, Number, Mail, Password va Repeat password majburiy bo‘lsin. Forma fayl yuboradi, shuning uchun `method="post"` va `enctype` kerak.'),
       '<h1>Sign Up</h1>\n<form method="post" enctype="multipart/form-data">\n'
       '  <p>\n    <label for="name">Name</label>\n    <input type="text" id="name" name="name" placeholder="type your name" required>\n  </p>\n'
       '  <p>\n    <label for="last_name">Last name</label>\n    <input type="text" id="last_name" name="last_name" placeholder="type your last name">\n  </p>\n'
       '  <p>\n    <label for="gender">Choose your gender</label>\n    <select id="gender" name="gender">\n      <option value="man">Man</option>\n      <option value="woman">Woman</option>\n    </select>\n  </p>\n'
       '  <p>\n    <label for="birthday">Choose your birthday</label>\n    <input type="date" id="birthday" name="birthday">\n  </p>\n'
       '  <p>\n    <label for="number">Number</label>\n    <input type="tel" id="number" name="number" placeholder="type your number" required>\n  </p>\n'
       '  <p>\n    <label for="avatar">Avatar</label>\n    <input type="file" id="avatar" name="avatar">\n  </p>\n'
       '  <p>\n    <label for="email">Mail</label>\n    <input type="email" id="email" name="email" placeholder="type your email" required>\n  </p>\n'
       '  <p>\n    <label for="password">Password</label>\n    <input type="password" id="password" name="password" placeholder="create new password" required>\n  </p>\n'
       '  <p>\n    <label for="password2">Repeat password</label>\n    <input type="password" id="password2" name="password2" placeholder="repeat your password" required>\n  </p>\n'
       '  <p>\n    <input type="checkbox" id="remember_me" name="remember_me">\n    <label for="remember_me">Remember me</label>\n  </p>\n'
       '  <button type="submit">Sign up</button>\n  <button type="reset">Cancel</button>\n</form>',
       'form label input text select option date tel file email password checkbox placeholder required button'),
    hw('Сдача домашнего задания', 'Uy vazifasini topshirish',
       ('Сделайте форму Send Homework: выбор урока из списка, поле для файла и кнопка Upload.',
        'Форма отправляет файл, поэтому нужны method="post" и enctype. Добавьте скрытое поле group со значением A1 — ученик его не видит, но сервер получит.'),
       ('Send Homework formasini yarating: ro‘yxatdan darsni tanlash, fayl maydoni va Upload tugmasi.',
        'Forma fayl yuboradi, shuning uchun method="post" va enctype kerak. group nomli, A1 qiymatli yashirin maydon qo‘shing — o‘quvchi uni ko‘rmaydi, lekin server oladi.'),
       '<h1>Send Homework</h1>\n<form method="post" enctype="multipart/form-data">\n  <p>\n    <label for="lesson">Lesson</label>\n    <select id="lesson" name="lesson">\n'
       '      <option value="1">Lesson 1</option>\n      <option value="2">Lesson 2</option>\n    </select>\n  </p>\n'
       '  <p><label>File <input type="file" name="file"></label></p>\n  <input type="hidden" name="group" value="A1">\n  <button type="submit">Upload</button>\n</form>',
       'form method enctype select option input file hidden button'),
    hw('Поиск авиабилетов', 'Aviachiptalarni qidirish',
       ('Сверстайте форму Find Flights, которая отправляется методом GET на адрес /search: откуда и куда (два списка городов), число пассажиров от 1 до 9.',
        'Тип поездки — One way или Round trip, только один. Подумайте: какие пары name=value появятся в адресе после нажатия Search?'),
       ('/search manziliga GET usulida yuboriladigan Find Flights formasini yarating: qayerdan va qayerga (ikkita shaharlar ro‘yxati), 1 dan 9 gacha yo‘lovchilar soni.',
        'Safar turi — One way yoki Round trip, faqat bittasi. O‘ylab ko‘ring: Search bosilgandan keyin manzilda qanday name=value juftlari paydo bo‘ladi?'),
       '<h1>Find Flights</h1>\n<form action="/search" method="get">\n  <p>\n    <label>From\n      <select name="from">\n        <option>Tashkent</option>\n        <option>Samarkand</option>\n      </select>\n    </label>\n'
       '    <label>To\n      <select name="to">\n        <option>Istanbul</option>\n        <option>Dubai</option>\n      </select>\n    </label>\n  </p>\n'
       '  <p><label>Passengers <input type="number" name="passengers" min="1" max="9" value="1"></label></p>\n'
       '  <p>\n    <label><input type="radio" name="trip" value="one" checked> One way</label>\n    <label><input type="radio" name="trip" value="round"> Round trip</label>\n  </p>\n'
       '  <button type="submit">Search</button>\n</form>',
       'form action method select option input number radio button'),
)

REDESIGNED = {
    'html-homework-document': DOCUMENT,
    'html-homework-structure': STRUCTURE,
    'html-homework-paths': PATHS,
    'html-homework-tables': TABLES,
    'html-homework-fields': FIELDS,
    'html-homework-choices': CHOICES,
}
