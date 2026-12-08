"""Two bilingual Bulma lessons, their compact reference, and transfer exercises."""
from textwrap import dedent

from .web.common import check, lab, lesson, screen


def html(text):
    return dedent(text).strip()


CDN = "https://cdn.jsdelivr.net/npm/bulma@1.0.4/css/bulma.min.css"
INSTALL = html(f"""
    <!doctype html>
    <html lang="en">
    <head>
      <meta charset="utf-8">
      <meta name="viewport" content="width=device-width, initial-scale=1">
      <link rel="stylesheet" href="{CDN}">
      <title>Study Club</title>
    </head>
    <body>
      <section class="section">
        <div class="container">
          <h1 class="title">Study Club</h1>
          <p class="subtitle">Learn together.</p>
        </div>
      </section>
    </body>
    </html>
""")
BUTTONS = html("""
    <div class="buttons">
      <a class="button is-primary" href="#schedule">View schedule</a>
      <button class="button is-outlined" type="button">Show details</button>
    </div>
    <h2 id="schedule" class="title is-4">Schedule</h2>
""")
COLUMNS = html("""
    <div class="columns">
      <div class="column is-two-thirds-tablet">
        <div class="box">This week</div>
      </div>
      <div class="column is-one-third-tablet">
        <div class="box">Room 2</div>
      </div>
    </div>
""")
PANEL = html("""
    <main class="section">
      <div class="container">
        <h1 class="title">Study Club</h1>
        <p class="subtitle">Pick a session for this week.</p>
        <div class="columns">
          <div class="column">
            <article class="box">
              <h2 class="title is-5">Build a page</h2>
              <p>Tuesday · Room 2</p>
            </article>
          </div>
          <div class="column">
            <article class="box">
              <h2 class="title is-5">Write a function</h2>
              <p>Thursday · Room 4</p>
            </article>
          </div>
        </div>
        <a class="button is-primary" href="#help">Ask a question</a>
        <p id="help" class="mt-4">Ask at the front desk.</p>
      </div>
    </main>
""")
NAVBAR = html("""
    <nav class="navbar" aria-label="Main navigation">
      <div class="navbar-brand">
        <a class="navbar-item" href="#workshops">Study Club</a>
      </div>
      <div class="navbar-menu is-active">
        <div class="navbar-start">
          <a class="navbar-item" href="#workshops">Workshops</a>
          <a class="navbar-item" href="#join">Join</a>
        </div>
      </div>
    </nav>
    <section class="section" id="workshops">
      <h2 class="title is-4">Workshops</h2>
    </section>
    <section class="section" id="join">
      <h2 class="title is-4">Join</h2>
    </section>
""")
CARD = html("""
    <article class="card">
      <div class="card-content">
        <h3 class="title is-5">HTML Lab</h3>
        <p class="content">Build your first page.</p>
      </div>
      <footer class="card-footer">
        <a class="card-footer-item" href="#join">Join the lab</a>
      </footer>
    </article>
    <p id="join" class="mt-4">Join at the front desk.</p>
""")
FORM = html("""
    <form method="post" action="/join/">
      <div class="field">
        <label class="label" for="email">Email</label>
        <div class="control">
          <input class="input" id="email" name="email" type="email"
                 aria-describedby="email-help" required>
        </div>
        <p class="help" id="email-help">Use your class email.</p>
      </div>
      <div class="field">
        <label class="label" for="workshop">Workshop</label>
        <div class="control">
          <div class="select is-fullwidth">
            <select id="workshop" name="workshop">
              <option value="html">HTML Lab</option>
              <option value="python">Python Lab</option>
            </select>
          </div>
        </div>
      </div>
      <button class="button is-primary" type="submit">Join</button>
    </form>
""")
PROJECT = html("""
    <header class="navbar" aria-label="Study Club">
      <nav class="navbar-brand" aria-label="Main navigation">
        <a class="navbar-item" href="#workshops">Workshops</a>
        <a class="navbar-item" href="#join">Join</a>
      </nav>
    </header>
    <main class="section">
      <div class="container">
        <h1 class="title">Study Club</h1>
        <section id="workshops" class="block">
          <h2 class="title is-4">Workshops</h2>
          <div class="columns">
            <div class="column">
              <article class="card">
                <div class="card-content">
                  <h3 class="title is-5">HTML Lab</h3>
                  <p>Build your first page.</p>
                </div>
              </article>
            </div>
            <div class="column">
              <article class="card">
                <div class="card-content">
                  <h3 class="title is-5">CSS Lab</h3>
                  <p>Style a page that fits any screen.</p>
                </div>
              </article>
            </div>
          </div>
        </section>
        <section id="join">
          <h2 class="title is-4">Join a workshop</h2>
          <form method="post" action="/join/">
            <div class="field">
              <label class="label" for="name">Name</label>
              <div class="control">
                <input class="input" id="name" name="name" required>
              </div>
            </div>
            <button class="button is-primary" type="submit">Join</button>
          </form>
        </section>
      </div>
    </main>
""")


def bulma_lesson(*args):
    return {**lesson(*args), "subject": "bulma"}


LESSONS = [
    bulma_lesson(
        17, "bulma-layout", "От готовых классов к странице", "Tayyor klasslardan sahifagacha",
        "Подключаем Bulma и собираем адаптивную страницу учебного клуба.",
        "Bulmani ulaymiz va o‘quv klubi uchun moslashuvchan sahifa yig‘amiz.",
        "Разметка HTML, class, Flexbox и основы адаптивности.",
        "HTML belgilash, class, Flexbox va moslashuvchanlik asoslari.",
        "Самостоятельно подключить CSS, собрать section → container → columns и проверить две ширины.",
        "CSSni mustaqil ulash, section → container → columns tuzish va ikki kenglikda tekshirish.",
        [
            screen("goal", "concept",
                "Зачем нужен CSS-фреймворк\nВ CSS вы сами писали отступы, размеры и цвета. Bulma уже содержит правила для распространённых задач. Вы пишете обычный HTML, назначаете классы и видите результат. Смысл тега и данные по-прежнему задаёте вы.",
                "CSS freymvork nima uchun kerak\nCSSda oraliq, o‘lcham va rangni o‘zingiz yozdingiz. Bulmada ko‘p uchraydigan ishlar uchun qoidalar tayyor. Oddiy HTML yozasiz, klass berasiz va natijani ko‘rasiz. Teg ma’nosi va ma’lumotni baribir siz belgilaysiz."),
            screen("setup", "code",
                "Подключите один файл CSS\nСоздайте index.html. Поместите link в head и откройте сохранённый файл через Live Server. В примере закреплена версия 1.0.4. Если CDN недоступен, положите bulma.min.css рядом с index.html и укажите его в href. В предпросмотре курса версия уже подключена локально.",
                "Bitta CSS faylini ulang\nindex.html yarating. link ni head ichiga qo‘ying va saqlangan faylni Live Server bilan oching. Misolda 1.0.4 versiyasi belgilangan. CDN ochilmasa, bulma.min.css ni index.html yoniga qo‘yib, href da shu nomni yozing. Kurs namunasida shu versiya mahalliy ulangan.",
                INSTALL, topics=["layout-install"]),
            screen("container", "code",
                "Section даёт отступ, container держит ширину\nsection добавляет пространство вокруг смыслового блока. container ограничивает ширину на больших экранах и центрирует содержимое. У тега div нет своего оформления без CSS. Заголовок h1 остаётся заголовком благодаря HTML, а title отвечает за вид.",
                "Section oraliq, container kenglik beradi\nsection mavzu bloki atrofida bo‘sh joy qoldiradi. container katta ekranda kenglikni cheklab, mazmunni o‘rtaga oladi. div tegi CSSsiz bu ko‘rinishga ega bo‘lmaydi. h1 HTML tufayli sarlavha, title esa uning ko‘rinishini belgilaydi.",
                html(INSTALL.split("<body>")[1].split("</body>")[0]), topics=["layout-container", "elements-title"]),
            screen("button", "code",
                "Сначала класс элемента, потом модификатор\nbutton даёт базовый вид. is-primary или is-outlined меняют его. Модификаторы добавляются через пробел в том же атрибуте class. Ссылка ведёт к разделу. Кнопка type=button сама по себе действия не выполняет.",
                "Avval element klassi, keyin modifikator\nbutton asosiy ko‘rinishni beradi. is-primary yoki is-outlined uni o‘zgartiradi. Modifikatorlar o‘sha class atributiga bo‘shliq bilan qo‘shiladi. Havola bo‘limga olib boradi. type=button tugmasi o‘zi amal bajarmaydi.",
                BUTTONS, topics=["elements-button"]),
            screen("columns", "code",
                "Родитель columns, дети column\nВнутрь columns ставьте отдельный column для каждого блока. При достаточной ширине две обычные колонки делят место пополам. В этом примере мы задаём две трети и одну треть с tablet. На телефоне стандартные колонки складываются. Добавьте is-mobile к родителю, только если блоки должны остаться рядом.",
                "Ota columns, bolalar column\ncolumns ichiga har blok uchun alohida column qo‘ying. Joy yetganda ikki oddiy ustun kenglikni teng bo‘ladi. Bu misolda tablet dan boshlab uchdan ikki va uchdan bir ulush beramiz. Telefonda standart ustunlar ustma-ust turadi. Bloklar yonma-yon qolishi kerak bo‘lsa, ota elementga is-mobile qo‘shing.",
                COLUMNS, topics=["layout-columns", "layout-sizes", "layout-mobile"]),
            lab("width", "Проверьте переключение на 769 px\nСравните ширины 320, 768 и 769 px. При 769 px колонки встают рядом. Выберите широкий экран, если рамка предпросмотра не вмещается. Смотрите на фактическую ширину над результатом.",
                "769 px da almashishni tekshiring\n320, 768 va 769 px ni solishtiring. 769 px da ustunlar yonma-yon turadi. Natija ramkasi sig‘masa, kengroq ekrandan foydalaning. Natija tepasida haqiqiy kenglikni ko‘ring.",
                COLUMNS, kind="viewport"),
            screen("spacing", "code",
                "Небольшие отступы и свой CSS\nmt-4 добавляет верхний внешний отступ, p-4 — внутренние отступы со всех сторон. Шкала Bulma уже задана. Если нужен свой стиль, добавьте отдельный класс и подключите styles.css после Bulma. Посмотрите в Inspect, какое правило применяется.",
                "Kichik oraliqlar va o‘z CSSingiz\nmt-4 tashqi yuqori oraliq, p-4 har tomondan ichki oraliq beradi. Bulmaning shkalasi tayyor. O‘z uslubingiz kerak bo‘lsa, alohida klass qo‘shing va styles.css ni Bulmadan keyin ulang. Inspect da qaysi qoida ishlaganini ko‘ring.",
                '<div class="box mt-4 p-4 club-note">Bring a notebook.</div>', ".club-note { border-inline-start: 4px solid #167f75; }", topics=["elements-spacing", "elements-box"]),
            screen("assemble", "code",
                "Соберите страницу клуба\nПеренесите эту разметку в body файла с подключённой Bulma. Разберите по слоям: общая секция, ширина, две колонки, затем ссылка. Смените названия и проверьте переход к строке помощи.",
                "Klub sahifasini yig‘ing\nBu belgilashni Bulma ulangan faylning body qismiga qo‘ying. Qatlamlarni ajrating: umumiy bo‘lim, kenglik, ikki ustun, so‘ng havola. Nomlarni almashtirib, yordam qatoriga o‘tishni tekshiring.",
                PANEL),
            screen("debug", "explanation",
                "Если стили не применились\nВ Network проверьте загрузку CSS. В Inspect убедитесь, что на элементе есть нужный class. Сверьте вложенность: columns оборачивает column, а не наоборот. Если результат отличается только на телефоне, посмотрите на viewport и фактическую ширину окна.",
                "Uslub ishlamasa\nNetwork da CSS yuklanganini ko‘ring. Inspect da elementning class atributini tekshiring. Ichma-ichlikni solishtiring: columns column ni o‘raydi. Faqat telefonda farq bo‘lsa, viewport va oynaning haqiqiy kengligini ko‘ring."),
            check("check-layout",
                "Быстрая проверка\nСколько колонок будет рядом у примера This week / Room 2 при ширине 900 px?",
                "Tezkor tekshiruv\nThis week / Room 2 misolida 900 px kenglikda nechta ustun yonma-yon turadi?",
                2, "При такой ширине правила tablet уже работают.", "Bu kenglikda tablet qoidalari allaqachon ishlaydi."),
            screen("recap", "summary",
                "Что унести в следующий урок\nУ вас есть каркас страницы и способ проверить раскладку. В разделе задач попробуйте другие пропорции, кнопку-ссылку и мини-страницу с расписанием. Далее подключим навигацию, карточки и форму.",
                "Keyingi darsga nima olib o‘tamiz\nEndi sahifa karkasi va maketni tekshirish usuli bor. Masalalarda boshqa nisbat, havola-tugma va kichik jadval sahifasini sinang. Keyin navigatsiya, kartalar va forma qo‘shamiz."),
        ],
    ),
    bulma_lesson(
        18, "bulma-components", "Компоненты и итоговая вёрстка", "Komponentlar va yakuniy maket",
        "Навигация, карточки и форма. Контрольная по HTML, CSS и Bulma.",
        "Navigatsiya, kartalar va forma. HTML, CSS va Bulma bo‘yicha nazorat ishi.",
        "Готовый index.html с Bulma, классы-модификаторы, колонки и HTML-формы.",
        "Bulma ulangan index.html, modifikator klasslar, ustunlar va HTML formalar.",
        "Собрать и проверить страницу записи на занятия по критериям структуры, адаптивности и доступности.",
        "Tuzilish, moslashuvchanlik va foydalanish qulayligi mezonlari bilan yozilish sahifasini yig‘ish va tekshirish.",
        [
            screen("goal", "concept",
                "Из маленьких деталей — одна страница\nСначала пройдём путь посетителя: найти занятие, прочитать карточку, перейти к форме и заполнить её. Потом соберём такой же путь на своей странице. На каждом шаге знакомый HTML работает вместе с классами Bulma.",
                "Kichik qismlardan bitta sahifa\nAvval tashrif buyuruvchi yo‘lini ko‘ramiz: mashg‘ulotni topish, kartani o‘qish, formaga o‘tish va to‘ldirish. Keyin o‘z sahifamizda shunday yo‘l quramiz. Har qadamda tanish HTML va Bulma klasslari birga ishlaydi."),
            screen("navbar", "code",
                "Меню с настоящими ссылками\nnavbar — оболочка, navbar-brand — видимое название, navbar-menu — блок ссылок. В нашем примере меню остаётся открытым на телефоне благодаря is-active. Навигация работает через href и совпадающий id. Проверьте её клавишей Tab.",
                "Haqiqiy havolali menyu\nnavbar — karkas, navbar-brand — ko‘rinadigan nom, navbar-menu — havolalar bloki. Misolda is-active tufayli menyu telefonda ham ochiq. Navigatsiya href va mos id bilan ishlaydi. Tab bilan tekshiring.",
                NAVBAR, topics=["navigation-navbar", "navigation-active"]),
            lab("mobile-menu", "Что происходит с меню на узком экране\nУ этой версии нет is-active. При 320 px остаётся бренд, а блок navbar-menu скрыт. При 1024 px меню видно. Самостоятельно проверьте вариант с is-active: Bulma даёт CSS, а переключение класса по нажатию требует вашего JavaScript.",
                "Tor ekranda menyu bilan nima bo‘ladi\nBu variantda is-active yo‘q. 320 px da brend qoladi, navbar-menu yashirinadi. 1024 px da menyu ko‘rinadi. is-active bilan ham tekshiring: Bulma CSS beradi, tugma bosilganda klassni almashtirish uchun JavaScript kerak.",
                NAVBAR.replace("navbar-menu is-active", "navbar-menu"), kind="viewport"),
            screen("card", "code",
                "Карточка — один объект\narticle.card объединяет одну самостоятельную запись. card-content содержит заголовок и описание. card-footer подходит для действия по этой записи. Для списка повторяем структуру внутри column. Позже Django сможет повторять тот же HTML в шаблонном цикле.",
                "Karta — bitta obyekt\narticle.card bitta mustaqil yozuvni birlashtiradi. card-content sarlavha va tavsifni oladi. card-footer shu yozuv amaliga mos. Ro‘yxatda tuzilmani column ichida takrorlaymiz. Keyin Django shu HTMLni shablon siklida takrorlay oladi.",
                CARD, topics=["navigation-card"]),
            screen("form", "code",
                "Форма: смысл задаёт HTML, вид — Bulma\nfield группирует подпись, поле и подсказку. control оборачивает элемент ввода. label связан с id, а name задаёт ключ, который получит сервер. Варианты select имеют отдельные value. В предпросмотре ввод работает, отправка отключена.",
                "Forma: ma’noni HTML, ko‘rinishni Bulma beradi\nfield yozuv, maydon va maslahatni guruhlaydi. control kiritish elementini o‘raydi. label id bilan bog‘liq, name server oladigan kalit. select variantlarining alohida value qiymati bor. Namunada kiritish ishlaydi, yuborish o‘chiq.",
                FORM, topics=["forms-field", "forms-input", "forms-select"]),
            screen("error", "code",
                "Ошибка заметна не только по цвету\nis-danger меняет оформление. aria-invalid сообщает состояние средствам доступности. aria-describedby связывает поле с текстом ошибки. В настоящей форме показывайте это состояние после проверки. type=email и required дают только проверку браузера, сервер проверяет данные заново.",
                "Xato faqat rang bilan ko‘rsatilmaydi\nis-danger ko‘rinishni o‘zgartiradi. aria-invalid holatni yordamchi vositalarga bildiradi. aria-describedby maydonni xato matniga bog‘laydi. Haqiqiy formada bu holatni tekshiruvdan keyin chiqaring. type=email va required brauzer tekshiruvi, server ma’lumotni qayta tekshiradi.",
                html("""
                    <div class="field">
                      <label class="label" for="email">Email</label>
                      <div class="control">
                        <input class="input is-danger" id="email" name="email" type="email"
                               value="alex" aria-invalid="true" aria-describedby="email-error">
                      </div>
                      <p class="help is-danger" id="email-error">Enter a valid email.</p>
                    </div>
                """), topics=["forms-errors"]),
            screen("notice", "code",
                "Уведомление рядом с действием\nКласс notification выделяет короткое сообщение. Вставьте его там, где читатель ждёт пояснения. В примере оно статическое. Позже Django сможет показать сообщение после обработки формы.",
                "Amal yonida bildirishnoma\nnotification klassi qisqa xabarni ajratadi. Uni o‘quvchi izoh kutadigan joyga qo‘ying. Misolda u doim ko‘rinadi. Keyin Django forma qayta ishlangach xabar ko‘rsata oladi.",
                '<div class="notification is-info is-light">\n  Registration opens on Monday.\n</div>', topics=["elements-notification"]),
            screen("assembled", "code",
                "Готовый путь посетителя\nОткройте две карточки, затем найдите форму через меню. Здесь ссылки оставлены в navbar-brand, чтобы они были доступны на узком экране без переключателя. Обратите внимание, что h1 относится ко всей странице, h2 — к разделам, h3 — к карточкам.",
                "Tashrif buyuruvchi uchun tayyor yo‘l\nIkki kartani ko‘ring, keyin menyu orqali formani toping. Havolalar navbar-brand ichida: tor ekranda ham almashtirgichsiz ko‘rinadi. h1 butun sahifaga, h2 bo‘limga, h3 kartaga tegishli ekaniga e’tibor bering.",
                PROJECT),
            screen("assessment", "guided-practice",
                "Контрольная HTML/CSS/Bulma — 35 минут\nСоберите страницу регистрации на школьные кружки со своими текстами. Нужны навигация с двумя рабочими ссылками, минимум две карточки и форма с именем и выбором кружка. Добавьте одно собственное CSS-правило, например заметный фокус ссылки. Начните с HTML и после каждого слоя проверяйте страницу.",
                "HTML/CSS/Bulma nazorat ishi — 35 daqiqa\nO‘z matningiz bilan maktab to‘garaklariga yozilish sahifasini yig‘ing. Ikki ishchi havolali navigatsiya, kamida ikki karta, ism va to‘garak tanlovi bor forma kerak. Bitta o‘z CSS qoidangizni qo‘shing, masalan havola fokusini ajrating. HTMLdan boshlang va har qatlamdan keyin sahifani tekshiring."),
            screen("rubric", "guided-practice",
                "Как проверить контрольную\n320 px: нет горизонтальной прокрутки, карточки читаются по одной. 900 px: две карточки рядом. Tab: ссылки, поля и кнопка доступны, фокус виден. Клик по label ставит фокус на поле. Заголовки идут по уровням, а каждое отправляемое поле имеет name. Объясните, где собственный CSS и что позже должен делать сервер.",
                "Nazorat ishini qanday tekshiramiz\n320 px: gorizontal siljish yo‘q, kartalar bittadan o‘qiladi. 900 px: ikki karta yonma-yon. Tab: havola, maydon va tugmaga o‘tish mumkin, fokus ko‘rinadi. label bosilganda fokus maydonga tushadi. Sarlavhalar tartibli, yuboriladigan har maydonda name bor. O‘z CSSingiz qayerda va keyin server nima qilishini tushuntiring."),
            check("check-form",
                "Быстрая проверка\nСколько разных полей с name есть в примере Email + Workshop? Кнопку Join не считайте.",
                "Tezkor tekshiruv\nEmail + Workshop misolida name li nechta turli maydon bor? Join tugmasini hisoblamang.",
                2, "Ищите name у input и select.", "input va select dagi name ni toping."),
            screen("recap", "summary",
                "Готовый интерфейс для будущего сервера\nВы собрали страницу, которая открывается, меняет раскладку и принимает ввод в браузере. Следующий этап курса — Python. Позже Django будет выдавать этот HTML, подставлять записи и обрабатывать форму.",
                "Kelajakdagi server uchun tayyor interfeys\nSahifani ochish, maketini almashtirish va brauzerda ma’lumot kiritish mumkin. Kursning keyingi bosqichi — Python. Keyin Django shu HTMLni beradi, yozuvlarni qo‘yadi va formani qayta ishlaydi."),
        ],
    ),
]

REFERENCE = [
    ("layout-install", "link · Bulma CSS",
     "Подключите stylesheet в head. Пример содержит полный документ с viewport. Собственный CSS подключайте следом.",
     "stylesheet ni head ga ulang. Misolda viewport li to‘liq hujjat bor. O‘z CSSingizni keyin ulang.", INSTALL),
    ("layout-container", "section · container",
     "section отвечает за отступы вокруг области. container ограничивает ширину на широком экране.",
     "section soha atrofidagi oraliqni, container katta ekrandagi kenglikni belgilaydi.",
     '<section class="section">\n  <div class="container">Study Club</div>\n</section>'),
    ("layout-columns", "columns · column",
     "Один родитель columns, один column на каждый блок. Без is-mobile колонки на телефоне складываются.",
     "Bitta columns ota element, har blok uchun column. is-mobile bo‘lmasa, telefonda ustunlar ustma-ust turadi.",
     '<div class="columns">\n  <div class="column"><div class="box">First</div></div>\n  <div class="column"><div class="box">Second</div></div>\n</div>'),
    ("layout-sizes", "is-two-thirds-tablet · is-one-third-tablet",
     "Суффикс tablet задаёт размер с 769 px. Сумма долей равна ширине строки. На телефоне у обеих колонок полная ширина.",
     "tablet qo‘shimchasi o‘lchamni 769 px dan boshlab beradi. Ulushlar yig‘indisi qator kengligiga teng. Telefonda ikkala ustun to‘liq kenglikda.", COLUMNS),
    ("layout-mobile", "columns is-mobile",
     "is-mobile оставляет колонки рядом даже на узком экране. Применяйте, когда короткие блоки действительно помещаются.",
     "is-mobile tor ekranda ham ustunlarni yonma-yon qoldiradi. Qisqa bloklar sig‘ganda ishlating.",
     '<div class="columns is-mobile">\n  <div class="column"><div class="box">Mon</div></div>\n  <div class="column"><div class="box">Tue</div></div>\n</div>'),
    ("elements-title", "title · subtitle · is-4",
     "Класс меняет размер и вид, уровень заголовка задаёт тег. h2 может выглядеть компактно с is-4.",
     "Klass hajm va ko‘rinishni, teg sarlavha darajasini belgilaydi. h2 is-4 bilan ixcham ko‘rinadi.",
     '<h2 class="title is-4">Schedule</h2>\n<p class="subtitle is-6">This week</p>'),
    ("elements-button", "button · buttons · is-primary · is-outlined",
     "button работает и на кнопке, и на ссылке. Выберите тег по действию, затем оформите через модификаторы.",
     "button tugma va havolada ishlaydi. Tegni amalga qarab tanlang, so‘ng modifikator bilan bezang.", BUTTONS),
    ("elements-box", "box",
     "Готовая панель с внутренним отступом и тенью. Подходит для короткой заметки. Для сложной структуры используйте card.",
     "Ichki oraliq va soyali tayyor panel. Qisqa eslatmaga mos. Murakkab tuzilma uchun card ishlating.",
     '<div class="box">Bring a notebook.</div>'),
    ("elements-spacing", "mt-4 · p-4 · block",
     "mt задаёт верхний внешний отступ, p — внутренний со всех сторон. block разделяет соседние секции в потоке.",
     "mt yuqori tashqi, p har tomondagi ichki oraliqni belgilaydi. block ketma-ket bo‘limlarni ajratadi.",
     '<div class="box mt-4 p-4">Office hours</div>'),
    ("elements-notification", "notification · is-info · is-light",
     "Короткое видимое сообщение рядом с нужным действием. Добавьте текст, который объясняет состояние.",
     "Kerakli amal yonida qisqa ko‘rinadigan xabar. Holatni tushuntiruvchi matn qo‘shing.",
     '<div class="notification is-info is-light">\n  Registration opens on Monday.\n</div>'),
    ("navigation-navbar", "navbar · navbar-brand · navbar-menu",
     "navbar-brand остаётся видимым на мобильном. Ссылки navbar-menu группируются в navbar-start или navbar-end.",
     "navbar-brand telefonda ham ko‘rinadi. navbar-menu havolalari navbar-start yoki navbar-end da guruhlanadi.", NAVBAR),
    ("navigation-active", "navbar-menu is-active",
     "is-active показывает меню на узком экране. Bulma не добавляет переключатель поведения. Можно оставить меню открытым или реализовать управление отдельно.",
     "is-active menyuni tor ekranda ochadi. Bulma boshqaruv xatti-harakatini bermaydi. Menyuni ochiq qoldirish yoki boshqaruvni alohida yozish mumkin.", NAVBAR),
    ("navigation-card", "card · card-content · card-footer",
     "card-content содержит сведения об объекте, card-footer — его действия. Заголовок остаётся семантическим тегом.",
     "card-content obyekt ma’lumotini, card-footer uning amallarini oladi. Sarlavha ma’noli tegda qoladi.", CARD),
    ("forms-field", "field · label · control · help",
     "field группирует поле. control оборачивает элемент ввода. label связывается с ним по for/id, подсказка — через aria-describedby.",
     "field maydonni guruhlaydi. control kiritish elementini o‘raydi. label for/id bilan, maslahat aria-describedby bilan bog‘lanadi.", FORM),
    ("forms-input", "input · type=email · required",
     "input — CSS-класс Bulma. type и required — поведение HTML. Укажите name, чтобы поле имело имя при отправке.",
     "input — Bulma CSS klassi. type va required — HTML xatti-harakati. Yuborishda maydon nomi bo‘lishi uchun name yozing.",
     '<label class="label" for="email">Email</label>\n<input class="input" id="email" name="email" type="email" required>'),
    ("forms-select", "select · is-fullwidth",
     "В Bulma класс select ставят на обёртку, а настоящий select — внутрь. is-fullwidth растягивает элемент в пределах родителя.",
     "Bulmada select klassi o‘ramga, haqiqiy select uning ichiga qo‘yiladi. is-fullwidth elementni ota kengligigacha yoyadi.",
     '<label class="label" for="room">Room</label>\n<div class="select is-fullwidth">\n  <select id="room" name="room">\n    <option value="2">Room 2</option>\n    <option value="4">Room 4</option>\n  </select>\n</div>'),
    ("forms-errors", "is-danger · aria-invalid · aria-describedby",
     "Дайте полю заметное оформление и короткий текст ошибки. Состояние доступности задают HTML-атрибуты, Bulma отвечает за стиль.",
     "Maydonni ajrating va qisqa xato matnini yozing. Qulaylik holatini HTML atributlari, ko‘rinishni Bulma belgilaydi.",
     '<label class="label" for="email">Email</label>\n<input class="input is-danger" id="email" name="email"\n       type="email" aria-invalid="true" aria-describedby="error">\n<p id="error" class="help is-danger">Enter a valid email.</p>'),
]


def task(slug, number, title, uz_title, ru, uz, hint, uz_hint, criteria, uz_criteria, starter, solution, css=""):
    return dict(slug=f"bulma-task-{slug}", number=number, lesson=LESSONS[0 if number <= 3 else 1]["slug"],
                title=title, uz_title=uz_title, ru=ru, uz=uz, hint=hint, uz_hint=uz_hint,
                criteria=criteria, uz_criteria=uz_criteria, starter=html(starter), solution=html(solution), css=css)


TASKS = [
    task("library-link", 1, "Кнопка для читателя", "O‘quvchi uchun tugma",
         "На странице библиотеки оформите ссылку Hours как основное действие. Она должна вести к расписанию внизу. Добавьте вторую ссылку About в контурном стиле.",
         "Kutubxona sahifasida Hours havolasini asosiy amal qilib bezang. U pastdagi jadvalga olib borsin. Konturli About havolasini ham qo‘shing.",
         "В обеих ссылках нужен button, а в href — id цели с решёткой.", "Ikkala havolaga button, href ga panjara bilan maqsad id si kerak.",
         ["Hours ведёт к разделу #hours.", "About ведёт к #about и визуально отличается."],
         ["Hours #hours bo‘limiga olib boradi.", "About #about ga olib boradi va ko‘rinishi farq qiladi."],
         """
         <h1>Library</h1>
         <h2 id="hours">Opening hours</h2>
         <p>Monday to Friday</p>
         <h2 id="about">About the library</h2>""",
         """
         <main class="section">
           <h1 class="title">Library</h1>
           <div class="buttons">
             <a class="button is-primary" href="#hours">Hours</a>
             <a class="button is-outlined" href="#about">About</a>
           </div>
           <h2 class="title is-4" id="hours">Opening hours</h2>
           <p>Monday to Friday</p>
           <h2 class="title is-4 mt-4" id="about">About the library</h2>
         </main>
         """),
    task("room-layout", 2, "План и заметки", "Reja va eslatmalar",
         "На телефоне поставьте Plan и Notes друг под другом. С tablet отдайте Notes две трети строки, а Plan одну треть. Поместите каждый блок в box.",
         "Telefonda Plan va Notes ustma-ust tursin. Tablet dan boshlab Notes qatorning uchdan ikki, Plan uchdan bir qismini olsin. Har blok box ichida bo‘lsin.",
         "Суффикс -tablet задаёт ширину на нужном диапазоне.", "-tablet qo‘shimchasi kerakli oraliqda kenglikni belgilaydi.",
         ["На 320 px блоки идут один под другим.", "На 769 px Notes примерно вдвое шире Plan."],
         ["320 px da bloklar ustma-ust turadi.", "769 px da Notes taxminan ikki baravar keng."],
         "<p>Plan</p>\n<p>Notes</p>",
         """
         <div class="columns">
           <div class="column is-one-third-tablet">
             <div class="box">Plan</div>
           </div>
           <div class="column is-two-thirds-tablet">
             <div class="box">Notes</div>
           </div>
         </div>
         """),
    task("weekly-schedule", 3, "Расписание на неделю", "Haftalik jadval",
         "Соберите небольшой экран Weekly Schedule. Добавьте заголовок, два события в колонках и заметку на всю ширину под ними. Задайте заметке свою акцентную линию через CSS.",
         "Weekly Schedule ekranini yig‘ing. Sarlavha, ustunlarda ikki tadbir va pastida butun kenglikdagi eslatma qo‘shing. Eslatmaga CSS bilan o‘z chizig‘ingizni bering.",
         "Поместите заметку после columns внутри того же container.", "Eslatmani shu container ichida columns dan keyin qo‘ying.",
         ["Заметка находится под обеими колонками.", "Пользовательское CSS-правило применяется к заметке."],
         ["Eslatma ikkala ustun pastida.", "O‘z CSS qoidangiz eslatmaga ta’sir qiladi."],
         "<h1>Weekly Schedule</h1>\n<p>Monday: Reading</p>\n<p>Friday: Practice</p>\n<p>Bring a notebook.</p>",
         """
         <main class="section">
           <div class="container">
             <h1 class="title">Weekly Schedule</h1>
             <div class="columns">
               <div class="column"><div class="box">Monday: Reading</div></div>
               <div class="column"><div class="box">Friday: Practice</div></div>
             </div>
             <p class="box schedule-note">Bring a notebook.</p>
           </div>
         </main>
         """, ".schedule-note {\n  border-inline-start: 4px solid #167f75;\n}"),
    task("card-navigation", 4, "Маршрут от меню до карточки", "Menyudan kartagacha yo‘l",
         "Соберите навигацию клуба с двумя ссылками. Первая ведёт к карточке кружка, вторая к контактам. Обе должны быть видимы на телефоне.",
         "Klub uchun ikki havolali navigatsiya quring. Birinchisi to‘garak kartasiga, ikkinchisi kontaktlarga olib borsin. Ikkalasi telefonda ham ko‘rinsin.",
         "Чтобы оставить navbar-menu открытым, добавьте is-active.", "navbar-menu ochiq qolishi uchun is-active qo‘shing.",
         ["Обе ссылки ведут к нужным id.", "Карточка имеет отдельный card-content."],
         ["Ikkala havola kerakli id ga olib boradi.", "Kartada alohida card-content bor."],
         '<h1>Art Club</h1>\n<h2 id="club">Drawing</h2>\n<p id="contact">Room 5</p>',
         """
         <nav class="navbar" aria-label="Main navigation">
           <div class="navbar-brand"><a class="navbar-item" href="#club">Art Club</a></div>
           <div class="navbar-menu is-active">
             <div class="navbar-start">
               <a class="navbar-item" href="#club">Workshop</a>
               <a class="navbar-item" href="#contact">Contact</a>
             </div>
           </div>
         </nav>
         <main class="section">
           <h1 class="title">Art Club</h1>
           <article class="card" id="club">
             <div class="card-content"><h2 class="title is-5">Drawing</h2></div>
           </article>
           <p id="contact" class="mt-4">Room 5</p>
         </main>
         """),
    task("form-repair", 5, "Почините форму клуба", "Klub formasini tuzating",
         "Исправьте форму: свяжите подпись с email, сделайте email обязательным и укажите имена полей. Добавьте выбор уровня и текстовый пример ошибки для email. Настоящая отправка пока не нужна.",
         "Formani tuzating: yozuvni email ga bog‘lang, email ni majburiy qiling va maydon nomlarini yozing. Daraja tanlovi va email uchun xato matni namunasini qo‘shing. Hozir haqiqiy yuborish kerak emas.",
         "Подписи используют for/id. Чтобы текст ошибки был связан с полем, нужен aria-describedby.", "Yozuvlar for/id ishlatadi. Xato matnini maydonga bog‘lash uchun aria-describedby kerak.",
         ["Нажатие на Email ставит фокус в поле.", "Оба поля имеют name, а текст ошибки связан с email."],
         ["Email bosilganda fokus maydonga tushadi.", "Ikkala maydonda name bor, xato matni email ga bog‘langan."],
         "<form>\n  <label>Email</label>\n  <input>\n  <button>Join</button>\n</form>",
         """
         <form method="post" action="/join/">
           <div class="field">
             <label class="label" for="email">Email</label>
             <div class="control">
               <input class="input is-danger" id="email" name="email" type="email"
                      aria-invalid="true" aria-describedby="email-error" required>
             </div>
             <p class="help is-danger" id="email-error">Enter a valid email.</p>
           </div>
           <div class="field">
             <label class="label" for="level">Level</label>
             <div class="control">
               <div class="select">
                 <select id="level" name="level">
                   <option value="beginner">Beginner</option>
                   <option value="regular">Regular</option>
                 </select>
               </div>
             </div>
           </div>
           <button class="button is-primary" type="submit">Join</button>
         </form>
         """),
    task("club-assessment", 6, "Контрольная: запись в кружки", "Nazorat: to‘garakka yozilish",
         "Соберите страницу School Clubs. Добавьте две карточки, ссылки меню на карточки и форму, поля имени и выбора кружка. Используйте Bulma для раскладки и своё CSS-правило для фокуса. Смените тексты на свои.",
         "School Clubs sahifasini yig‘ing. Ikki karta, ularga va formaga menyu havolalari, ism va to‘garak tanlovi maydonlarini qo‘shing. Maketga Bulma, fokusga o‘z CSS qoidangizni ishlating. Matnlarni o‘zingiz yozing.",
         "Сначала задайте id секций. Проверьте маршрут от меню до кнопки формы на 320 и 900 px.", "Avval bo‘limlarga id bering. Menyudan forma tugmasigacha yo‘lni 320 va 900 px da tekshiring.",
         ["Две карточки рядом на широкой рамке, одна под другой на узкой.", "Поля имеют подписи и имена, ссылки работают.", "Фокус заметен при Tab."],
         ["Keng ramkada ikki karta yonma-yon, torda ustma-ust.", "Maydonlarda yozuv va nom bor, havolalar ishlaydi.", "Tab bosilganda fokus ko‘rinadi."],
         '<main>\n  <h1>School Clubs</h1>\n  <section id="clubs"></section>\n  <section id="join"></section>\n</main>',
         PROJECT.replace("Study Club", "School Clubs").replace("Workshops", "Clubs").replace(
             "Join a workshop", "Join a club").replace("HTML Lab", "Chess Club").replace(
             "CSS Lab", "Music Club").replace("Build your first page.", "Play a short game.").replace(
             "Style a page that fits any screen.", "Try a new song.").replace(
             '<button class="button is-primary" type="submit">Join</button>', html("""
                 <div class="field">
                   <label class="label" for="club">Club</label>
                   <div class="control">
                     <div class="select">
                       <select id="club" name="club">
                         <option value="chess">Chess Club</option>
                         <option value="music">Music Club</option>
                       </select>
                     </div>
                   </div>
                 </div>
                 <button class="button is-primary" type="submit">Join</button>
             """).replace("\n", "\n        ")),
         ".navbar-item:focus-visible {\n  outline: 3px solid #167f75;\n  outline-offset: -3px;\n}"),
]


# 2026-11-14 owner-style revision: lessons, reference and homework statements
# come from bulma_revision.py (install on an existing DB with `update_bulma`).
from . import bulma_revision as _revision  # noqa: E402

LESSONS = _revision.LESSONS
REFERENCE = _revision.REFERENCE
for _task in TASKS:
    _task.update(_revision.HOMEWORK[_task["slug"]])
    _task["solution"] = _task["solution"].replace("-tablet", "")
