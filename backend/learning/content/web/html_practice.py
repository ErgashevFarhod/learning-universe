"""Five visual reconstruction exercises per HTML lesson, in teaching order."""

TABLE = ''  # owner 2026-11-16: tables get border="1" in HTML, no CSS
BOXES = '.card { background: #f0f2f5; padding: 8px; margin-block: 6px; } .mark { background: #b9e4ff; }'


def task(ru, uz, ru_steps, uz_steps, html, css=''):
    html = html.replace('<table>', '<table border="1">')
    return dict(ru=ru, uz=uz, ru_steps=ru_steps, uz_steps=uz_steps, html=html, css=css)


PRACTICE = (
    ('html-task-document', (
        task('Афиша встречи', 'Uchrashuv afishasi',
             ('Добавьте h1 Book Club и короткое приглашение.', 'Оформите Place и Time как два заголовка h2. Под каждым напишите свой абзац.'),
             ('Book Club h1 sarlavhasi va qisqa taklif yozing.', 'Place va Time ni ikkita h2 sarlavhasi qiling. Har biri tagiga alohida abzats yozing.'),
             """<h1>Book Club</h1>
<p>Come and read with us.</p>
<h2>Place</h2>
<p>Room 12</p>
<h2>Time</h2>
<p>Friday at 3:00</p>"""),
        task('Карта курса', 'Kurs xaritasi',
             ('Сделайте h1 Web Course. Добавьте разделы HTML и CSS на уровне h2.', 'В разделе HTML сделайте два h3 с абзацами из образца. Под CSS добавьте короткое описание.'),
             ('Web Course uchun h1, HTML va CSS uchun h2 bo‘limlarini yozing.', 'HTML bo‘limiga namunadagi ikkita h3 va ularning abzatslarini, CSS tagiga qisqa tavsifni yozing.'),
             """<h1>Web Course</h1>
<h2>HTML</h2>
<h3>First Page</h3>
<p>Build a page.</p>
<h3>Links</h3>
<p>Connect two sections.</p>
<h2>CSS</h2>
<p>Style your page later.</p>"""),
        task('Дневник', 'Kundalik',
             ('Внутри body создайте h1 My Journal и два отдельных абзаца из образца.', 'В локальном index.html задайте title Journal в head и проверьте имя вкладки.'),
             ('body ichida My Journal h1 va namunadagi ikkita alohida abzatsni yozing.', 'Mahalliy index.html faylining head qismiga Journal title yozib, varaq nomini tekshiring.'),
             '<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="UTF-8">\n  <title>Journal</title>\n</head>\n<body>\n  <h1>My Journal</h1>\n  <p>Today I wrote HTML.</p>\n  <p>Tomorrow I will add a link.</p>\n</body>\n</html>'),
        task('Как нас найти', 'Bizni qanday topish mumkin',
             ('Сделайте заголовок School Open Day и две ссылки на Place и Desk.', 'Дайте заголовкам разные id, а каждому разделу добавьте свой абзац.', 'Проверьте оба перехода в образце и в своей работе.'),
             ('School Open Day sarlavhasi va Place hamda Desk ga ikkita havola yozing.', 'Sarlavhalarga turli id va har bo‘limga o‘z abzatsini bering.', 'Namuna va ishingizda har ikkala o‘tishni tekshiring.'),
             """<h1>School Open Day</h1>
<p><a href="#place">Find us</a></p>
<p><a href="#desk">Ask for help</a></p>
<h2 id="place">Place</h2>
<p>Room 12, first floor</p>
<h2 id="desk">Desk</h2>
<p>Meet Sara at the front door.</p>"""),
        task('Приглашение на занятие', 'Darsga taklif',
             ('Соберите афишу из h1, короткого абзаца и двух разделов h2, как в образце.', 'Сделайте ссылку See the time, которая ведёт к разделу Time.'),
             ('Namunadagi kabi h1, qisqa abzats va ikkita h2 bo‘limidan afisha tuzing.', 'Time bo‘limiga olib boruvchi See the time havolasini yozing.'),
             '<h1>Open Class</h1>\n<p>Join our first web lesson.</p>\n<a href="#time">See the time</a>\n<h2>Place</h2>\n<p>Room 12</p>\n<h2 id="time">Time</h2>\n<p>Monday at 10:00</p>'),
    )),
    ('html-task-article', (
        task('Карта парка', 'Bog‘ xaritasi',
             ('Создайте заголовок Park Guide и список из трёх зон.', 'Внутрь каждой зоны вложите список из двух мест.', 'Сохраните порядок и отступы, как в образце.'),
             ('Park Guide sarlavhasini va uchta hudud ro‘yxatini yarating.', 'Har bir hudud ichiga ikkita joydan iborat ro‘yxat qo‘ying.', 'Tartib va chekinishni namunadagidek saqlang.'),
             """<h1>Park Guide</h1>
<ul>
  <li>North Gate
    <ul>
      <li>Bike stand</li>
      <li>Water tap</li>
    </ul>
  </li>
  <li>Lake
    <ul>
      <li>Boat dock</li>
      <li>Bird watch</li>
    </ul>
  </li>
  <li>Garden
    <ul>
      <li>Rose path</li>
      <li>Picnic lawn</li>
    </ul>
  </li>
</ul>"""),
        task('Подготовка к поездке', 'Sayohatga tayyorgarlik',
             ('Соберите три пронумерованных этапа поездки.', 'Внутри Pack добавьте маркированный список вещей.', 'Внутри Check in вложите два пронумерованных шага.'),
             ('Sayohatning uchta raqamlangan bosqichini tuzing.', 'Pack ichiga buyumlarning belgili ro‘yxatini yozing.', 'Check in ichiga ikkita raqamlangan qadamni qo‘ying.'),
             """<h1>Train Trip</h1>
<ol>
  <li>Buy a ticket</li>
  <li>Pack
    <ul>
      <li>Water</li>
      <li>Map</li>
      <li>Snack</li>
    </ul>
  </li>
  <li>Check in
    <ol>
      <li>Show the ticket</li>
      <li>Find your seat</li>
    </ol>
  </li>
</ol>"""),
        task('Карточки кружков', 'To‘garak kartochkalari',
             ('Соберите две отдельные карточки div с class="card".', 'В каждую добавьте заголовок, статус и свой список занятий.', 'Пометьте только Open и Full через span с class="mark". Проверьте, что остальной текст статуса остался на той же строке.'),
             ('class="card" li ikkita alohida div kartochka tuzing.', 'Har biriga sarlavha, holat va mashg‘ulotlar ro‘yxatini qo‘shing.', 'Faqat Open va Full so‘zlarini class="mark" li span bilan belgilang. Holatning qolgan matni shu qatorda qolishini tekshiring.'),
             """<h1>School Clubs</h1>
<div class="card">
  <h2>Art Club</h2>
  <p>Status: <span class="mark">Open</span> this week.</p>
  <ul>
    <li>Draw a map</li>
    <li>Paint a card</li>
  </ul>
</div>
<div class="card">
  <h2>Chess Club</h2>
  <p>Status: <span class="mark">Full</span> this week.</p>
  <ul>
    <li>Learn a move</li>
    <li>Play a game</li>
  </ul>
</div>""", BOXES),
        task('Путеводитель по библиотеке', 'Kutubxona yo‘riqnomasi',
             ('Соберите верхний маркированный список из трёх отделов.', 'В Books вложите нумерованный список. У Library Card добавьте третий уровень с двумя ссылками.', 'Свяжите обе ссылки с одноимёнными разделами ниже и проверьте переходы.'),
             ('Yuqorida uchta bo‘limdan iborat belgili ro‘yxat tuzing.', 'Books ichiga raqamlangan ro‘yxat joylang. Library Card ichiga ikki havolali uchinchi darajani qo‘shing.', 'Ikkala havolani pastdagi tegishli bo‘limlarga bog‘lab, o‘tishlarni tekshiring.'),
             """<h1>Library Guide</h1>
<ul>
  <li>Books
    <ol>
      <li>Library Card
        <ul>
          <li><a href="#join">How to join</a></li>
          <li><a href="#renew">How to renew</a></li>
        </ul>
      </li>
      <li>Book returns</li>
    </ol>
  </li>
  <li>Reading Room
    <ul>
      <li>Quiet desks</li>
      <li>Group tables</li>
    </ul>
  </li>
  <li>Help Desk</li>
</ul>
<h2 id="join">How to join</h2>
<p>Ask at the help desk.</p>
<h2 id="renew">How to renew</h2>
<p>Bring your library card.</p>"""),
        task('Программа фестиваля', 'Festival dasturi',
             ('Сделайте оглавление из трёх ссылок на разделы программы.', 'В каждом разделе добавьте свой список. В Main Stage используйте ol, в остальных ul.', 'Под последним разделом добавьте ссылку Back to top. Проверьте все четыре перехода.'),
             ('Dastur bo‘limlariga olib boruvchi uchta havolali mundarija tuzing.', 'Har bo‘limga ro‘yxat qo‘shing. Main Stage uchun ol, qolganlariga ul ishlating.', 'Oxiriga Back to top havolasini qo‘shing va to‘rtta o‘tishni sinang.'),
             """<h1 id="top">School Festival</h1>
<ul>
  <li><a href="#stage">Main Stage</a></li>
  <li><a href="#games">Games</a></li>
  <li><a href="#food">Food</a></li>
</ul>
<h2 id="stage">Main Stage</h2>
<ol>
  <li>Welcome</li>
  <li>School band</li>
  <li>Dance show</li>
</ol>
<h2 id="games">Games</h2>
<ul>
  <li>Chess</li>
  <li>Ring toss</li>
</ul>
<h2 id="food">Food</h2>
<ul>
  <li>Fruit</li>
  <li>Tea</li>
</ul>
<p><a href="#top">Back to top</a></p>"""),
    )),
    ('html-task-paths', (
        task('Первая картинка', 'Birinchi rasm',
             ('Соберите короткую страницу клуба с двумя разделами, Space Club и What to bring.', 'В первом разделе вставьте img с images/course.svg, alt Orbit icon и шириной 140. Под картинкой напишите подпись обычным абзацем.'),
             ('Space Club va What to bring bo‘limli qisqa sahifa tuzing.', 'Birinchi bo‘limga images/course.svg yo‘lli, Orbit icon alt matnli va kengligi 140 bo‘lgan img qo‘ying. Tagiga oddiy abzats yozing.'),
             """<h1>Space Club</h1>
<p>Meet the club.</p>
<img src="images/course.svg" alt="Orbit icon" width="140">
<p>Our club logo</p>
<h2>What to bring</h2>
<p>Bring a notebook.</p>"""),
        task('Картинка из соседней папки', 'Qo‘shni papkadagi rasm',
             ('Представьте файл pages/about.html. Папка images лежит рядом с pages. Укажите src с выходом на уровень выше.', 'Соберите страницу About Us с фото шириной 100 и разделом Visit Us. Добавьте ссылку Back home на ../index.html.'),
             ('Fayl pages/about.html da, images papkasi pages yonida. src da bir pog‘ona yuqoriga chiqing.', 'Kengligi 100 rasm va Visit Us bo‘limi bilan About Us sahifasini tuzing. ../index.html ga Back home havolasini yozing.'),
             """<h1>About Us</h1>
<img src="../images/course.svg" alt="Orange planet with a ring" width="100">
<p>We meet every week.</p>
<h2>Visit Us</h2>
<p>Meet us at the school gate.</p>
<a href="../index.html">Back home</a>"""),
        task('Когда фото недоступно', 'Rasm ochilmaganda',
             ('Соберите страницу парка с разделами Park Logo и Entrance Map.', 'В первом разделе укажите рабочий images/course.svg с alt Park logo. Во втором используйте недоступный images/map.svg с alt Park entrance map.', 'Добавьте под картой абзац с подсказкой, где вход.'),
             ('Park Logo va Entrance Map bo‘limli sahifa tuzing.', 'Birinchiga Park logo alt matni bilan ishlaydigan images/course.svg ni yozing. Ikkinchiga Park entrance map alt matni bilan mavjud bo‘lmagan images/map.svg ni yozing.', 'Xarita tagiga kirish joyi haqida abzats qo‘shing.'),
             """<h1>Find the Park</h1>
<h2>Park Logo</h2>
<img src="images/course.svg" alt="Park logo" width="100">
<h2>Entrance Map</h2>
<img src="images/map.svg" alt="Park entrance map">
<p>Use the north gate.</p>"""),
        task('Переход в папку pages', 'pages papkasiga o‘tish',
             ('Создайте главную страницу с заголовком Club Home и разделом Explore.', 'Внутри раздела добавьте список ссылок на pages/about.html и pages/contact.html.', 'Сверьте внешний вид с образцом, а переходы проверьте в локальном проекте.'),
             ('Club Home sarlavhasi va Explore bo‘limi bor bosh sahifa yarating.', 'Bo‘lim ichiga pages/about.html va pages/contact.html ga havolalar ro‘yxatini yozing.', 'Ko‘rinishni namunaga solishtiring, o‘tishlarni esa mahalliy loyihada sinang.'),
             """<h1>Club Home</h1>
<p>Welcome to our school club.</p>
<h2>Explore</h2>
<ul>
  <li><a href="pages/about.html">About us</a></li>
  <li><a href="pages/contact.html">Contact</a></li>
</ul>"""),
        task('Страница с обратным путём', 'Qaytish yo‘li bor sahifa',
             ('В pages/about.html покажите картинку из images и добавьте Back home на ../index.html.', 'Сверьте картинку с образцом и проверьте обратный переход в локальном проекте.'),
             ('pages/about.html da images papkasidagi rasmni va ../index.html ga Back home havolasini qo‘shing.', 'Rasmni namuna bilan solishtiring va mahalliy loyihada qaytish havolasini sinang.'),
             '<h1>About the Club</h1>\n<img src="../images/course.svg" alt="Club orbit logo" width="120">\n<p><a href="../index.html">Back home</a></p>'),
    )),
    ('html-task-table', (
        task('Меню кафе', 'Kafe menyusi',
             ('Добавьте над таблицей h1 Cafe Menu. Сделайте три столбца Item, Size и Price.', 'Заполните три строки с напитками и едой по образцу.'),
             ('Jadval ustiga Cafe Menu h1 sarlavhasini qo‘ying. Item, Size va Price ustunlarini yarating.', 'Namunadagi uchta ichimlik yoki yegulik qatorini to‘ldiring.'),
             """<h1>Cafe Menu</h1>
<table>
  <tr><th>Item</th><th>Size</th><th>Price</th></tr>
  <tr><td>Tea</td><td>Small</td><td>2</td></tr>
  <tr><td>Cake</td><td>Slice</td><td>4</td></tr>
  <tr><td>Juice</td><td>Large</td><td>3</td></tr>
</table>""", TABLE),
        task('Расписание клуба', 'Klub jadvali',
             ('Добавьте подпись Club Schedule через caption.', 'Разделите заголовок и данные через thead и tbody.'),
             ('caption bilan Club Schedule nomini yozing.', 'Sarlavha va maʼlumotni thead hamda tbody orqali ajrating.'),
             '<table>\n  <caption>Club Schedule</caption>\n  <thead><tr><th>Day</th><th>Time</th></tr></thead>\n  <tbody><tr><td>Monday</td><td>10:00</td></tr><tr><td>Friday</td><td>15:00</td></tr></tbody>\n</table>', TABLE),
        task('Итог заказа', 'Buyurtma yakuni',
             ('В thead напишите заголовки Item и Count, в tbody — две строки товара.', 'В tfoot добавьте строку Total с итогом 6.'),
             ('thead ga Item va Count sarlavhalarini, tbody ga ikkita mahsulot qatorini yozing.', 'tfoot ga 6 natijali Total qatorini qo‘shing.'),
             '<table>\n  <thead><tr><th>Item</th><th>Count</th></tr></thead>\n  <tbody><tr><td>Pen</td><td>2</td></tr><tr><td>Book</td><td>4</td></tr></tbody>\n  <tfoot><tr><th>Total</th><td>6</td></tr></tfoot>\n</table>', TABLE),
        task('Общая шапка', 'Umumiy sarlavha',
             ('В первой строке объедините три столбца для Team Scores.', 'Во второй строке сделайте заголовки Team, Round 1 и Round 2. Заполните три команды из образца.'),
             ('Team Scores uchun birinchi qatorda uchta ustunni birlashtiring.', 'Ikkinchi qatorda Team, Round 1 va Round 2 sarlavhalarini yozing. Namunadagi uchta jamoani kiriting.'),
             """<table>
  <tr><th colspan="3">Team Scores</th></tr>
  <tr><th>Team</th><th>Round 1</th><th>Round 2</th></tr>
  <tr><td>Blue</td><td>12</td><td>15</td></tr>
  <tr><td>Red</td><td>11</td><td>13</td></tr>
  <tr><td>Green</td><td>10</td><td>14</td></tr>
</table>""", TABLE),
        task('Одна комната на два занятия', 'Ikki dars uchun bitta xona',
             ('Создайте колонки Room и Class.', 'Объедините ячейку Room 2 по вертикали на две строки. Во второй строке оставьте только CSS.'),
             ('Room va Class ustunlarini yarating.', 'Room 2 katagini tik yo‘nalishda ikki qatorga birlashtiring. Ikkinchi qatorda faqat CSS qolsin.'),
             '<table>\n  <tr><th>Room</th><th>Class</th></tr>\n  <tr><td rowspan="2">Room 2</td><td>HTML</td></tr>\n  <tr><td>CSS</td></tr>\n</table>', TABLE),
    )),
    ('html-task-form', (
        task('Пропуск для гостя', 'Mehmon uchun ruxsatnoma',
             ('Сделайте страницу Guest Pass с подсказкой для посетителя.', 'В форме добавьте два подписанных текстовых поля First name и Last name. Свяжите обе пары через for и id, задайте разные name.', 'Добавьте кнопку Continue. Нажмите обе подписи и проверьте фокус.'),
             ('Mehmon uchun qisqa izohli Guest Pass sahifasini tuzing.', 'Formaga First name va Last name matn maydonlarini qo‘shing. Har ikkisini for va id bilan bog‘lab, turli name bering.', 'Continue tugmasini qo‘shing. Ikkala yozuvni bosib fokusni tekshiring.'),
             """<h1>Guest Pass</h1>
<p>Enter your name to get a pass.</p>
<form>
  <p><label for="first">First name</label> <input id="first" name="first" type="text"></p>
  <p><label for="last">Last name</label> <input id="last" name="last" type="text"></p>
  <button type="submit">Continue</button>
</form>"""),
        task('Подписка на новости', 'Yangiliklarga obuna',
             ('Добавьте заголовок и короткий текст из образца.', 'Создайте поле Name и обязательное поле Email с типом email. Дайте обоим видимые подписи.', 'Добавьте кнопку Subscribe. Проверьте пустое и неверное значение email в локальном файле.'),
             ('Namunadagi sarlavha va qisqa matnni qo‘shing.', 'Name maydoni va email turidagi majburiy Email maydonini yozing. Ikkalasiga ko‘rinadigan yozuv bering.', 'Subscribe tugmasini qo‘shing. Bo‘sh va noto‘g‘ri emailni mahalliy faylda tekshiring.'),
             """<h1>Club News</h1>
<p>Get a short note every Friday.</p>
<form>
  <p><label>Name <input name="name"></label></p>
  <p><label>Email <input name="email" type="email" required></label></p>
  <button type="submit">Subscribe</button>
</form>"""),
        task('Число билетов', 'Chiptalar soni',
             ('Сделайте два числовых поля. Adult tickets от 1 до 5, Kids tickets от 0 до 4.', 'Начальные значения 1 и 0. Добавьте Reserve и Reset.', 'Измените оба числа и убедитесь, что Reset возвращает исходные значения.'),
             ('Ikkita sonli maydon yozing. Adult tickets 1 dan 5 gacha, Kids tickets 0 dan 4 gacha.', 'Boshlang‘ich qiymatlar 1 va 0. Reserve va Resetni qo‘shing.', 'Ikkala sonni o‘zgartirib, Reset boshlang‘ich qiymatlarni qaytarishini tekshiring.'),
             """<h1>Show Tickets</h1>
<form>
  <p><label>Adult tickets <input type="number" name="adults" min="1" max="5" value="1"></label></p>
  <p><label>Kids tickets <input type="number" name="kids" min="0" max="4" value="0"></label></p>
  <button type="submit">Reserve</button>
  <button type="reset">Reset</button>
</form>"""),
        task('Экран входа', 'Kirish ekrani',
             ('Сделайте два обязательных поля Email и Password с подходящими типами.', 'При вводе пароль должен скрываться. Добавьте Sign in.'),
             ('Email va Password uchun mos turdagi ikkita majburiy maydon yozing.', 'Kiritganda parol belgisi yashirilsin. Sign in tugmasini qo‘shing.'),
             '<form>\n  <p><label>Email <input type="email" name="email" required></label></p>\n  <p><label>Password <input type="password" name="password" required></label></p>\n  <button type="submit">Sign in</button>\n</form>'),
        task('Запись в кружок', 'To‘garakka yozilish',
             ('Соберите форму с полями Name, Email и Age. Сделайте имя и почту обязательными, возраст — числом от 8 до 18.', 'Добавьте разные кнопки Join и Reset. Проверьте, что подписи переводят фокус в нужные поля.'),
             ('Name, Email va Age maydonli forma tuzing. Ism va email majburiy, yosh 8 dan 18 gacha son bo‘lsin.', 'Join va Reset tugmalarini qo‘shing. Yozuvlar to‘g‘ri maydonga fokus berishini tekshiring.'),
             '<form>\n  <p><label>Name <input name="name" required></label></p>\n  <p><label>Email <input name="email" type="email" required></label></p>\n  <p><label>Age <input name="age" type="number" min="8" max="18"></label></p>\n  <button type="submit">Join</button>\n  <button type="reset">Reset</button>\n</form>'),
    )),
    ('html-task-form-choices', (
        task('Выбор времени', 'Vaqt tanlash',
             ('Соберите форму с двумя группами radio. В Class Time три варианта, в Room два. Над каждой группой — её название абзацем.', 'Внутри каждой группы используйте общий name, а между группами разные имена. Начальные варианты Morning и Room A.', 'Проверьте, что смена времени не меняет комнату.'),
             ('Ikkita radio guruhli forma tuzing. Class Time da uchta, Room da ikkita variant bo‘lsin. Har guruh ustida uning nomi abzats bilan yozilsin.', 'Har guruh ichida umumiy name, guruhlar orasida turli nom ishlating. Avval Morning va Room A tanlansin.', 'Vaqtni almashtirish xonani o‘zgartirmasligini tekshiring.'),
             """<form>
  <p>Class Time</p>
  <p>
    <input type="radio" id="morning" name="time" value="morning" checked>
    <label for="morning">Morning</label>
    <input type="radio" id="noon" name="time" value="noon">
    <label for="noon">Noon</label>
    <input type="radio" id="evening" name="time" value="evening">
    <label for="evening">Evening</label>
  </p>
  <p>Room</p>
  <p>
    <input type="radio" id="room-a" name="room" value="a" checked>
    <label for="room-a">Room A</label>
    <input type="radio" id="room-b" name="room" value="b">
    <label for="room-b">Room B</label>
  </p>
</form>"""),
        task('Настройки рассылки', 'Xabar sozlamalari',
             ('Под заголовком Email Updates сделайте три независимых флажка: News, Tips и Events.', 'По умолчанию отметьте только News. Поставьте флажки на отдельных строках.', 'Добавьте Save и Reset. Отметьте все три, затем верните начальное состояние.'),
             ('Email Updates sarlavhasi ostida uchta mustaqil katak yarating: News, Tips va Events.', 'Avval faqat News belgilansin. Kataklarni alohida qatorga qo‘ying.', 'Save va Reset qo‘shing. Uchalasini belgilab, boshlang‘ich holatga qayting.'),
             """<form>
  <h3>Email Updates</h3>
  <p>
    <input type="checkbox" id="news" name="news" value="yes" checked>
    <label for="news">News</label>
  </p>
  <p>
    <input type="checkbox" id="tips" name="tips" value="yes">
    <label for="tips">Tips</label>
  </p>
  <p>
    <input type="checkbox" id="events" name="events" value="yes">
    <label for="events">Events</label>
  </p>
  <button type="submit">Save</button>
  <button type="reset">Reset</button>
</form>"""),
        task('Выбор мастерской', 'Mashg‘ulot tanlash',
             ('Создайте подписанный список Workshop с тремя вариантами. Music выбран по умолчанию.', 'Добавьте подписанный список Day с двумя вариантами. У каждого варианта укажите value.', 'Добавьте Join и проверьте оба списка.'),
             ('Uchta variantli Workshop ro‘yxatini yozuv bilan yarating. Avval Music tanlansin.', 'Ikkita variantli Day ro‘yxatini yozuv bilan qo‘shing. Har variantga value bering.', 'Join tugmasini qo‘shing va ikkala ro‘yxatni sinang.'),
             """<form>
  <p><label>Workshop
    <select name="workshop">
      <option value="drawing">Drawing</option>
      <option value="music" selected>Music</option>
      <option value="chess">Chess</option>
    </select>
  </label></p>
  <p><label>Day
    <select name="day">
      <option value="mon">Monday</option>
      <option value="fri">Friday</option>
    </select>
  </label></p>
  <button type="submit">Join</button>
</form>"""),
        task('Отзыв после урока', 'Darsdan keyingi fikr',
             ('Сделайте textarea на три строки с подписью Your note.', 'Добавьте поле Lesson только для чтения со значением HTML и кнопку Send.'),
             ('Your note yozuvli, uch qatorli textarea yozing.', 'HTML qiymatli faqat o‘qiladigan Lesson maydoni va Send tugmasini qo‘shing.'),
             '<form>\n  <p><label>Lesson <input name="lesson" value="HTML" readonly></label></p>\n  <p><label>Your note<br><textarea name="note" rows="3"></textarea></label></p>\n  <button type="submit">Send</button>\n</form>'),
        task('Поиск по библиотеке', 'Kutubxonadan qidirish',
             ('Соберите форму GET на /search/ с текстовым полем q и выпадающим списком kind.', 'Добавьте кнопку Search. При вводе book и выборе Guide объясните, почему получатся пары q=book и kind=guide.'),
             ('/search/ uchun q matn maydoni va kind ro‘yxati bor GET forma tuzing.', 'Search tugmasini qo‘shing. book yozib Guide tanlanganda nega q=book va kind=guide juftlari hosil bo‘lishini tushuntiring.'),
             '<form action="/search/" method="get">\n  <p><label>Search <input name="q" type="search" required></label></p>\n  <p><label>Type\n    <select name="kind">\n      <option value="any">Any</option>\n      <option value="guide">Guide</option>\n    </select>\n  </label></p>\n  <button type="submit">Search</button>\n</form>'),
    )),
)


# 2026-11-14: lesson 03 now also teaches text formatting and semantic blocks.
# Replace tasks 3 and 5 (alt text / back path are still practised in 1–2, 4).
SALE = task('Афиша распродажи', 'Chegirma eʼloni',
    ('Соберите афишу книжной распродажи с заголовком Book Sale.', 'В первом абзаце старую цену 10$ зачеркните через s, новую 7$ выделите через mark.', 'Слово not во втором абзаце сделайте важным через strong, название книги Hello World — курсивом через i.', 'Внизу добавьте мелкую приписку через small.'),
    ('Book Sale sarlavhali kitob chegirmasi eʼlonini tuzing.', 'Birinchi abzatsda eski 10$ narxini s bilan chizing, yangi 7$ ni mark bilan ajrating.', 'Ikkinchi abzatsdagi not so‘zini strong bilan muhim qiling, Hello World kitob nomini i bilan kursiv qiling.', 'Pastga small bilan mayda izoh qo‘shing.'),
    """<h1>Book Sale</h1>
<p>Price: <s>10$</s> <mark>7$</mark></p>
<p>Do <strong>not</strong> miss <i>Hello World</i>.</p>
<p><small>Only on Friday.</small></p>""")
BLOCKS = task('Страница клуба из блоков', 'Bloklardan klub sahifasi',
    ('Соберите страницу из семантических блоков: header с заголовком Space Club, nav со ссылкой, main с section и footer.', 'Ссылку News в nav откройте в новой вкладке: target="_blank".', 'В section добавьте картинку images/course.svg шириной 100 с alt Club logo.', 'В footer напишите мелким текстом через small: 2026 Space Club.'),
    ('Semantik bloklardan sahifa tuzing: Space Club sarlavhali header, havolali nav, section bor main va footer.', 'nav dagi News havolasini yangi oynada oching: target="_blank".', 'section ga kengligi 100, alt matni Club logo bo‘lgan images/course.svg rasmini qo‘ying.', 'footer ga small orqali mayda matn yozing: 2026 Space Club.'),
    """<header>
  <h1>Space Club</h1>
</header>
<nav>
  <a href="https://example.com" target="_blank">News</a>
</nav>
<main>
  <section>
    <h2>About</h2>
    <img src="images/course.svg" alt="Club logo" width="100">
    <p>We watch the stars.</p>
  </section>
</main>
<footer>
  <p><small>2026 Space Club</small></p>
</footer>""")

PRACTICE = tuple(
    (slug, (tasks[0], tasks[1], SALE, tasks[3], BLOCKS)) if slug == 'html-task-paths' else (slug, tasks)
    for slug, tasks in PRACTICE
)

# 2026-11-20: form tasks of HTML 05/06 in the login-form style (label for + id, one tag per line).
from .html_form_tasks import PRACTICE_FORMS, apply  # noqa: E402
PRACTICE = apply(PRACTICE, PRACTICE_FORMS)
