"""Original concise examples, selected from the six HTML slide topics.
Source mapping and corrections: docs/HTML_REFERENCE.md. Code shared by RU/UZ.
"""
SLUG = 'html-reference'
# key, title (syntax), RU explanation, UZ explanation, code, RU caution, UZ caution
ENTRIES = [
('document-structure','<!DOCTYPE html> · <html> · <head> · <body>',
 'Каркас страницы. DOCTYPE включает стандартный режим HTML; html содержит документ, head — служебные сведения, body — видимое содержание.',
 'Sahifa tuzilishi. DOCTYPE standart HTML rejimini yoqadi; html hujjatni, head xizmat maʼlumotlarini, body ko‘rinadigan mazmunni saqlaydi.',
 '<!DOCTYPE html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8">\n    <title>Learning journal</title>\n  </head>\n  <body>\n    <h1>Learning journal</h1>\n    <p>Day 1: HTML</p>\n  </body>\n</html>',
 'DOCTYPE — декларация, а не тег. В результате видна только область body; заголовок вкладки показан в коде.',
 'DOCTYPE teg emas, deklaratsiya. Natijada faqat body ko‘rinadi; brauzer varag‘i nomi kodda berilgan.'),
('document-metadata','<title> · <meta>',
 'title задаёт название вкладки, charset — кодировку, viewport помогает странице соответствовать ширине устройства. Эти элементы находятся в head.',
 'title brauzer varag‘i nomini, charset kodlashni belgilaydi. viewport sahifani qurilma eniga moslashtirishga yordam beradi. Bular head ichida yoziladi.',
 '<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1">\n  <title>My course</title>\n</head>\n<body>\n  <p>HTML → Python → Django</p>\n</body>\n</html>',
 'Метаданные не рисуют текст внутри страницы. viewport сам по себе не делает всю вёрстку адаптивной.',
 'Metamaʼlumotlar sahifa ichida matn chizmaydi. viewportning o‘zi barcha maketlarni moslashuvchan qilmaydi.'),
('text-headings','<h1>–<h6>',
 'Заголовки обозначают уровни разделов: h1 — тема страницы, h2 — раздел, h3 — подраздел. Размер можно менять CSS, не нарушая смысловую структуру.',
 'Sarlavhalar bo‘lim darajasini bildiradi: h1 — sahifa mavzusi, h2 — bo‘lim, h3 — kichik bo‘lim. O‘lchamni CSS bilan o‘zgartirish mumkin.',
 '<h1>Python course</h1>\n<h2>Getting started</h2>\n<h3>Install Python</h3>\n<h4>Windows</h4>\n<h5>Installer options</h5>\n<h6>Notes</h6>',
 'Выбирайте уровень по вложенности, а не ради размера шрифта.', 'Darajani shrift o‘lchamiga emas, bo‘lim tuzilishiga qarab tanlang.'),
('text-paragraph','<p>',
 'Отдельный абзац текста. Браузер обычно оставляет отступ до и после него. Несколько пробелов и переводов строки внутри текста схлопываются.',
 'Alohida matn abzatsi. Brauzer odatda undan oldin va keyin bo‘sh joy qoldiradi. Matndagi ketma-ket bo‘shliqlar va yangi qatorlar birlashadi.',
 '<p>First, read the example.</p>\n<p>Then, try it yourself.</p>',
 'Не вкладывайте div или другой p внутрь p: браузер перестроит такую разметку.', 'p ichiga div yoki boshqa p qo‘ymang: brauzer bunday tuzilmani o‘zgartiradi.'),
('text-break','<br>',
 'Перенос строки внутри одного текста, например в адресе. Закрывающего тега нет.',
 'Bitta matn ichida yangi qator, masalan manzil yozishda. Yopuvchi tegi yo‘q.',
 '<p>Learning Universe<br>Samarkand, Uzbekistan</p>',
 'Для расстояния между блоками используйте CSS, а не цепочку br.', 'Bloklar orasidagi masofa uchun ketma-ket br emas, CSS ishlating.'),
('text-rule','<hr>',
 'Тематическая граница между частями текста. Обычно отображается горизонтальной линией. Непарный элемент.',
 'Matn qismlari orasidagi mavzu chegarasi. Odatda gorizontal chiziq ko‘rinishida chiqadi. Juftsiz element.',
 '<p>Lesson notes</p>\n<hr>\n<p>Independent practice</p>',
 'Не требует </hr>. Для чисто декоративной линии подходит CSS border.', '</hr> kerak emas. Faqat bezak uchun CSS border mos keladi.'),
('text-containers','<div> · <span>',
 'div группирует блок содержимого; span выделяет часть строки. Сами по себе они не добавляют особого смысла или оформления.',
 'div mazmun blokini guruhlaydi; span satrning bir qismini ajratadi. Ularning o‘zi maxsus maʼno yoki bezak bermaydi.',
 '<div>\n  <h2>Course card</h2>\n  <p>Language: <span>Python</span></p>\n</div>\n<div>Next course: Django</div>',
 'class и id пригодятся для CSS. id должен быть уникален в документе.', 'class va id CSS uchun kerak bo‘ladi. Hujjatda id takrorlanmasligi kerak.'),
('links-lists','<ul> · <ol> · <li>',
 'ul — список без значимого порядка; ol — последовательность шагов. Каждый пункт помещается в li. У ol атрибут start меняет начальный номер.',
 'ul — tartibi muhim bo‘lmagan ro‘yxat; ol — qadamlar ketma-ketligi. Har bir band li ichida yoziladi. olning start atributi boshlang‘ich raqamni o‘zgartiradi.',
 '<ul>\n  <li>Notebook</li>\n  <li>Browser</li>\n</ul>\n<ol start="1">\n  <li>Create index.html</li>\n  <li>Open it in a browser</li>\n</ol>',
 'li принадлежит списку; не имитируйте список ручными цифрами и br.', 'li ro‘yxat ichida bo‘ladi; ro‘yxatni qo‘lda raqam va br bilan yasamang.'),
('links-anchor','<a> · href · id',
 'a с href создаёт ссылку. Значение #practice ведёт к элементу с id="practice" на той же странице. Полный HTTPS-адрес ведёт на другой сайт.',
 'href atributli a havola yaratadi. #practice qiymati shu sahifadagi id="practice" elementiga olib boradi. To‘liq HTTPS manzili boshqa saytga olib boradi.',
 '<a href="#practice">Go to practice ↓</a>\n<p>Read the lesson first.</p>\n<h2 id="practice">Practice</h2>\n<p>Create your own link.</p>',
 'Имя после # должно совпадать с id. В демонстрации работают внутренние якоря; внешние переходы отключены.',
 '# dan keyingi nom id bilan bir xil bo‘lishi kerak. Namuna ichida ichki havolalar ishlaydi; tashqi o‘tishlar o‘chirilgan.'),
('media-paths','href · src · ./ · ../',
 'course.html — файл рядом; images/course.svg — файл в дочерней папке; ../index.html — уровнем выше; /courses/ — путь от корня сайта. https://example.com/ — полный URL.',
 'course.html — yonidagi fayl; images/course.svg — ichki papkadagi fayl; ../index.html — bir pog‘ona yuqorida; /courses/ — sayt ildizidan yo‘l. https://example.com/ — to‘liq URL.',
 '<a href="./course.html">Course</a><br>\n<a href="../index.html">Home</a><br>\n<a href="https://example.com/">External website</a>',
 'Файлы должны существовать по указанному пути. Здесь ссылки показаны без переходов: это примеры адресов.',
 'Fayllar ko‘rsatilgan yo‘lda mavjud bo‘lishi kerak. Bu yerda manzillar namuna sifatida ko‘rsatilgan, o‘tishlar o‘chirilgan.'),
('media-image','<img> · src · alt',
 'img вставляет изображение из src. alt описывает его смысл, если картинка недоступна или используется экранный диктор. width и height задают размеры числом в пикселях.',
 'img src manzilidagi rasmni qo‘shadi. Rasm ochilmasa yoki ekran o‘quvchisi ishlatilsa, alt uning mazmunini tushuntiradi. width va height piksel soni bilan o‘lcham beradi.',
 '<img src="images/course.svg"\n     alt="Orange orbit around a learning planet"\n     width="220" height="140">',
 'У img нет закрывающего тега. Образец course.svg встроен в демонстрацию; в своём проекте добавьте файл в папку images.',
 'imgning yopuvchi tegi yo‘q. course.svg namuna rasmi shu oynaga qo‘shilgan; o‘z loyihangizda faylni images papkasiga joylang.'),
('table-cells','<table> · <tr> · <th> · <td>',
 'table содержит табличные данные, tr — строку, th — заголовочную ячейку, td — обычную.',
 'table jadval maʼlumotlarini, tr qatorni, th sarlavha katagini, td oddiy katakni belgilaydi.',
 '<table>\n  <tr><th>Course</th><th>Hours</th></tr>\n  <tr><td>HTML</td><td>12</td></tr>\n  <tr><td>Python</td><td>36</td></tr>\n</table>',
 'Таблица нужна для данных, а не для раскладки страницы. В примере сохранён стандартный вид браузера без CSS-границ.',
 'Jadval sahifa maketi uchun emas, maʼlumotlar uchun kerak. Namuna CSS chegaralarisiz brauzerning odatiy ko‘rinishida.'),
('table-sections','<thead> · <tbody> · <tfoot>',
 'Группируют строки: заголовки, основные данные и итог. th может быть и в tbody, например заголовком строки; он не ограничен thead.',
 'Qatorlarni guruhlaydi: sarlavhalar, asosiy maʼlumotlar va yakun. th tbody ichida ham qator sarlavhasi bo‘lishi mumkin; faqat thead bilan cheklanmaydi.',
 '<table>\n  <thead><tr><th>Module</th><th>Tasks</th></tr></thead>\n  <tbody>\n    <tr><th>HTML</th><td>4</td></tr>\n    <tr><th>CSS</th><td>3</td></tr>\n  </tbody>\n  <tfoot><tr><th>Total</th><td>7</td></tr></tfoot>\n</table>',
 'Внутри этих групп сначала создайте tr, затем ячейки.', 'Bu guruhlar ichida avval tr, keyin kataklar yaratiladi.'),
('table-span','colspan · rowspan',
 'Атрибуты ячейки th или td: colspan занимает несколько столбцов, rowspan — несколько строк. Учитывайте занятые позиции в соседних строках.',
 'th yoki td katagi atributlari: colspan bir nechta ustunni, rowspan bir nechta qatorni egallaydi. Qo‘shni qatorlarda band o‘rinlarni hisobga oling.',
 '<table>\n  <tr><th colspan="2">Schedule</th></tr>\n  <tr><td rowspan="2">Monday</td><td>HTML</td></tr>\n  <tr><td>Practice</td></tr>\n</table>',
 'rowspan ставится на ячейку, не на tr. Не добавляйте лишнюю ячейку на уже занятую позицию.',
 'rowspan trga emas, katakka yoziladi. Band o‘ringa ortiqcha katak qo‘shmang.'),
('form-container','<form> · action · method',
 'form объединяет поля. action — адрес обработчика, method — способ передачи: GET обычно для поиска, POST для изменения данных. name становится ключом отправленного значения.',
 'form maydonlarni birlashtiradi. action — qayta ishlovchi manzili, method — yuborish usuli: GET odatda qidiruv, POST maʼlumotni o‘zgartirish uchun. name yuborilgan qiymat kaliti bo‘ladi.',
 '<form action="/search/" method="get">\n  <label for="q">Search courses</label>\n  <input id="q" name="q" type="search" required>\n  <button type="submit">Search</button>\n</form>',
 'Это демонстрация полей: отправка отключена. В Django POST-форма также требует CSRF-токен и серверную проверку.',
 'Bu maydonlar namunasi: yuborish o‘chirilgan. Djangoda POST forma CSRF tokeni va server tekshiruvini ham talab qiladi.'),
('form-label','<label> · for · id',
 'label задаёт доступное название поля. for ссылается на id: нажатие на подпись переводит фокус в поле. Можно также вложить input внутрь label.',
 'label maydonning tushunarli nomini beradi. for idga bog‘lanadi: yozuv bosilsa, maydon fokus oladi. inputni label ichiga ham joylash mumkin.',
 '<label for="student">Student name</label>\n<input id="student" name="student" type="text">',
 'placeholder — краткая подсказка, он не заменяет label.', 'placeholder qisqa maslahat; u label o‘rnini bosa olmaydi.'),
('form-input','<input> · text · email · password',
 'Непарное поле ввода. type выбирает поведение, name — ключ для сервера, value — начальное значение. password скрывает символы на экране.',
 'Juftsiz kiritish maydoni. type xatti-harakatni, name server uchun kalitni, value boshlang‘ich qiymatni belgilaydi. password belgilarni ekranda yashiradi.',
 '<p><label>Name <input name="name" type="text" value="Ali"></label></p>\n<p><label>Email <input name="email" type="email" placeholder="ali@example.com"></label></p>\n<p><label>Password <input name="password" type="password"></label></p>',
 'password не шифрует передачу. Используйте HTTPS и серверную проверку; здесь не вводите реальные пароли.',
 'password uzatishni shifrlamaydi. HTTPS va server tekshiruvi kerak; bu yerga haqiqiy parollarni kiritmang.'),
('form-choice','checkbox · radio',
 'checkbox — независимый флажок. Радиокнопки с одинаковым name образуют группу с одним выбором. value задаёт отправляемое значение.',
 'checkbox mustaqil belgi. Bir xil nameli radio tugmalari bitta tanlov guruhini hosil qiladi. value yuboriladigan qiymatni belgilaydi.',
 '<p><label><input type="checkbox" name="notes" value="yes"> Send notes</label></p>\n<label><input type="radio" name="language" value="ru" checked> RU</label>\n<label><input type="radio" name="language" value="uz"> UZ</label>',
 'Невыбранный checkbox обычно не отправляется. Для группы radio используйте одинаковый name и разные value.',
 'Belgilanmagan checkbox odatda yuborilmaydi. radio guruhida name bir xil, value har xil bo‘ladi.'),
('form-numeric','number · date · range',
 'Типы для числа, даты и диапазона. min, max и step ограничивают допустимые значения на стороне браузера.',
 'Son, sana va oraliq uchun turlar. min, max va step brauzerda ruxsat etilgan qiymatlarni cheklaydi.',
 '<p><label>Hours <input type="number" name="hours" min="1" max="8" value="2"></label></p>\n<p><label>Date <input type="date" name="date"></label></p>\n<p><label>Level <input type="range" name="level" min="1" max="5" value="3"></label></p>',
 'Внешний вид зависит от браузера. Все ограничения нужно повторно проверять на сервере.', 'Ko‘rinish brauzerga bog‘liq. Barcha cheklovlarni serverda yana tekshirish kerak.'),
('form-validation','required · placeholder · readonly · disabled',
 'required требует заполнения; placeholder подсказывает формат; readonly запрещает правку; disabled выключает поле. value задаёт начальное содержимое input.',
 'required to‘ldirishni talab qiladi; placeholder formatni ko‘rsatadi; readonly tahrirni taqiqlaydi; disabled maydonni o‘chiradi. value inputning boshlang‘ich qiymatini beradi.',
 '<p><label>Name <input name="name" required placeholder="Your name"></label></p>\n<p><label>Course <input name="course" value="HTML" readonly></label></p>\n<p><label>Group <input name="group" value="Not assigned" disabled></label></p>',
 'disabled не отправляется с формой, readonly отправляется. Ни один атрибут не заменяет проверку прав на сервере.',
 'disabled forma bilan yuborilmaydi, readonly yuboriladi. Bu atributlar serverdagi ruxsat tekshiruvini almashtirmaydi.'),
('form-textarea','<textarea>',
 'Многострочный ввод. Начальный текст помещается между тегами, rows задаёт видимую высоту в строках; name используется сервером.',
 'Ko‘p qatorli matn maydoni. Boshlang‘ich matn teglar orasiga yoziladi, rows ko‘rinadigan qatorlar sonini beradi; name serverda ishlatiladi.',
 '<label for="note">Learning note</label><br>\n<textarea id="note" name="note" rows="4" cols="28">Today I learned HTML.</textarea>',
 'В отличие от input, начальный текст задаётся не атрибутом value.', 'inputdan farqli ravishda, boshlang‘ich matn value atributida berilmaydi.'),
('form-select','<select> · <option>',
 'select предлагает набор вариантов option. Пользователь видит текст, сервер получает value выбранного пункта. selected задаёт начальный выбор.',
 'select option variantlarini taklif qiladi. Foydalanuvchi matnni ko‘radi, server tanlangan bandning value qiymatini oladi. selected boshlang‘ich tanlovni beradi.',
 '<label for="course">Course</label>\n<select id="course" name="course">\n  <option value="html">HTML</option>\n  <option value="python" selected>Python</option>\n  <option value="django">Django</option>\n</select>',
 'Не забудьте name на select; одного id недостаточно для передачи значения.', 'selectda nameni unutmang; qiymat yuborish uchun idning o‘zi yetarli emas.'),
('form-buttons','<button> · submit · reset · button',
 'submit отправляет форму, reset возвращает исходные значения, button сам по себе ничего не отправляет. Текст кнопки находится между тегами.',
 'submit formani yuboradi, reset boshlang‘ich qiymatlarni tiklaydi, button o‘zi hech narsa yubormaydi. Tugma matni teglar orasida bo‘ladi.',
 '<form>\n  <label>Name <input name="name" value="Ali"></label>\n  <p>\n    <button type="submit">Send</button>\n    <button type="reset">Reset</button>\n    <button type="button">Other action</button>\n  </p>\n</form>',
 'Укажите type явно. Измените Ali и нажмите Reset: вернётся Ali. Send здесь заблокирован, Other action требует отдельной логики.',
 'typeni aniq yozing. Alini o‘zgartirib Reset bosing: Ali qaytadi. Send bu yerda bloklangan, Other action uchun alohida mantiq kerak.'),
('form-upload','file · enctype',
 'file выбирает файл. Чтобы файл ушёл на сервер, в form нужны method="post" и enctype="multipart/form-data" (упаковка «по частям»).',
 'file fayl tanlaydi. Fayl serverga ketishi uchun form da method="post" va enctype="multipart/form-data" («qismlarga bo‘lib» joylash) kerak.',
 '<form method="post" action="/upload/" enctype="multipart/form-data">\n  <p>\n    <label for="assignment">Assignment</label>\n    <input type="file" id="assignment" name="assignment">\n  </p>\n  <button type="submit">Upload</button>\n</form>',
 'Файл в этой демонстрации никуда не отправляется. Без enctype сервер получит только имя файла.',
 'Bu namunada fayl hech qayerga yuborilmaydi. enctype bo‘lmasa, server faqat fayl nomini oladi.'),
]

# Revision 2: one element per entry. The table example and Russian table
# definitions below are transcribed from the screenshots supplied by the user.
LEGACY_ENTRIES = ENTRIES
SCREENSHOT_TABLE = '''<table border="2">
    <caption>Programming</caption>
    <tr>
        <th>Frontend</th>
        <th>Backend</th>
    </tr>
    <tr>
        <td>JavaScript</td>
        <td>Node.js</td>
    </tr>
</table>'''
SPLIT = {
 'document-structure': [
  ('doctype','<!DOCTYPE html>','Объявляет тип HTML-документа.','HTML hujjat turini eʼlon qiladi.'),
  ('html','<html>','Корневой элемент документа.','Hujjatning asosiy elementi.'),
  ('head','<head>','Содержит служебные сведения о странице.','Sahifaning xizmat maʼlumotlarini saqlaydi.'),
  ('body','<body>','Содержит видимую часть страницы.','Sahifaning ko‘rinadigan qismini saqlaydi.')],
 'document-metadata': [
  ('title','<title>','Задаёт название вкладки браузера.','Brauzer varag‘i nomini belgilaydi.'),
  ('meta','<meta>','Задаёт метаданные: например, кодировку документа.','Metamaʼlumotlarni, masalan hujjat kodlashini belgilaydi.')],
 'text-containers': [
  ('div','<div>','Группирует содержимое в блочный контейнер.','Mazmunni blok konteyneriga guruhlaydi.'),
  ('span','<span>','Выделяет часть текста внутри строки.','Satr ichidagi matn qismini ajratadi.')],
 'links-lists': [
  ('ul','<ul>','Создаёт маркированный список.','Belgili ro‘yxat yaratadi.'),
  ('ol','<ol>','Создаёт нумерованный список.','Raqamlangan ro‘yxat yaratadi.'),
  ('li','<li>','Определяет отдельный пункт списка.','Ro‘yxatning alohida bandini belgilaydi.')],
 'table-cells': [
  ('table','<table>','Создаёт таблицу.','Jadval yaratadi.'),
  ('caption','<caption>','Определяет наименование таблицы.','Jadval nomini belgilaydi.'),
  ('tr','<tr>','Определяет строку таблицы.','Jadval qatorini belgilaydi.'),
  ('th','<th>','Определяет заголовочную ячейку таблицы.','Jadval sarlavha katagini belgilaydi.'),
  ('td','<td>','Определяет ячейку данных таблицы.','Jadval maʼlumot katagini belgilaydi.')],
 'table-sections': [
  ('thead','<thead>','Объединяет строки заголовка таблицы.','Jadval sarlavha qatorlarini birlashtiradi.'),
  ('tbody','<tbody>','Объединяет основные строки данных.','Asosiy maʼlumot qatorlarini birlashtiradi.'),
  ('tfoot','<tfoot>','Объединяет итоговые строки таблицы.','Jadvalning yakuniy qatorlarini birlashtiradi.')],
 'table-span': [
  ('colspan','colspan','Задаёт число столбцов, занимаемых ячейкой.','Katak egallaydigan ustunlar sonini belgilaydi.'),
  ('rowspan','rowspan','Задаёт число строк, занимаемых ячейкой.','Katak egallaydigan qatorlar sonini belgilaydi.')],
 'form-select': [
  ('select','<select>','Создаёт список для выбора значения.','Qiymat tanlash ro‘yxatini yaratadi.'),
  ('option','<option>','Определяет один вариант в списке select.','select ro‘yxatidagi bitta variantni belgilaydi.')],
}
ENTRIES = []
for entry in LEGACY_ENTRIES:
    key, title, ru, uz, code, note_ru, note_uz = entry
    if key in SPLIT:
        group = key.split('-')[0]
        for suffix, tag, explanation_ru, explanation_uz in SPLIT[key]:
            example = SCREENSHOT_TABLE if key == 'table-cells' else code
            if group == 'table' and key != 'table-cells':
                example = example.replace('<table>', '<table border="2">')
            if key == 'table-cells':
                notes = (
                    'Основное содержимое таблицы заключается в тег <table>…</table>. В этом примере border="2" показывает границы ячеек.',
                    'Jadval mazmuni <table>…</table> ichida yoziladi. Bu namunada border="2" katak chegaralarini ko‘rsatadi.')
            else:
                notes = (note_ru, note_uz)
            ENTRIES.append((f'{group}-{suffix}', tag, explanation_ru, explanation_uz, example, *notes))
    else:
        # A tag and its attributes are not separate elements. Keep attributes
        # in the explanation/code rather than crowding the tag column.
        titles = {'links-anchor':'<a>', 'media-image':'<img>', 'form-container':'<form>',
                  'form-label':'<label>', 'form-input':'<input>', 'form-buttons':'<button>'}
        ENTRIES.append((key, titles.get(key,title), ru, uz, code, note_ru, note_uz))

# Tables show their lines with the border attribute (owner 2026-11-16: no CSS in HTML).


# 2026-11-14 owner-approved additions (text formatting, comments,
# link target, semantic layout). Inserted after an existing key of the group.
ADDITIONS = [
('document-meta', ('document-semantic', '<header> · <nav> · <main> · <section> · <footer>',
 'Семантические теги (блоки с понятным названием). header — шапка, nav — меню, main — главное содержимое, section — раздел с заголовком, footer — подвал. Внешне это обычные блоки, как div.',
 'Semantik teglar (tushunarli nomli bloklar). header — sarlavha qismi, nav — menyu, main — asosiy mazmun, section — sarlavhali bo‘lim, footer — pastki qism. Tashqi ko‘rinishi div kabi oddiy blok.',
 '<header>\n  <h1>Book Club</h1>\n</header>\n<nav>\n  <a href="#books">Books</a>\n</nav>\n<main>\n  <section id="books">\n    <h2>Books</h2>\n    <p>One book a month.</p>\n  </section>\n</main>\n<footer>\n  <p>Room 12</p>\n</footer>',
 'main пишется один раз на странице. В Django header, nav и footer обычно лежат в общем шаблоне base.html.',
 'main sahifada bir marta yoziladi. Django da header, nav va footer odatda umumiy base.html shablonida turadi.')),
('text-span', ('text-format', '<b> · <strong> · <i> · <em> · <u> · <s> · <mark>',
 'Теги форматирования (меняют вид части текста). b и strong — жирный, i и em — курсив, u — подчёркнутый, s — зачёркнутый, mark — выделение маркером. Все строчные и парные.',
 'Formatlash teglari (matn bo‘lagi ko‘rinishini o‘zgartiradi). b va strong — qalin, i va em — kursiv, u — tagiga chizilgan, s — ustidan chizilgan, mark — marker bilan ajratish. Hammasi satr ichidagi va juft.',
 '<p>Buy <b>two</b> books.</p>\n<p>Do <strong>not</strong> touch the wire.</p>\n<p>The word <i>hello</i> is English.</p>\n<p>Please read <em>this</em> page.</p>\n<p>Price: <s>10$</s> <mark>7$</mark></p>\n<p><u>Sale</u> ends on Friday.</p>',
 'strong = «важно», b = «просто жирно»; em = ударение, i = «другое слово». Подчёркивание u похоже на ссылку — используйте редко.',
 'strong = «muhim», b = «shunchaki qalin»; em = urg‘u, i = «boshqa so‘z». u tagiga chizish havolaga o‘xshaydi — kam ishlating.')),
('text-format', ('text-small', '<small> · <sub> · <sup>',
 'small — мелкий текст для примечаний. sub — нижний индекс (H₂O), sup — верхний индекс (м², 2³).',
 'small — izohlar uchun mayda matn. sub — pastki indeks (H₂O), sup — yuqori indeks (m², 2³).',
 '<p>Water is H<sub>2</sub>O.</p>\n<p>Area: 5 m<sup>2</sup></p>\n<p><small>Price without delivery.</small></p>',
 'Запомните: sub — bottom (вниз), sup — up (вверх).', 'Eslab qoling: sub — bottom (pastga), sup — up (yuqoriga).')),
('text-small', ('text-comment', '<!-- -->',
 'Комментарий (заметка в коде, которую браузер не показывает). Помогает оставить подсказку или временно отключить кусок кода.',
 'Izoh (kod ichidagi, brauzer ko‘rsatmaydigan eslatma). Eslatma qoldirish yoki kod bo‘lagini vaqtincha o‘chirib qo‘yishga yordam beradi.',
 '<h1>Book Club</h1>\n<!-- This note is only for the author -->\n<p>We meet on Friday.</p>',
 'Горячая клавиша в VS Code: Ctrl + / (на Mac — Cmd + /). Комментарий виден любому, кто откроет код страницы.',
 'VS Code dagi tezkor tugma: Ctrl + / (Mac da Cmd + /). Izohni sahifa kodini ochgan har kim ko‘radi.')),
('links-anchor', ('links-target', 'target="_blank"',
 'Открывает ссылку в новой вкладке, а текущая страница остаётся открытой. Добавляется в тег a.',
 'Havolani yangi oynada ochadi, joriy sahifa esa ochiq qoladi. a tegiga qo‘shiladi.',
 '<a href="https://example.com">Open here</a>\n<a href="https://example.com" target="_blank">Open in a new tab</a>',
 'Используйте для чужих сайтов. В предпросмотре справочника переходы на другие сайты отключены — проверьте у себя.',
 'Boshqa saytlar uchun ishlating. Qo‘llanma ko‘rinishida boshqa saytlarga o‘tish o‘chirilgan — o‘zingizda tekshiring.')),
]
for after, entry in ADDITIONS:
    index = next(i for i, e in enumerate(ENTRIES) if e[0] == after)
    ENTRIES.insert(index + 1, entry)
