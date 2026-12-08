"""Django 02 rewritten 2026-11-15, rebuilt 2026-11-17 for the owner's through-project and logic.

Source: UZ deck django-it1-02 (project → MVT → app → startapp → INSTALLED_APPS → view → template →
TEMPLATES DIRS → urls.py → result). Owner decisions 2026-11-17:
- part 1 (lessons 01–06) = one learning-centre project `academy`, app `courses`, growing lesson by lesson;
  order «skeleton first, then data» (itProger / the owner's guide): 02 pages + include → 03 base.html,
  static, name + {% url %} → 04 context → model Course → admin → 05 course page + media → 06 Student + form.
  Blog and shop stay separate projects as in the slides.
- a separate screen explains that HTML files are called templates and live in one folder `templates`
  next to manage.py (visual templates-folder);
- understanding over copying: the lesson builds the chain from the end and then follows a request from
  the start: templates/home.html (plain HTML, no Django code yet) → courses/views.py → courses/urls.py →
  config/urls.py (the project core) with include(); the second page /about/ shows that the core is not
  touched again. The deck's direct import in config/urls.py is NOT used (include from the start).
- one templates/ folder in the project root + 'DIRS'; 'courses' in INSTALLED_APPS (needed from the model lesson).
Two sessions per topic: Практика = session 1 with the teacher, «Практикум» = session 2 alone.
All code was run on Django 6.1.3 (macOS) on 2026-11-17: pages 200, unknown address 404,
TemplateDoesNotExist without DIRS, ImportError / AttributeError / NameError for broken links.
"""
from .lesson01_v2 import s

SLUG = 'django-02-project-app'
PRACTICE_SLUG = 'django-practice-02'
HOMEWORK_SLUG = 'django-lesson-02-tasks'

RECAP = '''mkdir academy
cd academy
uv venv
source .venv/bin/activate
uv pip install django
django-admin startproject config .
python manage.py runserver'''
RECAP_WIN = RECAP.replace('source .venv/bin/activate', '.venv\\Scripts\\activate')


def page(title, body):
    """A full plain HTML page — templates have no Django code in lesson 02."""
    inner = '\n'.join('    ' + line for line in body.split('\n'))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{title}</title>
</head>
<body>
{inner}
</body>
</html>'''


HOME_HTML = page('IT Academy', '<h1>IT Academy</h1>\n<p>Learn Python and Django with us.</p>')
ABOUT_HTML = page('About us', '<h1>About us</h1>\n<p>IT Academy is a programming school in Tashkent.</p>\n<ul>\n    <li>Python</li>\n    <li>Django</li>\n    <li>HTML and CSS</li>\n</ul>')
ACADEMY_MENU = '<p><a href="/">Home</a> | <a href="/about/">About us</a> | <a href="/contacts/">Contacts</a></p>'
CONTACTS_HTML = page('Contacts', ACADEMY_MENU + '\n<h1>Contacts</h1>\n<p>Address: Navoi Street 5, Tashkent</p>\n<p>Phone: +998 90 123 45 67</p>')
HOME_MENU_HTML = page('IT Academy', ACADEMY_MENU + '\n<h1>IT Academy</h1>\n<p>Learn Python and Django with us.</p>')

VIEWS = '''from django.shortcuts import render


def home(request):
    return render(request, 'home.html')'''

VIEWS_ABOUT = VIEWS + '''


def about(request):
    return render(request, 'about.html')'''

VIEWS_FULL = VIEWS_ABOUT + '''


def contacts(request):
    return render(request, 'contacts.html')'''

APP_URLS = '''from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
]'''

APP_URLS_ABOUT = '''from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('about/', views.about),
]'''

APP_URLS_FULL = '''from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('about/', views.about),
    path('contacts/', views.contacts),
]'''

CONFIG_URLS = '''from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('courses.urls')),
]'''

INSTALLED = '''INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'courses',
]'''

TEMPLATES = '''TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        ...
    },
]'''

RUN_LOG = '''Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
[17/Nov/2026 10:00:00] "GET / HTTP/1.1" 200 210
[17/Nov/2026 10:00:05] "GET /about/ HTTP/1.1" 200 313'''

INFO = dict(
    ru=dict(title='02 · Первое приложение: app, view, template и url',
            summary='Как Django находит и показывает страницу. В проекте учебного центра academy создаём приложение courses и две страницы, а главное — понимаем цепочку: адрес → config/urls.py → courses/urls.py → view → шаблон.',
            prerequisites='Урок 01: окружение uv venv, активация, проект config, runserver. HTML: каркас страницы, заголовки, списки, ссылки. Python: функции и import.',
            objectives='Объяснить MVT и разницу между проектом (ядро config) и приложением; создать приложение и подключить его; написать шаблон, view, urls.py приложения и подключить его в ядро через include; добавить новую страницу, не трогая config/urls.py; по ошибке найти, какое звено цепочки сломано.'),
    uz=dict(title='02 · Birinchi ilova: app, view, template va url',
            summary='Django sahifani qanday topadi va ko‘rsatadi. academy o‘quv markazi loyihasida courses ilovasini va ikkita sahifa yaratamiz, eng asosiysi — zanjirni tushunamiz: manzil → config/urls.py → courses/urls.py → view → shablon.',
            prerequisites='01-dars: uv venv muhiti, faollashtirish, config loyihasi, runserver. HTML: sahifa karkasi, sarlavha, ro‘yxat, havola. Python: funksiyalar va import.',
            objectives='MVT va loyiha (config yadrosi) bilan ilova farqini tushuntirish; ilova yaratib, uni ulash; shablon, view, ilova urls.py sini yozib, uni include orqali yadroga ulash; config/urls.py ga tegmasdan yangi sahifa qo‘shish; xato bo‘yicha zanjirning qaysi bo‘g‘ini buzilganini topish.'),
)

BLOCKS = [
 s('recap', 'code',
   'Повторим: новый проект за 7 команд\n'
   'Каждый новый проект начинается одинаково: **папка** → **окружение** `uv venv` → **активация** (в начале строки `(academy)`) → `uv pip install django` → **проект** `startproject config .` → **сервер** `runserver`.\n'
   'Сегодня продолжаем проект `academy` из урока 01 — сайт нашего учебного центра. Дальше будем его дополнять: страницы, общий шаблон, курсы из базы, ученики. Проект уже есть — откройте папку в VS Code, активируйте окружение и запустите сервер.\n'
   'Запомните: в новом терминале первым делом активация, иначе `No module named django`.',
   'Takrorlaymiz: 7 ta buyruqda yangi loyiha\n'
   'Har bir yangi loyiha bir xil boshlanadi: **papka** → `uv venv` **muhiti** → **faollashtirish** (qator boshida `(academy)`) → `uv pip install django` → `startproject config .` **loyihasi** → `runserver` **serveri**.\n'
   'Bugun 01-darsdagi `academy` loyihasini davom ettiramiz — o‘quv markazimiz sayti. Keyin uni to‘ldirib boramiz: sahifalar, umumiy shablon, bazadagi kurslar, o‘quvchilar. Loyiha bor — papkani VS Code da oching, muhitni faollashtiring va serverni ishga tushiring.\n'
   'Eslab qoling: yangi terminalda birinchi navbatda faollashtirish, aks holda `No module named django`.',
   RECAP, file='Терминал · macOS', alt_code=RECAP_WIN, alt_file='PowerShell · Windows'),
 s('mvt', 'concept',
   'MVT: из чего Django собирает страницу\n'
   '**MVT** (Model – View – Template) — три части кода на Django. В уроке 01 мы назвали их MTV на примере кафе — это то же самое.\n'
   '**Model** (данные из **базы данных** — хранилища записей: курсы, ученики), **View** (функция-логика: решает, что показать), **Template** (HTML-шаблон: как это выглядит). Какой адрес какую функцию вызывает — решают файлы `urls.py`. С базой Django говорит через **ORM** (команды Python вместо языка SQL).\n'
   'Нажимайте «Следующий шаг». Запомните: View — главный, он берёт данные у Model и отдаёт их в Template. Сегодня страницы без базы: Model подключим позже.',
   'MVT: Django sahifani nimadan yig‘adi\n'
   '**MVT** (Model – View – Template) — Django dagi kodning uch qismi. 01-darsda kafe misolida ularni MTV deb atadik — bu aynan o‘sha.\n'
   '**Model** (**maʼlumotlar bazasi** — yozuvlar omboridagi maʼlumotlar: kurslar, o‘quvchilar), **View** (mantiq-funksiya: nimani ko‘rsatishni hal qiladi), **Template** (HTML shablon: qanday ko‘rinishi). Qaysi manzil qaysi funksiyani chaqirishini `urls.py` fayllari hal qiladi. Django baza bilan **ORM** (SQL tili o‘rniga Python buyruqlari) orqali gaplashadi.\n'
   '«Keyingi qadam» ni bosing. Eslab qoling: View — asosiysi, u Model dan maʼlumot olib, Template ga beradi. Bugun sahifalar bazasiz: Model ni keyinroq ulaymiz.',
   visual='mvt-flow'),
 s('project-app', 'concept',
   'Проект — ядро, приложения — его части\n'
   '**Проект** (project) — у нас это папка `config`, **ядро** сайта: общие настройки `settings.py` и главный список адресов `urls.py`. Запускается всё через **manage.py** (пульт управления). Ядро одно.\n'
   '**Приложение** (app — один раздел сайта) — отдельная папка: курсы, ученики, преподаватели, вход на сайт. У каждого приложения свои функции, свои адреса и потом свои данные. Ядро только **подключает** приложения.\n'
   'Нажмите на приложения в схеме. Запомните: ядро не делает всё само, а распределяет работу по приложениям. Поэтому большой сайт не превращается в хаос — каждый знает, где что лежит. Сегодня создаём первое приложение — `courses`.',
   'Loyiha — yadro, ilovalar — uning qismlari\n'
   '**Loyiha** (project) — bizda bu `config` papkasi, saytning **yadrosi**: umumiy `settings.py` sozlamalari va asosiy `urls.py` manzillar ro‘yxati. Hammasi **manage.py** (boshqaruv pulti) orqali ishga tushadi. Yadro bitta.\n'
   '**Ilova** (app — saytning bitta bo‘limi) — alohida papka: kurslar, o‘quvchilar, o‘qituvchilar, saytga kirish. Har bir ilovaning o‘z funksiyalari, o‘z manzillari, keyinroq esa o‘z maʼlumotlari bor. Yadro faqat ilovalarni **ulaydi**.\n'
   'Sxemadagi ilovalarni bosing. Eslab qoling: yadro hammasini o‘zi qilmaydi, ishni ilovalarga taqsimlaydi. Shuning uchun katta sayt tartibsizlikka aylanmaydi — nima qayerdaligi hammaga maʼlum. Bugun birinchi ilovani — `courses` ni yaratamiz.',
   visual='project-apps'),
 s('startapp', 'code',
   'Создаём и подключаем приложение courses\n'
   'Остановите сервер (**Ctrl + C**) и в папке, где лежит `manage.py`, выполните `python manage.py startapp courses`. Рядом с `config` появилась папка `courses` — нажмите на файлы в схеме.\n'
   'Ядро должно знать о новом приложении: в `config/settings.py` в конец списка **INSTALLED_APPS** (подключённые приложения) добавляем `\'courses\',`. Сегодняшние страницы работают и без этой строки, но данные приложения (модели) без неё Django не увидит — поэтому подключаем сразу.\n'
   'Запомните: `startproject` — один раз, `startapp` — на каждое новое приложение, и сразу его имя в `INSTALLED_APPS` — в кавычках и с запятой.',
   'courses ilovasini yaratamiz va ulaymiz\n'
   'Serverni to‘xtating (**Ctrl + C**) va `manage.py` turgan papkada `python manage.py startapp courses` ni bajaring. `config` yonida `courses` papkasi paydo bo‘ldi — sxemadagi fayllarni bosing.\n'
   'Yadro yangi ilova haqida bilishi kerak: `config/settings.py` dagi **INSTALLED_APPS** (ulangan ilovalar) ro‘yxati oxiriga `\'courses\',` ni qo‘shamiz. Bugungi sahifalar bu qatorsiz ham ishlaydi, lekin ilova maʼlumotlarini (modellarni) usiz Django ko‘rmaydi — shuning uchun darhol ulaymiz.\n'
   'Eslab qoling: `startproject` — bir marta, `startapp` — har bir yangi ilovaga, va darhol uning nomi `INSTALLED_APPS` ga — qo‘shtirnoqda va vergul bilan.',
   'python manage.py startapp courses', file='Терминал · (academy)', alt_code=INSTALLED, alt_file='config/settings.py',
   alt_added=(8,), visual='startapp-files'),
 s('chain', 'concept',
   'Цепочка: как Django находит страницу\n'
   'Прежде чем писать код, посмотрим весь путь. Браузер просит адрес → **config/urls.py** (ядро) отдаёт его приложению → **courses/urls.py** находит нужную функцию → **views.py** выбирает шаблон → **templates** — готовый HTML уходит в браузер.\n'
   'Выберите адрес `/about/` и нажимайте «Следующий шаг», потом попробуйте `/contacts/` — такой страницы ещё нет.\n'
   'Запомните: каждое звено делает **одно** дело и передаёт дальше. Сегодня напишем эти файлы по очереди с конца: шаблон → view → адреса приложения → подключение к ядру.',
   'Zanjir: Django sahifani qanday topadi\n'
   'Kod yozishdan oldin butun yo‘lni ko‘ramiz. Brauzer manzilni so‘raydi → **config/urls.py** (yadro) uni ilovaga beradi → **courses/urls.py** kerakli funksiyani topadi → **views.py** shablonni tanlaydi → **templates** — tayyor HTML brauzerga ketadi.\n'
   '`/about/` manzilini tanlang va «Keyingi qadam» ni bosing, keyin `/contacts/` ni sinang — bunday sahifa hali yo‘q.\n'
   'Eslab qoling: har bir bo‘g‘in **bitta** ishni qiladi va keyingisiga uzatadi. Bugun bu fayllarni oxiridan boshlab navbat bilan yozamiz: shablon → view → ilova manzillari → yadroga ulash.',
   visual='url-chain'),
 s('templates-folder', 'concept',
   'Шаблоны: HTML-файлы в папке templates\n'
   'Страницы сайта — это обычные HTML-файлы, как в уроках HTML. В Django их называют **шаблонами** (template — заготовка страницы): позже Django научится вставлять в них данные, например список курсов из базы.\n'
   'Все шаблоны лежат в **одной папке** `templates` рядом с `manage.py` — не в `config` и не в `courses`. Папку создаём сами: в VS Code правой кнопкой по папке проекта → **New Folder** → `templates`, затем внутри неё **New File** → `home.html`. Имя папки — ровно `templates`, с **s** на конце.\n'
   'Нажмите на папки в схеме. Запомните: настройки — в `config`, Python-код — в приложении, HTML — в `templates`. У каждого файла своё место, поэтому в проекте нет путаницы.',
   'Shablonlar: templates papkasidagi HTML fayllar\n'
   'Sayt sahifalari — HTML darslaridagi kabi oddiy HTML fayllar. Django da ular **shablonlar** (template — sahifa tayyorlamasi) deb ataladi: keyinroq Django ularga maʼlumot qo‘yishni o‘rganadi, masalan bazadagi kurslar ro‘yxatini.\n'
   'Barcha shablonlar `manage.py` yonidagi **bitta** `templates` papkasida turadi — `config` da ham, `courses` da ham emas. Papkani o‘zimiz yaratamiz: VS Code da loyiha papkasiga o‘ng tugma → **New Folder** → `templates`, keyin uning ichida **New File** → `home.html`. Papka nomi — aynan `templates`, oxirida **s** bilan.\n'
   'Sxemadagi papkalarni bosing. Eslab qoling: sozlamalar — `config` da, Python kodi — ilovada, HTML — `templates` da. Har bir faylning o‘z joyi bor, shuning uchun loyihada chalkashlik yo‘q.',
   visual='templates-folder'),
 s('template', 'code',
   'Шаг 1. Пишем шаблон home.html\n'
   'В `templates/home.html` пишем обычный HTML: `<!DOCTYPE html>`, `head` с `title`, в `body` — заголовок «IT Academy» и одна фраза. **Кода Django пока нет.**\n'
   'Сам по себе шаблон ничего не делает: по адресу сайта браузер его не откроет, пока Django не свяжет его с адресом. Это сделают следующие шаги.\n'
   'Запомните: шаблон отвечает только за то, **как** выглядит страница.',
   '1-qadam. home.html shablonini yozamiz\n'
   '`templates/home.html` ga oddiy HTML yozamiz: `<!DOCTYPE html>`, `title` li `head`, `body` da — «IT Academy» sarlavhasi va bitta gap. **Hozircha Django kodi yo‘q.**\n'
   'Shablon o‘zi hech narsa qilmaydi: Django uni manzil bilan bog‘lamaguncha, brauzer uni sayt manzili orqali ochmaydi. Buni keyingi qadamlar qiladi.\n'
   'Eslab qoling: shablon faqat sahifa **qanday** ko‘rinishiga javob beradi.',
   HOME_HTML, file='templates/home.html'),
 s('dirs', 'code',
   'Где Django ищет шаблоны: DIRS\n'
   'Сам Django не знает про папку `templates` в корне. Говорим ему в `config/settings.py`: в списке **TEMPLATES** в строке `\'DIRS\': []` пишем `BASE_DIR / \'templates\'`. **BASE_DIR** — папка проекта, где лежит `manage.py`.\n'
   'В схеме сравните два способа. Мы держим все шаблоны в одной папке — так проще найти любую страницу, и в следующем уроке там же сделаем общий шаблон для всех страниц.\n'
   'Запомните: забыли `DIRS` — будет ошибка `TemplateDoesNotExist`.',
   'Django shablonlarni qayerdan qidiradi: DIRS\n'
   'Django ildizdagi `templates` papkasi haqida o‘zi bilmaydi. Unga `config/settings.py` da aytamiz: **TEMPLATES** ro‘yxatidagi `\'DIRS\': []` qatoriga `BASE_DIR / \'templates\'` ni yozamiz. **BASE_DIR** — `manage.py` turgan loyiha papkasi.\n'
   'Sxemada ikki usulni solishtiring. Biz hamma shablonlarni bitta papkada saqlaymiz — istalgan sahifani topish oson, keyingi darsda esa o‘sha yerda hamma sahifalar uchun umumiy shablon yaratamiz.\n'
   'Eslab qoling: `DIRS` unutilsa — `TemplateDoesNotExist` xatosi.',
   TEMPLATES, file='config/settings.py', added=(4,), visual='templates-where'),
 s('view', 'code',
   'Шаг 2. View: функция выбирает шаблон\n'
   '**View** (функция-ответ) — обычная функция Python в `courses/views.py`. Django вызывает её, когда открыли её адрес.\n'
   '`render` (собрать страницу из шаблона) — готовая функция Django. **request** (запрос браузера) Django передаёт сам, он всегда первый параметр. `return render(request, \'home.html\')` — «возьми шаблон `home.html` и отправь браузеру». Имя файла — буква в букву как в `templates`.\n'
   'Запомните: view говорит, **какой** шаблон показать, и всегда возвращает ответ через `return`.',
   '2-qadam. View: funksiya shablonni tanlaydi\n'
   '**View** (javob-funksiya) — `courses/views.py` dagi oddiy Python funksiyasi. Uning manzili ochilganda Django uni chaqiradi.\n'
   '`render` (shablondan sahifa yig‘ish) — Django ning tayyor funksiyasi. **request** (brauzer so‘rovi) ni Django o‘zi beradi, u doim birinchi parametr. `return render(request, \'home.html\')` — «`home.html` shablonini olib, brauzerga yubor». Fayl nomi `templates` dagi bilan harfma-harf bir xil.\n'
   'Eslab qoling: view **qaysi** shablonni ko‘rsatishni aytadi va javobni doim `return` orqali qaytaradi.',
   VIEWS, file='courses/views.py'),
 s('app-urls', 'code',
   'Шаг 3. Адреса приложения: courses/urls.py\n'
   'Этого файла нет после `startapp` — создайте его сами в папке `courses`. **urlpatterns** (список адресов) — Django читает его сверху вниз.\n'
   '`from . import views` — **точка** значит «из этой же папки», то есть из приложения `courses`. `path(\'\', views.home)` — **path** (строка «адрес → функция»): пустой адрес `\'\'` — главная `/`, на нём вызывается `home`. Функцию пишем **без скобок** — вызовет её Django.\n'
   'Запомните: у каждого приложения свой `urls.py` — свои адреса лежат рядом со своими функциями.',
   '3-qadam. Ilova manzillari: courses/urls.py\n'
   '`startapp` dan keyin bu fayl yo‘q — uni `courses` papkasida o‘zingiz yarating. **urlpatterns** (manzillar ro‘yxati) — Django uni yuqoridan pastga o‘qiydi.\n'
   '`from . import views` — **nuqta** «shu papkaning o‘zidan», yaʼni `courses` ilovasidan degani. `path(\'\', views.home)` — **path** («manzil → funksiya» qatori): bo‘sh manzil `\'\'` — bosh sahifa `/`, unda `home` chaqiriladi. Funksiya **qavssiz** yoziladi — uni Django chaqiradi.\n'
   'Eslab qoling: har bir ilovaning o‘z `urls.py` si bor — o‘z manzillari o‘z funksiyalari yonida turadi.',
   APP_URLS, file='courses/urls.py'),
 s('include', 'code',
   'Шаг 4. Подключаем приложение к ядру: include\n'
   'Ядро пока не знает про `courses/urls.py`. В `config/urls.py` добавляем строку `path(\'\', include(\'courses.urls\'))` и в импорте рядом с `path` пишем `include`.\n'
   '**include** (подключить адреса приложения) говорит ядру: «всё, что не `admin/`, ищи в `courses/urls.py`». Строка `path(\'admin/\', admin.site.urls)` уже была — это админка.\n'
   'Запомните: в `config/urls.py` пишем **одну строку на приложение**. Новые страницы приложения добавляются в его `urls.py`, а ядро больше не трогаем.',
   '4-qadam. Ilovani yadroga ulaymiz: include\n'
   'Yadro hozircha `courses/urls.py` haqida bilmaydi. `config/urls.py` ga `path(\'\', include(\'courses.urls\'))` qatorini qo‘shamiz va importda `path` yoniga `include` ni yozamiz.\n'
   '**include** (ilova manzillarini ulash) yadroga aytadi: «`admin/` bo‘lmagan hamma narsani `courses/urls.py` dan qidir». `path(\'admin/\', admin.site.urls)` qatori avvaldan bor edi — bu admin panel.\n'
   'Eslab qoling: `config/urls.py` da **har bir ilovaga bitta qator** yozamiz. Ilovaning yangi sahifalari uning `urls.py` siga qo‘shiladi, yadroga esa boshqa tegmaymiz.',
   CONFIG_URLS, file='config/urls.py', added=(2, 6)),
 s('result', 'code',
   'Результат: цепочка работает\n'
   'Запустите `python manage.py runserver` и откройте `http://127.0.0.1:8000/` — вместо ракеты заголовок «IT Academy». В терминале `"GET / HTTP/1.1" 200` — **200** (код ответа) значит «всё в порядке».\n'
   'Весь путь: `/` → `config/urls.py` (ядро, `include`) → `courses/urls.py` (`path(\'\', views.home)`) → `views.home` → `render` → `templates/home.html` → браузер.\n'
   'Запомните: если страница не открылась — идите по цепочке и ищите, на каком звене она оборвалась.',
   'Natija: zanjir ishlayapti\n'
   '`python manage.py runserver` ni ishga tushiring va `http://127.0.0.1:8000/` ni oching — raketa o‘rniga «IT Academy» sarlavhasi. Terminalda `"GET / HTTP/1.1" 200` — **200** (javob kodi) «hammasi joyida» degani.\n'
   'To‘liq yo‘l: `/` → `config/urls.py` (yadro, `include`) → `courses/urls.py` (`path(\'\', views.home)`) → `views.home` → `render` → `templates/home.html` → brauzer.\n'
   'Eslab qoling: sahifa ochilmasa — zanjir bo‘ylab yuring va qaysi bo‘g‘inda uzilganini qidiring.',
   'python manage.py runserver', file='Терминал · (academy)', output=RUN_LOG, visual='first-page'),
 s('about', 'code',
   'Вторая страница: «О нас» за три шага\n'
   'Новая страница — те же звенья: 1) шаблон `templates/about.html` (каркас как у `home.html`, заголовок «About us» и список курсов), 2) функция `about` в `courses/views.py`, 3) строка `path(\'about/\', views.about)` в `courses/urls.py`.\n'
   '`config/urls.py` **не трогаем**: приложение уже подключено через `include`. Адрес пишем без первого слеша, но со слешем в конце: `\'about/\'`.\n'
   'Откройте `127.0.0.1:8000/about/`. Запомните формулу: **шаблон → функция → path в urls.py приложения**.',
   'Ikkinchi sahifa: uch qadamda «Biz haqimizda»\n'
   'Yangi sahifa — o‘sha bo‘g‘inlar: 1) `templates/about.html` shabloni (karkasi `home.html` dagidek, «About us» sarlavhasi va kurslar ro‘yxati), 2) `courses/views.py` da `about` funksiyasi, 3) `courses/urls.py` da `path(\'about/\', views.about)` qatori.\n'
   '`config/urls.py` ga **tegmaymiz**: ilova `include` orqali allaqachon ulangan. Manzil birinchi slesh siz, lekin oxirida slesh bilan yoziladi: `\'about/\'`.\n'
   '`127.0.0.1:8000/about/` ni oching. Formulani eslab qoling: **shablon → funksiya → ilova urls.py sidagi path**.',
   VIEWS_ABOUT, file='courses/views.py', alt_code=APP_URLS_ABOUT, alt_file='courses/urls.py', added=(7, 8), alt_added=(6,)),
 s('errors', 'explanation',
   'Частые ошибки: какое звено сломалось\n'
   '**Page not found (404)** — адрес не нашёлся в `urls.py`: проверьте строку `path` и слеш в конце. Если в списке адресов на странице ошибки только `admin/` — забыли `include` в `config/urls.py`. **NameError: name \'include\' is not defined** — забыли `include` в импорте.\n'
   '**AttributeError: module \'courses.views\' has no attribute \'about\'** — в `urls.py` есть адрес, а функции во `views.py` нет (или опечатка в имени). **TemplateDoesNotExist: about.html** — нет шаблона, опечатка в имени файла или забыли `DIRS`.\n'
   '**ImportError: cannot import name \'view\'** — в `from . import views` потеряли **s**. При ошибках в `urls.py` и `views.py` сервер останавливается — исправьте и запустите снова.',
   'Ko‘p uchraydigan xatolar: qaysi bo‘g‘in buzildi\n'
   '**Page not found (404)** — manzil `urls.py` da topilmadi: `path` qatorini va oxiridagi sleshni tekshiring. Xato sahifasidagi manzillar ro‘yxatida faqat `admin/` bo‘lsa — `config/urls.py` da `include` unutilgan. **NameError: name \'include\' is not defined** — importda `include` unutilgan.\n'
   '**AttributeError: module \'courses.views\' has no attribute \'about\'** — `urls.py` da manzil bor, `views.py` da esa funksiya yo‘q (yoki nomida xato). **TemplateDoesNotExist: about.html** — shablon yo‘q, fayl nomida xato yoki `DIRS` unutilgan.\n'
   '**ImportError: cannot import name \'view\'** — `from . import views` da **s** tushib qolgan. `urls.py` va `views.py` dagi xatolarda server to‘xtaydi — tuzating va qayta ishga tushiring.'),
 s('check-files', 'practice',
   'Сколько файлов?\nПриложение `courses` уже подключено к ядру. Вы добавляете страницу «Контакты» `/contacts/`. В скольких файлах нужно написать код? Введите число.',
   'Nechta fayl?\n`courses` ilovasi yadroga allaqachon ulangan. Siz «Kontaktlar» `/contacts/` sahifasini qo‘shyapsiz. Kodni nechta faylga yozish kerak? Sonni kiriting.',
   answer=3, hint_ru='Шаблон contacts.html, функция в views.py и path в courses/urls.py. config/urls.py не трогаем.',
   hint_uz='contacts.html shabloni, views.py da funksiya va courses/urls.py da path. config/urls.py ga tegmaymiz.'),
 s('summary', 'summary',
   'Итог урока\n'
   'Ядро `config` (настройки + главный `urls.py`) подключает приложения. Приложение `courses`: `\'courses\'` в `INSTALLED_APPS`, свой `urls.py`, свои функции во `views.py`. Шаблоны — в `templates` рядом с `manage.py` (`DIRS`). Цепочка: адрес → `config/urls.py` → `include` → `courses/urls.py` → view → шаблон → браузер.\n'
   'Запомните формулу новой страницы: **шаблон → функция → path в urls.py приложения**. Меню и `<!DOCTYPE html>` сейчас повторяются в каждом шаблоне — в следующем уроке уберём повтор общим шаблоном `base.html`.',
   'Dars yakuni\n'
   '`config` yadrosi (sozlamalar + asosiy `urls.py`) ilovalarni ulaydi. `courses` ilovasi: `INSTALLED_APPS` da `\'courses\'`, o‘z `urls.py` si, `views.py` da o‘z funksiyalari. Shablonlar — `manage.py` yonidagi `templates` da (`DIRS`). Zanjir: manzil → `config/urls.py` → `include` → `courses/urls.py` → view → shablon → brauzer.\n'
   'Yangi sahifa formulasini eslab qoling: **shablon → funksiya → ilova urls.py sidagi path**. Menyu va `<!DOCTYPE html>` hozir har bir shablonda takrorlanadi — keyingi darsda takrorni `base.html` umumiy shabloni bilan olib tashlaymiz.'),
]


def task(ru, uz, ru_steps, uz_steps, check_ru, check_uz, files, workshop=False):
    """files: [(label, code)] — shown under «Показать решение»."""
    return dict(ru=ru, uz=uz, ru_steps=ru_steps, uz_steps=uz_steps, check_ru=check_ru, check_uz=check_uz,
                files=files, workshop=workshop)


SETTINGS_SNIPPET = "INSTALLED_APPS = [\n    ...\n    'courses',\n]\n\nTEMPLATES = [\n    {\n        ...\n        'DIRS': [BASE_DIR / 'templates'],\n        ...\n    },\n]"

# Практика — session 1, done together with the teacher in the through-project academy.
PRACTICE = (
 task('Цепочка для главной и «О нас»', 'Bosh sahifa va «Biz haqimizda» uchun zanjir',
      ('В проекте `academy` создайте приложение `courses` и подключите его в `INSTALLED_APPS`. Папку `templates` рядом с `manage.py` пропишите в `DIRS`.',
       'По шагам урока: `templates/home.html` → функция `home` → `courses/urls.py` → `include(\'courses.urls\')` в `config/urls.py`. Проверьте главную.',
       'Добавьте «О нас» `/about/`: шаблон, функция `about`, строка `path` в `courses/urls.py`. `config/urls.py` не трогайте.'),
      ('`academy` loyihasida `courses` ilovasini yarating va `INSTALLED_APPS` ga ulang. `manage.py` yonidagi `templates` papkasini `DIRS` ga yozing.',
       'Dars qadamlari bo‘yicha: `templates/home.html` → `home` funksiyasi → `courses/urls.py` → `config/urls.py` da `include(\'courses.urls\')`. Bosh sahifani tekshiring.',
       '«Biz haqimizda» `/about/` ni qo‘shing: shablon, `about` funksiyasi, `courses/urls.py` da `path` qatori. `config/urls.py` ga tegmang.'),
      'Открываются `127.0.0.1:8000/` и `127.0.0.1:8000/about/`. В `config/urls.py` только две строки: `admin/` и `include`.',
      '`127.0.0.1:8000/` va `127.0.0.1:8000/about/` ochiladi. `config/urls.py` da faqat ikki qator: `admin/` va `include`.',
      [('Терминал', 'python manage.py startapp courses'), ('config/settings.py', SETTINGS_SNIPPET),
       ('templates/home.html', HOME_HTML), ('templates/about.html', ABOUT_HTML),
       ('courses/views.py', VIEWS_ABOUT), ('courses/urls.py', APP_URLS_ABOUT), ('config/urls.py', CONFIG_URLS)]),
 task('«Контакты» и меню', '«Kontaktlar» va menyu',
      ('Добавьте третью страницу «Контакты» `/contacts/`: адрес центра и телефон (можно выдуманные). Назовите вслух три файла, в которые пишете код.',
       'В `<body>` **всех трёх** шаблонов первой строкой вставьте одинаковое меню: `<a href="/">Home</a>`, `<a href="/about/">About us</a>`, `<a href="/contacts/">Contacts</a>`.',
       'Откройте `127.0.0.1:8000/students/` и прочитайте, какие адреса Django перечислил на странице ошибки.'),
      ('Uchinchi «Kontaktlar» `/contacts/` sahifasini qo‘shing: markaz manzili va telefoni (o‘ylab topilgan bo‘lishi mumkin). Kod yozadigan uchta faylni ovoz chiqarib ayting.',
       '**Uchala** shablonning `<body>` iga birinchi qator qilib bir xil menyu qo‘ying: `<a href="/">Home</a>`, `<a href="/about/">About us</a>`, `<a href="/contacts/">Contacts</a>`.',
       '`127.0.0.1:8000/students/` ni oching va xato sahifasida Django qaysi manzillarni sanab o‘tganini o‘qing.'),
      'Три файла: `contacts.html`, `views.py`, `courses/urls.py`. По меню открываются все три страницы. `/students/` — **404**, в списке `admin/` и адреса приложения: пустой (главная), `about/`, `contacts/`. Учеников добавим в уроке про форму записи.',
      'Uchta fayl: `contacts.html`, `views.py`, `courses/urls.py`. Menyu orqali uchala sahifa ochiladi. `/students/` — **404**, ro‘yxatda `admin/` va ilova manzillari: bo‘sh (bosh sahifa), `about/`, `contacts/`. O‘quvchilarni yozilish formasi darsida qo‘shamiz.',
      [('templates/contacts.html', CONTACTS_HTML), ('courses/views.py', VIEWS_FULL), ('courses/urls.py', APP_URLS_FULL),
       ('templates/home.html', HOME_MENU_HTML)]),
 task('Сломайте цепочку и найдите звено', 'Zanjirni buzing va bo‘g‘inni toping',
      ('Закомментируйте в `config/urls.py` строку с `include` и откройте `/about/`. Какие адреса Django показал? Верните строку.',
       'В `courses/urls.py` поменяйте `views.about` на `views.abot`. Что написано в терминале? Исправьте и запустите сервер.',
       'Переименуйте `templates/about.html` в `abaut.html` и откройте `/about/`. Прочитайте название ошибки и верните имя.'),
      ('`config/urls.py` da `include` qatorini izohga oling va `/about/` ni oching. Django qaysi manzillarni ko‘rsatdi? Qatorni qaytaring.',
       '`courses/urls.py` da `views.about` ni `views.abot` ga almashtiring. Terminalda nima yozildi? Tuzating va serverni ishga tushiring.',
       '`templates/about.html` ni `abaut.html` deb qayta nomlang va `/about/` ni oching. Xato nomini o‘qing va nomni qaytaring.'),
      'Звено 1 (ядро): **404**, в списке только `admin/`. Звено 2 (адрес → функция): `AttributeError: module \'courses.views\' has no attribute \'abot\'. Did you mean: \'about\'?` — Django даже подсказал, сервер остановился. Звено 3 (шаблон): `TemplateDoesNotExist: about.html`.',
      '1-bo‘g‘in (yadro): **404**, ro‘yxatda faqat `admin/`. 2-bo‘g‘in (manzil → funksiya): `AttributeError: module \'courses.views\' has no attribute \'abot\'. Did you mean: \'about\'?` — Django hatto maslahat berdi, server to‘xtadi. 3-bo‘g‘in (shablon): `TemplateDoesNotExist: about.html`.',
      [('config/urls.py', "# path('', include('courses.urls')),   ← сломано: ядро не знает о приложении"),
       ('courses/urls.py', "path('about/', views.abot),   ← сломано: такой функции нет")]),
)

CENTER_VIEWS = '''from django.shortcuts import render


def home(request):
    return render(request, 'home.html')


def languages(request):
    return render(request, 'languages.html')


def contacts(request):
    return render(request, 'contacts.html')'''

CENTER_APP_URLS = '''from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('languages/', views.languages),
    path('contacts/', views.contacts),
]'''

CENTER_CONFIG_URLS = '''from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('pages.urls')),
]'''

MENU = '<p><a href="/">Home</a> | <a href="/languages/">Languages</a> | <a href="/contacts/">Contacts</a></p>'

# Практикум — session 2: the student repeats everything alone in a new project.
WORKSHOP = (
 task('Новый проект с нуля', 'Noldan yangi loyiha',
      ('Сделаем сайт языкового центра. На рабочем столе создайте папку `language_center` и откройте её в VS Code. Без подсказок: окружение, активация, Django, проект `config` с точкой.',
       'Создайте приложение `pages`, добавьте его в `INSTALLED_APPS`. Папку `templates` рядом с `manage.py` пропишите в `DIRS`.',
       'Создайте `pages/urls.py` с пустым списком `urlpatterns = []` и подключите его в ядро: `path(\'\', include(\'pages.urls\'))`.'),
      ('Til markazi saytini qilamiz. Ish stolida `language_center` papkasini yarating va VS Code da oching. Yordamsiz: muhit, faollashtirish, Django, nuqta bilan `config` loyihasi.',
       '`pages` ilovasini yarating, uni `INSTALLED_APPS` ga qo‘shing. `manage.py` yonidagi `templates` papkasini `DIRS` ga yozing.',
       'Bo‘sh `urlpatterns = []` ro‘yxati bilan `pages/urls.py` ni yarating va uni yadroga ulang: `path(\'\', include(\'pages.urls\'))`.'),
      'Сервер запускается без ошибок. На `/` пока ракета Django: в приложении ещё нет ни одного адреса. Откройте `/languages/` — **404**, в списке только `admin/`.',
      'Server xatosiz ishga tushadi. `/` da hozircha Django raketasi: ilovada hali birorta manzil yo‘q. `/languages/` ni oching — **404**, ro‘yxatda faqat `admin/`.',
      [('Терминал · macOS', 'mkdir language_center\ncd language_center\nuv venv\nsource .venv/bin/activate      # Windows: .venv\\Scripts\\activate\nuv pip install django\ndjango-admin startproject config .\npython manage.py startapp pages'),
       ('config/settings.py', SETTINGS_SNIPPET.replace("'courses'", "'pages'")),
       ('pages/urls.py', 'from django.urls import path\nfrom . import views\n\nurlpatterns = []'),
       ('config/urls.py', CENTER_CONFIG_URLS)],
      workshop=True),
 task('Три страницы языкового центра', 'Til markazining uchta sahifasi',
      ('По формуле «шаблон → функция → path»: главная `/`, «Языки» `/languages/`, «Контакты» `/contacts/`. `config/urls.py` больше не трогайте.',
       'На главной — название центра и одна фраза. На «Языках» — список из трёх языков. На «Контактах» — адрес и телефон (можно выдуманные).',
       'В каждом шаблоне первой строкой в `<body>` — одинаковое меню из трёх ссылок: `<a href="/">`, `<a href="/languages/">`, `<a href="/contacts/">`.'),
      ('«shablon → funksiya → path» formulasi bo‘yicha: bosh sahifa `/`, «Tillar» `/languages/`, «Kontaktlar» `/contacts/`. `config/urls.py` ga boshqa tegmang.',
       'Bosh sahifada — markaz nomi va bitta gap. «Tillar» da — uchta til ro‘yxati. «Kontaktlar» da — manzil va telefon (o‘ylab topilgan bo‘lishi mumkin).',
       'Har bir shablonda `<body>` dagi birinchi qator — uchta havoladan iborat bir xil menyu: `<a href="/">`, `<a href="/languages/">`, `<a href="/contacts/">`.'),
      'По ссылкам меню открываются все три страницы. В `config/urls.py` по-прежнему две строки.',
      'Menyu havolalari orqali uchala sahifa ochiladi. `config/urls.py` da hamon ikki qator.',
      [('pages/views.py', CENTER_VIEWS), ('pages/urls.py', CENTER_APP_URLS),
       ('templates/home.html', page('Lingua Center', MENU + '\n<h1>Lingua Center</h1>\n<p>Learn a new language in three months.</p>')),
       ('templates/languages.html', page('Languages', MENU + '\n<h1>Languages</h1>\n<ul>\n    <li>English</li>\n    <li>Russian</li>\n    <li>Korean</li>\n</ul>')),
       ('templates/contacts.html', page('Contacts', MENU + '\n<h1>Contacts</h1>\n<p>Address: Amir Temur Street 10, Tashkent</p>\n<p>Phone: +998 90 765 43 21</p>'))],
      workshop=True),
 task('Четвёртая страница — сами', 'To‘rtinchi sahifa — mustaqil',
      ('Добавьте страницу «Преподаватели» `/teachers/`: список из трёх преподавателей и их языков.',
       'Добавьте ссылку на неё в меню на **всех** страницах.',
       'Покажите учителю все 4 страницы и одну несуществующую, например `/blog/`, и объясните, на каком звене цепочки она остановилась.'),
      ('«O‘qituvchilar» `/teachers/` sahifasini qo‘shing: uchta o‘qituvchi va ularning tillari ro‘yxati.',
       'Unga havolani **hamma** sahifalardagi menyuga qo‘shing.',
       'O‘qituvchiga 4 ta sahifani va bitta mavjud bo‘lmagan sahifani, masalan `/blog/` ni ko‘rsating va u zanjirning qaysi bo‘g‘inida to‘xtaganini tushuntiring.'),
      'Все 4 страницы открываются. `/blog/` — **404**: ядро передало адрес в `pages/urls.py`, а там такой строки нет. В списке ошибки `admin/` и 4 адреса приложения.',
      '4 ta sahifa ochiladi. `/blog/` — **404**: yadro manzilni `pages/urls.py` ga berdi, u yerda esa bunday qator yo‘q. Xato ro‘yxatida `admin/` va ilovaning 4 ta manzili.',
      [('pages/views.py', "def teachers(request):\n    return render(request, 'teachers.html')"),
       ('pages/urls.py', "    path('teachers/', views.teachers),"),
       ('templates/teachers.html', page('Teachers', '<h1>Teachers</h1>\n<ul>\n    <li>Anna — English</li>\n    <li>Olga — Russian</li>\n    <li>Min-ji — Korean</li>\n</ul>'))],
      workshop=True),
)

CAFE_VIEWS = '''from django.shortcuts import render


def home(request):
    return render(request, 'home.html')


def menu(request):
    return render(request, 'menu.html')'''

CAFE_APP_URLS = '''from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('menu/', views.menu),
]'''

CAFE_URLS = '''from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('menu.urls')),
]'''

HOMEWORK = dict(
 title_ru='02 · Первое приложение: app, view, template и url', title_uz='02 · Birinchi ilova: app, view, template va url',
 summary_ru='Три новых проекта: в каждом своё приложение и две страницы из шаблонов.',
 summary_uz='Uchta yangi loyiha: har birida o‘z ilovasi va shablonlardan ikkita sahifa.',
 ru='Три сайта с двумя страницами\n\n'
    'Создайте три новых проекта, каждый в своей папке и со своим окружением: `cafe_site` с приложением `menu`, `library_site` с приложением `books`, `gym_site` с приложением `trainers`.\n\n'
    'В каждом проекте две страницы: главная `/` с названием и одной фразой, и вторая страница: `/menu/` — список из 4 блюд с ценами, `/books/` — список из 4 книг с авторами, `/trainers/` — список из 3 тренеров. На обеих страницах — ссылки друг на друга.\n\n'
    'Проверьте себя: приложение есть в `INSTALLED_APPS`; у приложения свой `urls.py`, подключённый в `config/urls.py` через `include`; шаблоны лежат в `templates` рядом с `manage.py`; в `DIRS` указан `BASE_DIR / \'templates\'`; несуществующий адрес даёт 404, а не другую ошибку.',
 uz='Ikki sahifali uchta sayt\n\n'
    'Uchta yangi loyiha yarating, har biri o‘z papkasida va o‘z muhiti bilan: `menu` ilovali `cafe_site`, `books` ilovali `library_site`, `trainers` ilovali `gym_site`.\n\n'
    'Har bir loyihada ikkita sahifa: nomi va bitta gapi bor bosh sahifa `/` va ikkinchi sahifa: `/menu/` — narxlari bilan 4 ta taom ro‘yxati, `/books/` — mualliflari bilan 4 ta kitob ro‘yxati, `/trainers/` — 3 ta murabbiy ro‘yxati. Ikkala sahifada — bir-biriga havolalar.\n\n'
    'O‘zingizni tekshiring: ilova `INSTALLED_APPS` da bor; ilovaning `config/urls.py` ga `include` orqali ulangan o‘z `urls.py` si bor; shablonlar `manage.py` yonidagi `templates` da; `DIRS` da `BASE_DIR / \'templates\'` ko‘rsatilgan; mavjud bo‘lmagan manzil boshqa xato emas, 404 beradi.',
 solution='''# cafe_site; library_site (books) and gym_site (trainers) are the same
mkdir cafe_site
cd cafe_site
uv venv
source .venv/bin/activate      # Windows: .venv\\Scripts\\activate
uv pip install django
django-admin startproject config .
python manage.py startapp menu

# config/settings.py
INSTALLED_APPS = [..., 'menu']
TEMPLATES[0]['DIRS'] = [BASE_DIR / 'templates']

# menu/urls.py — create it yourself, then include('menu.urls') in config/urls.py''',
 files=[('menu/views.py', CAFE_VIEWS), ('menu/urls.py', CAFE_APP_URLS), ('config/urls.py', CAFE_URLS),
        ('templates/home.html', '<h1>Cafe Plov</h1>\n<p>The best plov in the city.</p>\n<a href="/menu/">Menu</a>'),
        ('templates/menu.html', '<h1>Menu</h1>\n<ul>\n    <li>Plov — 45000</li>\n    <li>Lagman — 35000</li>\n    <li>Samsa — 8000</li>\n    <li>Tea — 5000</li>\n</ul>\n<a href="/">Home</a>')],
)
