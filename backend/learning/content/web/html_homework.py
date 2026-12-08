"""Independent homework for the six HTML lessons."""
from .html_practice import BOXES, TABLE, task


HOMEWORK = (
    ('html-homework-document', (
        task('Афиша кинопоказа', 'Kino namoyishi afishasi',
             ('Создайте главный заголовок Movie Night и абзац о показе.', 'Разделите место и время заголовками h2. Добавьте короткий абзац под каждым.'),
             ('Movie Night bosh sarlavhasi va namoyish haqida abzats yozing.', 'Joy va vaqtni h2 bilan ajrating. Har biri tagiga qisqa abzats yozing.'),
             '<h1>Movie Night</h1>\n<p>Watch a film with friends.</p>\n<h2>Place</h2>\n<p>School Hall</p>\n<h2>Time</h2>\n<p>Saturday at 6:00</p>'),
        task('Разделы музея', 'Muzey bo‘limlari',
             ('Сделайте Museum Tour главным заголовком.', 'Выделите два зала через h2. В первом зале добавьте h3 Old Maps и абзац. Во втором добавьте h3 Model Trains и свой абзац.'),
             ('Museum Tour ni bosh sarlavha qiling.', 'Ikki zalni h2 bilan ajrating. Birinchi zalda Old Maps h3 va abzats, ikkinchisida Model Trains h3 va alohida abzats yozing.'),
             '<h1>Museum Tour</h1>\n<h2>History Hall</h2>\n<h3>Old Maps</h3>\n<p>See maps from long ago.</p>\n<h2>Travel Hall</h2>\n<h3>Model Trains</h3>\n<p>Find the blue train.</p>'),
        task('Страница мастерской', 'Ustaxona sahifasi',
             ('Создайте полный HTML-документ с языком en и кодировкой UTF-8.', 'Во вкладке должно быть имя Clay Studio. Внутри body сделайте заголовок и два абзаца по образцу.', 'Название вкладки проверьте, открыв свой HTML-файл.'),
             ('Tili en va kodlashi UTF-8 bo‘lgan to‘liq HTML hujjat yarating.', 'Varaq nomi Clay Studio bo‘lsin. body ichida namuna bo‘yicha sarlavha va ikkita abzats yozing.', 'Varaq nomini o‘z HTML faylingizni ochib tekshiring.'),
             '<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="UTF-8">\n  <title>Clay Studio</title>\n</head>\n<body>\n  <h1>Make a Cup</h1>\n  <p>Bring an old shirt.</p>\n  <p>Clay is ready for you.</p>\n</body>\n</html>'),
        task('Страница приюта', 'Hayvonlar boshpanasi sahifasi',
             ('Сделайте заголовок Pet Day и два раздела Cats и Dogs.', 'Ссылка Meet the dogs должна вести на раздел Dogs. Добавьте к каждому разделу короткое описание по образцу.'),
             ('Pet Day bosh sarlavhasi va Cats hamda Dogs bo‘limlarini yozing.', 'Meet the dogs havolasi Dogs bo‘limiga olib borsin. Har bo‘limga namunadagi kabi qisqa izoh qo‘shing.'),
             '<h1>Pet Day</h1>\n<p><a href="#dogs">Meet the dogs</a></p>\n<h2>Cats</h2>\n<p>Two cats are ready to meet you.</p>\n<h2 id="dogs">Dogs</h2>\n<p>Visit the yard to see the dogs.</p>'),
        task('Маршрут выставки', 'Ko‘rgazma yo‘nalishi',
             ('Соберите страницу Art Show с двумя разделами. В разделе East Room сделайте подраздел Photo Wall.', 'Наверху поставьте ссылку на Photo Wall. В конце сделайте Back to top, ведущую к главному заголовку.'),
             ('Ikki bo‘limli Art Show sahifasini tuzing. East Room ichida Photo Wall kichik bo‘limini yozing.', 'Yuqorida Photo Wall ga havola, oxirida bosh sarlavhaga olib boruvchi Back to top havolasini qo‘ying.'),
             '<h1 id="top">Art Show</h1>\n<p><a href="#photos">See the photo wall</a></p>\n<h2>West Room</h2>\n<p>Look at the paintings.</p>\n<h2>East Room</h2>\n<h3 id="photos">Photo Wall</h3>\n<p>See pictures of the city.</p>\n<p><a href="#top">Back to top</a></p>'),
    )),
    ('html-homework-structure', (
        task('План зоопарка', 'Hayvonot bog‘i rejasi',
             ('Сделайте список из трёх зон зоопарка. В двух зонах добавьте вложенные списки животных.', 'У каждого животного должен быть отдельный пункт. Покажите третью зону без подпунктов.'),
             ('Hayvonot bog‘ining uch hududini ro‘yxatga yozing. Ikki hududga ichki hayvonlar ro‘yxatini qo‘shing.', 'Har hayvon alohida band bo‘lsin. Uchinchi hududni kichik bandlarsiz ko‘rsating.'),
             '''<h1>Zoo Map</h1>
<ul>
  <li>Bird House
    <ul><li>Parrot</li><li>Owl</li></ul>
  </li>
  <li>Small Farm
    <ul><li>Goat</li><li>Rabbit</li></ul>
  </li>
  <li>Play Area</li>
</ul>'''),
        task('Пицца по шагам', 'Pitsa tayyorlash qadamlari',
             ('Запишите три шага рецепта в ol. Начните с номера 4, как в образце.', 'Внутри Add toppings добавьте список с точками. Проверьте, что последний шаг пронумерован 6.'),
             ('Retseptning uch qadamini ol da yozing. Namunadagidek 4 dan boshlang.', 'Add toppings bandiga belgili ro‘yxat qo‘shing. Oxirgi qadam 6 ekanini tekshiring.'),
             '''<h1>Pizza Recipe, Part Two</h1>
<ol start="4">
  <li>Roll out the dough</li>
  <li>Add toppings
    <ul><li>Cheese</li><li>Tomato</li><li>Olives</li></ul>
  </li>
  <li>Bake the pizza</li>
</ol>'''),
        task('Табло отправлений', 'Jo‘nash jadvali',
             ('Сделайте две карточки через div с class="card". В каждой покажите маршрут, статус и остановки.', 'Пометьте только On time и Late через span с class="mark". Убедитесь, что слова перед статусом и после него остались на той же строке.'),
             ('class="card" li div bilan ikkita kartochka tuzing. Har birida yo‘nalish, holat va bekatlarni yozing.', 'Faqat On time va Late ni class="mark" li span bilan belgilang. Holat atrofidagi so‘zlar o‘sha qatorda qolishini tekshiring.'),
             '''<h1>Bus Departures</h1>
<div class="card">
  <h2>Bus 4</h2>
  <p>Status: <span class="mark">On time</span> today.</p>
  <ul><li>Station</li><li>Market</li></ul>
</div>
<div class="card">
  <h2>Bus 8</h2>
  <p>Status: <span class="mark">Late</span> today.</p>
  <ul><li>Park</li><li>Museum</li></ul>
</div>''', BOXES),
        task('Маршрут по ярмарке', 'Yarmarka bo‘ylab yo‘nalish',
             ('Создайте три верхних пункта. В Food Court вложите нумерованный список, а в Noodles — список ссылок третьего уровня.', 'Направьте ссылки к разделам Menu и Hours через разные id. Проверьте, куда ведёт каждая.'),
             ('Yuqorida uchta band yarating. Food Court ichiga raqamlangan ro‘yxat, Noodles ichiga uchinchi darajadagi havolalarni joylang.', 'Turli id orqali havolalarni Menu va Hours bo‘limlariga bog‘lang. Har biri qayerga olib borishini tekshiring.'),
             '''<h1>Night Market</h1>
<ul>
  <li>Food Court
    <ol>
      <li>Noodles
        <ul>
          <li><a href="#menu">Menu</a></li>
          <li><a href="#hours">Hours</a></li>
        </ul>
      </li>
      <li>Fruit stand</li>
    </ol>
  </li>
  <li>Craft Stalls</li>
  <li>Music Stage</li>
</ul>
<h2 id="menu">Menu</h2>
<p>Rice noodles and soup.</p>
<h2 id="hours">Hours</h2>
<p>Open from 5:00.</p>'''),
        task('Карта космической выставки', 'Kosmik ko‘rgazma xaritasi',
             ('Соберите оглавление из ссылок Rocket, Moon и Earth. Каждый раздел оформите заголовком и своим списком из образца.', 'В Rocket пронумеруйте шаги. В Moon и Earth используйте точки. Внизу добавьте возврат к заголовку выставки.'),
             ('Rocket, Moon va Earth havolalaridan mundarija tuzing. Har bo‘limga sarlavha va namunadagi ro‘yxatni yozing.', 'Rocket dagi qadamlarni raqamlang. Moon va Earth da belgili ro‘yxat ishlating. Pastiga ko‘rgazma sarlavhasiga qaytish havolasini qo‘shing.'),
             '''<h1 id="top">Space Expo</h1>
<ul>
  <li><a href="#rocket">Rocket</a></li>
  <li><a href="#moon">Moon</a></li>
  <li><a href="#earth">Earth</a></li>
</ul>
<h2 id="rocket">Rocket</h2>
<ol><li>Start the clock</li><li>Watch the launch</li></ol>
<h2 id="moon">Moon</h2>
<ul><li>Moon rock</li><li>Footprint</li></ul>
<h2 id="earth">Earth</h2>
<ul><li>Cloud map</li><li>Ocean photo</li></ul>
<p><a href="#top">Back to top</a></p>'''),
    )),
    ('html-homework-paths', (
        task('Эмблема команды', 'Jamoa belgisi',
             ('Сделайте страницу команды с заголовком, эмблемой и подписью.', 'Загрузите images/course.svg. Задайте alt Team orbit badge и ширину 110.'),
             ('Jamoa uchun sarlavha, belgi va izohli sahifa tuzing.', 'images/course.svg ni ishlating. Team orbit badge alt matni va 110 kenglik bering.'),
             '<h1>Orbit Team</h1>\n<img src="images/course.svg" alt="Team orbit badge" width="110">\n<p>Our badge for the school contest.</p>'),
        task('Фото в отчёте', 'Hisobotdagi surat',
             ('Представьте, что отчёт лежит в pages/report.html, а images находится рядом с pages.', 'Покажите эмблему шириной 160 и напишите, что было на встрече. Выберите путь из папки pages.'),
             ('Hisobot pages/report.html da, images esa pages yonida deb tasavvur qiling.', 'Kengligi 160 bo‘lgan belgini chiqaring va uchrashuv haqida yozing. Yo‘lni pages dan hisoblang.'),
             '<h1>Team Report</h1>\n<p>We built a model rocket.</p>\n<img src="../images/course.svg" alt="Orbit Team badge" width="160">'),
        task('Запасное описание плаката', 'Plakat uchun muqobil izoh',
             ('Покажите рабочую эмблему и добавьте вторую картинку images/poster.svg, которой нет в проекте.', 'Дайте обеим картинкам разные описания. У плаката проверьте запасной текст.'),
             ('Ishlaydigan belgini chiqaring va loyihada yo‘q images/poster.svg rasmini qo‘shing.', 'Ikki rasmga turli izoh bering. Plakatning muqobil matnini tekshiring.'),
             '<h1>Science Night</h1>\n<h2>Logo</h2>\n<img src="images/course.svg" alt="Science Night logo" width="90">\n<h2>Poster</h2>\n<img src="images/poster.svg" alt="Science Night poster with a rocket">'),
        task('Три страницы секции', 'To‘garakning uch sahifasi',
             ('На главной странице секции сделайте ссылки на pages/team.html и pages/schedule.html.', 'В локальном проекте создайте эти два файла и проверьте переходы с главной.'),
             ('To‘garak bosh sahifasidan pages/team.html va pages/schedule.html ga havola yozing.', 'Mahalliy loyihada shu ikki faylni yarating va bosh sahifadan o‘tishni sinang.'),
             '<h1>Sports Club</h1>\n<p>Find your team and practice time.</p>\n<ul>\n  <li><a href="pages/team.html">Our team</a></li>\n  <li><a href="pages/schedule.html">Practice times</a></li>\n</ul>'),
        task('Внутри папки pages', 'pages papkasi ichida',
             ('Соберите pages/gallery.html с эмблемой из папки images.', 'Сделайте ссылку на соседний team.html и ссылку на главную ../index.html. Проверьте оба перехода в локальных файлах.'),
             ('pages/gallery.html ni images papkasidagi belgi bilan tuzing.', 'Yonidagi team.html va ../index.html bosh sahifasiga havola yozing. Ikki o‘tishni mahalliy fayllarda tekshiring.'),
             '<h1>Club Gallery</h1>\n<img src="../images/course.svg" alt="Club badge" width="135">\n<p><a href="team.html">Meet the team</a></p>\n<p><a href="../index.html">Home</a></p>'),
    )),
    ('html-homework-tables', (
        task('Цены в цветочном магазине', 'Gul do‘konidagi narxlar',
             ('Сделайте таблицу из трёх столбцов. Для названий Flower, Color и Price используйте th.', 'Добавьте три строки с данными из образца.'),
             ('Uch ustunli jadval tuzing. Flower, Color va Price nomlari uchun th ishlating.', 'Namunadagi ma’lumotlardan uchta qator qo‘shing.'),
             '<table>\n  <tr><th>Flower</th><th>Color</th><th>Price</th></tr>\n  <tr><td>Rose</td><td>Red</td><td>4</td></tr>\n  <tr><td>Tulip</td><td>Pink</td><td>3</td></tr>\n  <tr><td>Lily</td><td>White</td><td>5</td></tr>\n</table>', TABLE),
        task('Часы работы бассейна', 'Hovuzning ish vaqti',
             ('Дайте таблице название Pool Hours через caption.', 'Разделите шапку и данные через thead и tbody. Дни сделайте заголовками строк через th.'),
             ('caption bilan Pool Hours nomini bering.', 'Sarlavha va ma’lumotlarni thead hamda tbody orqali ajrating. Kunlarni th orqali qator sarlavhasi qiling.'),
             '<table>\n  <caption>Pool Hours</caption>\n  <thead><tr><th>Day</th><th>Open</th><th>Close</th></tr></thead>\n  <tbody>\n    <tr><th>Monday</th><td>9:00</td><td>18:00</td></tr>\n    <tr><th>Sunday</th><td>10:00</td><td>15:00</td></tr>\n  </tbody>\n</table>', TABLE),
        task('Очки на викторине', 'Viktorina ballari',
             ('Запишите три раунда с очками в tbody. В первой строке сделайте заголовки.', 'В tfoot покажите Total и сумму 15 по образцу.'),
             ('Uch bosqich ballarini tbody ga yozing. Birinchi qatorda sarlavhalar bo‘lsin.', 'tfoot da namunadagi kabi Total va 15 yig‘indisini ko‘rsating.'),
             '<table>\n  <thead><tr><th>Round</th><th>Points</th></tr></thead>\n  <tbody><tr><td>One</td><td>4</td></tr><tr><td>Two</td><td>5</td></tr><tr><td>Three</td><td>6</td></tr></tbody>\n  <tfoot><tr><th>Total</th><td>15</td></tr></tfoot>\n</table>', TABLE),
        task('Расписание репетиций', 'Mashq jadvali',
             ('Добавьте одну общую шапку Music Room на три столбца.', 'Ниже сделайте столбцы Day, Group и Time. Добавьте две репетиции по образцу.'),
             ('Uch ustunga yoyilgan Music Room umumiy sarlavhasini qo‘shing.', 'Pastiga Day, Group va Time ustunlari hamda namunadagi ikki mashqni yozing.'),
             '<table>\n  <tr><th colspan="3">Music Room</th></tr>\n  <tr><th>Day</th><th>Group</th><th>Time</th></tr>\n  <tr><td>Tuesday</td><td>Band</td><td>16:00</td></tr>\n  <tr><td>Friday</td><td>Choir</td><td>14:00</td></tr>\n</table>', TABLE),
        task('Распределение комнат', 'Xonalarni taqsimlash',
             ('Сделайте шапку Workshop Rooms на всю таблицу.', 'Объедините Blue Room по вертикали для двух мастерских. Green Room оставьте отдельной строкой. Проверьте, что в таблице два столбца.'),
             ('Butun jadvalga yoyilgan Workshop Rooms sarlavhasini yozing.', 'Blue Room ni ikki mashg‘ulot uchun tik birlashtiring. Green Room alohida qatorda qolsin. Jadvalda ikki ustun borligini tekshiring.'),
             '<table>\n  <tr><th colspan="2">Workshop Rooms</th></tr>\n  <tr><th>Room</th><th>Activity</th></tr>\n  <tr><td rowspan="2">Blue Room</td><td>Draw</td></tr>\n  <tr><td>Paint</td></tr>\n  <tr><td>Green Room</td><td>Sing</td></tr>\n</table>', TABLE),
    )),
    ('html-homework-fields', (
        task('Табличка для участника', 'Ishtirokchi uchun nishon',
             ('Сделайте два поля Badge name и School. Свяжите подписи через for и разные id.', 'Укажите разные name. Добавьте кнопку Make badge и проверьте фокус по клику на подпись.'),
             ('Badge name va School maydonlarini yozing. Yozuvlarni for va turli id bilan bog‘lang.', 'Turli name yozing. Make badge tugmasini qo‘shing va yozuv bosilganda fokusni sinang.'),
             '<h1>Make a Badge</h1>\n<form>\n  <p><label for="badge">Badge name</label> <input id="badge" name="badge"></p>\n  <p><label for="school">School</label> <input id="school" name="school"></p>\n  <button type="submit">Make badge</button>\n</form>'),
        task('Письмо организатору', 'Tashkilotchiga xabar',
             ('Соберите форму Contact Us с обязательным полем Email и текстовым полем Subject.', 'Укажите подходящие типы, подпишите поля и добавьте кнопку Send. В локальном файле попробуйте адрес без @.'),
             ('Majburiy Email va Subject matn maydonli Contact Us formasini tuzing.', 'Mos turlar va yozuvlar bering, Send tugmasini qo‘shing. Mahalliy faylda @ siz manzilni sinang.'),
             '<h1>Contact Us</h1>\n<form>\n  <p><label>Email <input name="email" type="email" required></label></p>\n  <p><label>Subject <input name="subject" type="text"></label></p>\n  <button type="submit">Send</button>\n</form>'),
        task('Прокат велосипедов', 'Velosiped ijarasi',
             ('Сделайте поля Bikes от 1 до 4 и Hours от 1 до 8. Начальные значения 1 и 2.', 'Добавьте Book и Reset. Измените оба числа, затем проверьте, что Reset вернул 1 и 2.'),
             ('Bikes maydoni 1 dan 4 gacha, Hours 1 dan 8 gacha bo‘lsin. Dastlabki qiymatlar 1 va 2.', 'Book va Reset ni qo‘shing. Ikkala sonni o‘zgartirib, Reset 1 va 2 ni qaytarishini tekshiring.'),
             '<h1>Rent a Bike</h1>\n<form>\n  <p><label>Bikes <input type="number" name="bikes" min="1" max="4" value="1"></label></p>\n  <p><label>Hours <input type="number" name="hours" min="1" max="8" value="2"></label></p>\n  <button type="submit">Book</button>\n  <button type="reset">Reset</button>\n</form>'),
        task('Новый пароль', 'Yangi parol',
             ('Добавьте два обязательных поля New password и Repeat password.', 'Оба поля должны скрывать введённые символы. Сделайте кнопку Update и отдельную кнопку Help с type="button". Для пробы используйте вымышленный пароль.'),
             ('New password va Repeat password uchun ikkita majburiy maydon yozing.', 'Ikkala maydon belgilarni yashirsin. Update va type="button" li Help tugmasini qo‘shing. Sinovda o‘ylab topilgan parol ishlating.'),
             '<form>\n  <p><label>New password <input name="password" type="password" required></label></p>\n  <p><label>Repeat password <input name="repeat" type="password" required></label></p>\n  <button type="submit">Update</button>\n  <button type="button">Help</button>\n</form>'),
        task('Заявка на экскурсию', 'Sayohatga ariza',
             ('Создайте поля Name, Email и Seats. Имя и почта обязательны, число мест от 1 до 6.', 'Добавьте кнопки Reserve и Reset. Проверьте, что подписи переводят фокус, а сброс возвращает число мест к 1.'),
             ('Name, Email va Seats maydonlarini tuzing. Ism va email majburiy, joylar soni 1 dan 6 gacha.', 'Reserve va Reset ni qo‘shing. Yozuvlar fokus berishini, Reset joylar sonini 1 ga qaytarishini tekshiring.'),
             '<h1>Book a Tour</h1>\n<form>\n  <p><label>Name <input name="name" required></label></p>\n  <p><label>Email <input name="email" type="email" required></label></p>\n  <p><label>Seats <input name="seats" type="number" min="1" max="6" value="1"></label></p>\n  <button type="submit">Reserve</button>\n  <button type="reset">Reset</button>\n</form>'),
    )),
    ('html-homework-choices', (
        task('Запись на экскурсию в музей', 'Muzey sayohatiga yozilish',
             ('Сделайте две группы radio с отдельными legend. В первой выбирают время, во второй язык.', 'Укажите два разных name. Morning и English выбраны при открытии. Убедитесь, что переключение языка не сбрасывает время.'),
             ('Alohida legend bilan ikkita radio guruh tuzing. Birinchisida vaqt, ikkinchisida til tanlanadi.', 'Ikki xil name yozing. Avval Morning va English tanlansin. Tilni almashtirish vaqtni o‘zgartirmasligini tekshiring.'),
             '<form>\n  <fieldset><legend>Time</legend>\n    <label><input type="radio" name="time" value="morning" checked> Morning</label>\n    <label><input type="radio" name="time" value="evening"> Evening</label>\n  </fieldset>\n  <fieldset><legend>Language</legend>\n    <label><input type="radio" name="language" value="en" checked> English</label>\n    <label><input type="radio" name="language" value="uz"> Uzbek</label>\n  </fieldset>\n</form>'),
        task('Добавки к завтраку', 'Nonushtaga qo‘shimchalar',
             ('Сделайте три независимых checkbox для Fruit, Honey и Nuts.', 'Сначала отметьте только Fruit. Добавьте Reset и убедитесь, что можно отметить несколько добавок одновременно.'),
             ('Fruit, Honey va Nuts uchun uchta mustaqil checkbox yozing.', 'Avval faqat Fruit belgilansin. Reset qo‘shib, bir paytda bir nechta qo‘shimchani belgilashni tekshiring.'),
             '<form>\n  <fieldset><legend>Breakfast Extras</legend>\n    <p><label><input type="checkbox" name="fruit" value="yes" checked> Fruit</label></p>\n    <p><label><input type="checkbox" name="honey" value="yes"> Honey</label></p>\n    <p><label><input type="checkbox" name="nuts" value="yes"> Nuts</label></p>\n  </fieldset>\n  <button type="reset">Reset</button>\n</form>'),
        task('Заказ в студии печати', 'Bosma studiyasida buyurtma',
             ('Соберите два подписанных select для Size и Paper. Дайте вариантам короткие value.', 'По умолчанию выберите Medium и Matte. Добавьте поле примечания на три строки и кнопку Order.'),
             ('Size va Paper uchun yozuvli ikkita select tuzing. Variantlarga qisqa value bering.', 'Avval Medium va Matte tanlansin. Uch qatorli izoh maydoni va Order tugmasini qo‘shing.'),
             '<form>\n  <p><label>Size <select name="size"><option value="s">Small</option><option value="m" selected>Medium</option></select></label></p>\n  <p><label>Paper <select name="paper"><option value="matte" selected>Matte</option><option value="glossy">Glossy</option></select></label></p>\n  <p><label>Note<br><textarea name="note" rows="3"></textarea></label></p>\n  <button type="submit">Order</button>\n</form>'),
        task('Фото для выставки', 'Ko‘rgazmaga surat',
             ('Сделайте форму POST на /entry/ с форматом для отправки файла. Добавьте Photo и подпишите поле.', 'Добавьте видимое поле Event только для чтения и скрытое поле category со значением art. Выберите файл в предпросмотре.'),
             ('/entry/ manziliga fayl uzatish shakli bilan POST forma tuzing. Photo maydonini yozuv bilan qo‘shing.', 'Faqat o‘qiladigan Event va art qiymatli yashirin category maydonlarini yozing. Namuna oynasida fayl tanlang.'),
             '<form action="/entry/" method="post" enctype="multipart/form-data">\n  <p><label>Event <input name="event" value="Art Show" readonly></label></p>\n  <p><label>Photo <input name="photo" type="file"></label></p>\n  <input type="hidden" name="category" value="art">\n  <button type="submit">Send</button>\n</form>'),
        task('Поиск сеанса', 'Seans qidirish',
             ('Соберите форму GET на /shows/ с поисковым полем q и списком day. По умолчанию выбран Friday.', 'Добавьте флажок Free only и кнопку Find. Выпишите три пары, которые получит сервер, если ввести film, оставить Friday и отметить флажок.'),
             ('/shows/ uchun q qidiruv maydoni va day ro‘yxatli GET forma tuzing. Avval Friday tanlansin.', 'Free only katagi va Find tugmasini qo‘shing. film yozilsa, Friday qolsa va katak belgilansa, server oladigan uch juftni yozing.'),
             '<form action="/shows/" method="get">\n  <p><label>Film <input type="search" name="q" required></label></p>\n  <p><label>Day <select name="day"><option value="fri" selected>Friday</option><option value="sat">Saturday</option></select></label></p>\n  <p><label><input type="checkbox" name="free" value="yes"> Free only</label></p>\n  <button type="submit">Find</button>\n</form>'),
    )),
)


# 2026-11-14: lesson 03 homework gets one formatting and one semantic task
# (replacing tasks 3 and 4; paths stay in 1, 2 and 5).
NOTE = task('Заметка по химии', 'Kimyo bo‘yicha qayd',
    ('Соберите заметку Science Notes.', 'Формулу воды запишите через sub: H₂O. Площадь 9 m² — через sup.', 'Слово important сделайте важным через strong, а правило Always wash your hands выделите через mark.', 'Ниже добавьте абзац, где слово old зачёркнуто через s.'),
    ('Science Notes qaydini tuzing.', 'Suv formulasini sub bilan yozing: H₂O. 9 m² maydonni sup bilan yozing.', 'important so‘zini strong bilan muhim qiling, Always wash your hands qoidasini mark bilan ajrating.', 'Pastga old so‘zi s bilan chizilgan abzats qo‘shing.'),
    """<h1>Science Notes</h1>
<p>Water is H<sub>2</sub>O.</p>
<p>The room is 9 m<sup>2</sup>.</p>
<p>This is <strong>important</strong>: <mark>Always wash your hands</mark>.</p>
<p>The <s>old</s> rule is gone.</p>""")
CAFE = task('Сайт кафе из блоков', 'Bloklardan kafe sayti',
    ('Соберите страницу кафе: header с названием Green Cafe, nav с двумя ссылками-якорями Menu и Contact.', 'В main сделайте два section с id menu и contact, в каждом заголовок h2 и абзац.', 'В меню цену 5$ выделите через mark.', 'В footer добавьте ссылку Map, которая открывается в новой вкладке.'),
    ('Kafe sahifasini tuzing: Green Cafe nomli header, Menu va Contact langar havolali nav.', 'main ichida menu va contact id li ikkita section qiling, har birida h2 sarlavha va abzats bo‘lsin.', 'Menyudagi 5$ narxni mark bilan ajrating.', 'footer ga yangi oynada ochiladigan Map havolasini qo‘shing.'),
    """<header>
  <h1>Green Cafe</h1>
</header>
<nav>
  <a href="#menu">Menu</a> · <a href="#contact">Contact</a>
</nav>
<main>
  <section id="menu">
    <h2>Menu</h2>
    <p>Green tea <mark>5$</mark></p>
  </section>
  <section id="contact">
    <h2>Contact</h2>
    <p>Open every day.</p>
  </section>
</main>
<footer>
  <a href="https://example.com" target="_blank">Map</a>
</footer>""")

HOMEWORK = tuple(
    (slug, (tasks[0], tasks[1], NOTE, CAFE, tasks[4])) if slug == 'html-homework-paths' else (slug, tasks)
    for slug, tasks in HOMEWORK
)

# 2026-11-14: Evol-style redesign replaces whole homework sets lesson by lesson.
from .html_homework_v2 import REDESIGNED  # noqa: E402
HOMEWORK = tuple((slug, REDESIGNED.get(slug, tasks)) for slug, tasks in HOMEWORK)

# 2026-11-20: form homework of HTML 05/06 in the login-form style, no hidden field.
from .html_form_tasks import HOMEWORK_FORMS, apply  # noqa: E402
HOMEWORK = apply(HOMEWORK, HOMEWORK_FORMS)
