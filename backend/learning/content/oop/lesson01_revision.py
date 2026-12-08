"""OOP lesson 01 revision (2026-11-14, owner approved).

Code examples of lesson41.py stay unchanged. Changes:
- explanations rewritten in the course style (no PDF/page/chapter references, «Запомните…»);
- visuals replaced by OopVisuals.tsx (config key oop_visual); id() block removed; __new__ kept;
- PDF tasks 3.1–3.3 moved to class practice (oop-practice-01);
- homework oop-lesson-41-tasks replaced by three new tasks with teacher solutions.
"""
from copy import deepcopy
from .common import block, lesson
from .lesson41 import BLOCKS as OLD_BLOCKS
from .intro_tasks import TASKS as PDF_TASKS, BOOK_TEST, PHONE_TEST, CAR_BROKEN, CAR_SOLUTION

P = '\n\n'.join

# key -> (ru, uz, code_after, oop_visual)
TEXTS = {
 'intro': (P([
  'ООП: что это и зачем',
  '**ООП** (объектно-ориентированное программирование) — способ писать программу из **объектов**. У каждого объекта свои данные и свои действия.',
  'Пример — телефоны. У каждого свой бренд и свой заряд, но действия у всех одинаковые: `call()` (позвонить) и `charge()` (зарядить). Описание «каким бывает телефон» — это **класс**. Каждый конкретный телефон — **объект**.',
  'В схеме нажмите «Создать объект», потом зарядите один телефон: изменится только он.',
  'Сегодня разберём: класс, объект, атрибут, `__init__` и `self`.']), P([
  'OOP: bu nima va nega kerak',
  '**OOP** (obyektga yo‘naltirilgan dasturlash) — dasturni **obyektlardan** yozish usuli. Har bir obyektning o‘z ma’lumoti va o‘z amallari bor.',
  'Misol — telefonlar. Har birining o‘z brendi va o‘z zaryadi bor, lekin amallari bir xil: `call()` (qo‘ng‘iroq qilish) va `charge()` (zaryadlash). «Telefon qanday bo‘ladi» degan tavsif — bu **klass**. Har bir aniq telefon — **obyekt**.',
  'Sxemada «Obyekt yaratish»ni bosing, keyin bitta telefonni zaryadlang: faqat o‘sha o‘zgaradi.',
  'Bugun ko‘ramiz: klass, obyekt, atribut, `__init__` va `self`.']), None, 'objects'),
 'principles': (P([
  'Четыре принципа ООП: первое знакомство',
  'Это карта на весь курс ООП. Сегодня только смотрим — код к каждому принципу будет в следующих уроках.',
  '**Абстракция** (видим только нужное) — нажимаем «Позвонить» и не думаем, как устроена связь внутри.',
  '**Инкапсуляция** (данные и действия вместе) — телефон хранит заряд и сам умеет заряжаться.',
  '**Наследование** (новый класс берёт всё от старого) — смартфон умеет всё, что телефон, и ещё снимает фото.',
  '**Полиморфизм** (одна команда — разный результат) — `sound()` у собаки даёт «Woof», у кошки — «Meow».',
  'Нажимайте на принципы в схеме.']), P([
  'OOP ning to‘rt tamoyili: birinchi tanishuv',
  'Bu butun OOP kursi uchun xarita. Bugun faqat ko‘ramiz — har bir tamoyil kodi keyingi darslarda bo‘ladi.',
  '**Abstraksiya** (faqat keraklisini ko‘ramiz) — «Qo‘ng‘iroq»ni bosamiz va ichkarida aloqa qanday ishlashini o‘ylamaymiz.',
  '**Inkapsulyatsiya** (ma’lumot va amal birga) — telefon zaryadni saqlaydi va o‘zi zaryadlana oladi.',
  '**Vorislik** (yangi klass eskisidan hammasini oladi) — smartfon telefon qila oladigan hamma narsani qiladi va yana suratga oladi.',
  '**Polimorfizm** (bitta buyruq — turli natija) — `sound()` itda «Woof», mushukda «Meow» beradi.',
  'Sxemadagi tamoyillarni bosib ko‘ring.']), None, 'principles'),
 'why-variables': (P([
  'Зачем нужны классы',
  'Напишем учёт студентов без классов и посмотрим, где неудобно.',
  'Попытка 1 — **отдельные переменные**. Для двух студентов это работает.',
  'Для 100 студентов нужно 300 переменных. Легко перепутать `student1_age` и `student2_age`. Пройти по всем студентам циклом нельзя.']), P([
  'Klasslar nega kerak',
  'Talabalar hisobini klasslarsiz yozib, qayerda noqulay ekanini ko‘ramiz.',
  '1-urinish — **alohida o‘zgaruvchilar**. Ikkita talaba uchun bu ishlaydi.',
  '100 talaba uchun 300 ta o‘zgaruvchi kerak. `student1_age` va `student2_age` ni adashtirish oson. Barcha talabalarni sikl bilan aylanib bo‘lmaydi.']), 1, None),
 'why-dictionaries': (P([
  'Попытка 2: словари и функции',
  'Каждый студент — **словарь**, средний балл считает функция `average`. Стало лучше, но проблемы остались.',
  '**Опечатки.** `student1["nmae"]` — ошибка `KeyError` появится только при запуске.',
  '**Разный вид.** В одном словаре можно забыть ключ `"grades"`.',
  '**Данные и действия отдельно.** Функция `average` лежит где-то в файле, и не видно, что она — для студентов.',
  '**Запомните:** класс соберёт данные и действия в одном месте. Проверки (например, возраст не меньше 0) мы всё равно пишем сами — научимся позже.']), P([
  '2-urinish: lug‘atlar va funksiyalar',
  'Har bir talaba — **lug‘at**, o‘rtacha bahoni `average` funksiyasi hisoblaydi. Yaxshiroq bo‘ldi, lekin muammolar qoldi.',
  '**Xato yozish.** `student1["nmae"]` — `KeyError` xatosi faqat ishga tushirganda chiqadi.',
  '**Har xil ko‘rinish.** Bitta lug‘atda `"grades"` kalitini unutish mumkin.',
  '**Ma’lumot va amal alohida.** `average` funksiyasi faylning boshqa joyida turadi va u talabalar uchun ekani ko‘rinmaydi.',
  '**Yodda tuting:** klass ma’lumot va amallarni bir joyga yig‘adi. Tekshiruvlarni (masalan, yosh 0 dan kam emas) baribir o‘zimiz yozamiz — keyinroq o‘rganamiz.']), 0, None),
 'solution-class': (P([
  'Решение: класс',
  'Теперь данные студента (`name`, `age`, `grades`) и действие `average` живут **вместе** — внутри класса `Student`.',
  '`madina` и `timur` — два объекта одного класса. Структура у них одинаковая, значения разные.',
  '`timur.average()` — объект сам считает свой средний балл.',
  'Если `__init__` и `self` пока непонятны — не страшно. Дальше разберём каждую строку.']), P([
  'Yechim: klass',
  'Endi talaba ma’lumoti (`name`, `age`, `grades`) va `average` amali **birga** — `Student` klassi ichida.',
  '`madina` va `timur` — bitta klassning ikkita obyekti. Tuzilmasi bir xil, qiymatlari har xil.',
  '`timur.average()` — obyekt o‘zining o‘rtacha bahosini o‘zi hisoblaydi.',
  '`__init__` va `self` hozircha tushunarsiz bo‘lsa — qo‘rqmang. Keyin har bir qatorni ko‘rib chiqamiz.']), 0, None),
 'already-objects': (P([
  'Вы уже используете объекты',
  'В Python всё — **объекты**: числа, строки, списки.',
  '`text.upper()` — у строки есть **метод** `upper` (действие строки).',
  '`numbers.append(5)` — у списка есть метод `append`.',
  '`type(text)` показывает `<class \'str\'>`: `str` — это **класс**, а `text` — его объект. `list` — тоже класс.',
  'Классы `str` и `list` написали создатели Python. Сейчас научимся писать свои.']), P([
  'Siz allaqachon obyektlardan foydalanasiz',
  'Python da hammasi — **obyektlar**: sonlar, satrlar, ro‘yxatlar.',
  '`text.upper()` — satrning `upper` **metodi** bor (satr amali).',
  '`numbers.append(5)` — ro‘yxatning `append` metodi bor.',
  '`type(text)` `<class \'str\'>` ni ko‘rsatadi: `str` — bu **klass**, `text` esa uning obyekti. `list` ham klass.',
  '`str` va `list` klasslarini Python yaratuvchilari yozgan. Endi o‘zimiznikini yozishni o‘rganamiz.']), 0, None),
 'analogies': (P([
  'Класс и объект',
  '**Класс** (шаблон) — описание: какие данные и действия будут у объектов.',
  '**Объект** (экземпляр) — конкретная вещь, сделанная по этому шаблону.',
  'Чертёж дома — класс, построенные дома — объекты. Форма для печенья — класс, печенья — объекты. Шаблон один, а объектов сколько угодно, и у каждого свои значения: один дом синий, другой белый.',
  '**Запомните:** класс — один, объектов — много. Данные хранятся в объектах.',
  'В схеме выберите пример и нажмите «Создать объект».']), P([
  'Klass va obyekt',
  '**Klass** (andoza) — tavsif: obyektlarda qanday ma’lumot va amallar bo‘lishi.',
  '**Obyekt** (nusxa) — shu andoza bo‘yicha yasalgan aniq narsa.',
  'Uy chizmasi — klass, qurilgan uylar — obyektlar. Pechene qolipi — klass, pechenelar — obyektlar. Andoza bitta, obyektlar esa istalgancha, va har birining o‘z qiymati bor: bir uy ko‘k, boshqasi oq.',
  '**Yodda tuting:** klass — bitta, obyektlar — ko‘p. Ma’lumot obyektlarda saqlanadi.',
  'Sxemada misolni tanlang va «Obyekt yaratish»ni bosing.']), None, 'class-object'),
 'vocabulary': (P([
  'Четыре главных слова',
  '**Класс** — шаблон.',
  '**Объект** (экземпляр класса) — вещь, созданная по шаблону.',
  '**Атрибут** — данные объекта: имя, возраст.',
  '**Метод** — действие объекта: функция внутри класса.',
  'Совет: атрибуты — существительные («у студента есть **имя**»), методы — глаголы («студент **здоровается**»).',
  'Нажмите на слово в схеме — подсветится его место в коде.']), P([
  'To‘rtta asosiy so‘z',
  '**Klass** — andoza.',
  '**Obyekt** (klass nusxasi) — andoza bo‘yicha yaratilgan narsa.',
  '**Atribut** — obyekt ma’lumoti: ism, yosh.',
  '**Metod** — obyekt amali: klass ichidagi funksiya.',
  'Maslahat: atributlar — otlar («talabaning **ismi** bor»), metodlar — fe’llar («talaba **salomlashadi**»).',
  'Sxemadagi so‘zni bosing — uning koddagi joyi yonadi.']), None, 'vocab'),
 'empty-class': (P([
  'Самый простой класс',
  '1. `class Dog:` — создаём класс `Dog`. Это только чертёж, собак ещё нет.',
  '2. `pass` — «ничего не делать». Внутри класса должна быть хотя бы одна строка.',
  '3. `Dog()` — скобки после имени класса **создают объект**.',
  '4. `rex = Dog()` — сохраняем объект в переменную `rex`.',
  '5. `spot = Dog()` — второй объект. Класс тот же, объект другой.',
  '6. `type(rex)` показывает `<class \'__main__.Dog\'>`: `rex` — объект класса `Dog`. `__main__` — имя нашего главного файла.',
  '7. `rex == spot` даёт `False`: это две разные собаки, как два разных дома.']), P([
  'Eng sodda klass',
  '1. `class Dog:` — `Dog` klassini yaratamiz. Bu faqat chizma, itlar hali yo‘q.',
  '2. `pass` — «hech narsa qilmaslik». Klass ichida kamida bitta qator bo‘lishi kerak.',
  '3. `Dog()` — klass nomidan keyingi qavslar **obyekt yaratadi**.',
  '4. `rex = Dog()` — obyektni `rex` o‘zgaruvchisiga saqlaymiz.',
  '5. `spot = Dog()` — ikkinchi obyekt. Klass o‘sha, obyekt boshqa.',
  '6. `type(rex)` `<class \'__main__.Dog\'>` ni ko‘rsatadi: `rex` — `Dog` klassining obyekti. `__main__` — asosiy faylimiz nomi.',
  '7. `rex == spot` `False` beradi: bular ikki xil it, xuddi ikki xil uy kabi.']), 0, None),
 'naming': (P([
  'Как называть классы',
  'Класс — с большой буквы, слова слитно: `Student`, `BankAccount`, `OnlineShop`. Это стиль **CamelCase**.',
  'Переменные, функции и методы — маленькими буквами через `_`: `bank_account`, `get_balance`. Это стиль **snake_case**.',
  'Так советует **PEP 8** (официальные правила оформления кода Python).']), P([
  'Klasslarni qanday nomlaymiz',
  'Klass — bosh harf bilan, so‘zlar qo‘shib yoziladi: `Student`, `BankAccount`, `OnlineShop`. Bu **CamelCase** uslubi.',
  'O‘zgaruvchi, funksiya va metodlar — kichik harflar bilan, `_` orqali: `bank_account`, `get_balance`. Bu **snake_case** uslubi.',
  'Buni **PEP 8** (Python kodini yozishning rasmiy qoidalari) tavsiya qiladi.']), None, None),
 'missing-attribute': (P([
  'У каждого объекта свои данные',
  '`rex.name = "Rex"` записывает имя **только в** `rex`. У `spot` своё хранилище.',
  'Возраст мы дали только `rex`. Поэтому `spot.age` даёт ошибку `AttributeError` (у объекта нет такого атрибута). Последняя строка ошибается специально.',
  'В настоящем коде атрибуты так не добавляют: легко забыть одно поле, и собаки получатся разные.',
  'Решение — `__init__`: каждая собака сразу при создании получает имя и возраст.']), P([
  'Har bir obyektning o‘z ma’lumoti',
  '`rex.name = "Rex"` ismni **faqat** `rex` ga yozadi. `spot` ning o‘z ombori bor.',
  'Yoshni faqat `rex` ga berdik. Shuning uchun `spot.age` `AttributeError` xatosini beradi (obyektda bunday atribut yo‘q). Oxirgi qator ataylab xato.',
  'Haqiqiy kodda atributlar bunday qo‘shilmaydi: bitta maydonni unutish oson va itlar har xil bo‘lib qoladi.',
  'Yechim — `__init__`: har bir it yaratilganda darhol ism va yosh oladi.']), 0, None),
 'init': (P([
  'Конструктор __init__ и self',
  'Аналогия: вы купили телефон и включили его первый раз. Он сразу просит выбрать язык, ввести имя, подключить Wi-Fi. Это **первая настройка** — один раз, при «рождении» телефона.',
  '`__init__` (первая настройка объекта) — Python запускает его **сам**, когда создаёт объект.',
  '`Dog("Rex", 3)` — значения из скобок попадают в `__init__`: `name = "Rex"`, `age = 3`.',
  '`self.name = name` и `self.age = age` — сохраняем их **в объект**.',
  'Теперь собаку без имени и возраста создать нельзя: `Dog()` без аргументов даст ошибку.']), P([
  '__init__ konstruktori va self',
  'O‘xshatish: telefon sotib olib, uni birinchi marta yoqdingiz. U darhol til tanlash, ism kiritish, Wi-Fi ulashni so‘raydi. Bu **birinchi sozlash** — bir marta, telefon «tug‘ilganda».',
  '`__init__` (obyektning birinchi sozlanishi) — Python uni obyekt yaratganda **o‘zi** ishga tushiradi.',
  '`Dog("Rex", 3)` — qavsdagi qiymatlar `__init__` ga tushadi: `name = "Rex"`, `age = 3`.',
  '`self.name = name` va `self.age = age` — ularni **obyektga** saqlaymiz.',
  'Endi itni ism va yoshsiz yaratib bo‘lmaydi: argumentsiz `Dog()` xato beradi.']), 2, None),
 'init-steps': (P([
  'Что происходит при Dog("Rex", 3) — по шагам',
  '1. Python видит вызов класса `Dog(...)`.',
  '2. Python создаёт **пустой** объект — это делает `__new__`. Назовём его «объект №1».',
  '3. Python сам вызывает `__init__`: `self` = объект №1, `name` = "Rex", `age` = 3.',
  '4. `self.name = name` записывает "Rex" в объект №1.',
  '5. `self.age = age` записывает 3.',
  '6. `__init__` закончился. Объект №1 попадает в переменную `rex`.',
  'Нажимайте «Далее» в схеме и следите за объектом.']), P([
  'Dog("Rex", 3) da nima bo‘ladi — qadamma-qadam',
  '1. Python `Dog(...)` klass chaqiruvini ko‘radi.',
  '2. Python **bo‘sh** obyekt yaratadi — buni `__new__` qiladi. Uni «1-obyekt» deymiz.',
  '3. Python `__init__` ni o‘zi chaqiradi: `self` = 1-obyekt, `name` = "Rex", `age` = 3.',
  '4. `self.name = name` "Rex" ni 1-obyektga yozadi.',
  '5. `self.age = age` 3 ni yozadi.',
  '6. `__init__` tugadi. 1-obyekt `rex` o‘zgaruvchisiga tushadi.',
  'Sxemada «Keyingi»ni bosing va obyektni kuzating.']), None, 'init-steps'),
 'inside': (P([
  'Как это работает внутри',
  'Объект создаётся в два шага:',
  '1. `__new__` (создатель) — делает пустой объект. Python вызывает его сам, мы его не пишем и не видим.',
  '2. `__init__` (инициализатор) — заполняет этот объект данными: `self.name = name`.',
  'Поэтому `__init__` часто называют конструктором, но на самом деле объект уже создан, а `__init__` его только настраивает.',
  '**Запомните:** `__new__` создаёт, `__init__` заполняет.',
  'Что такое self',
  '`self` (этот объект) — ссылка на объект, с которым сейчас работает метод. Как слово «я»: Мадина говорит «я» — это Мадина, Тимур говорит «я» — это Тимур.',
  'В вызове `Dog("Rex", 3)` два аргумента, а в `def __init__(self, name, age)` три параметра. Первый, `self`, Python подставляет сам.',
  '`self` — не ключевое слово, а договорённость. Можно написать `this`, и код заработает, но все пишут `self` — пишите так же.',
  'Выберите собаку в схеме: `self` указывает именно на неё.']), P([
  'Ichkarida qanday ishlaydi',
  'Obyekt ikki qadamda yaratiladi:',
  '1. `__new__` (yaratuvchi) — bo‘sh obyekt yasaydi. Python uni o‘zi chaqiradi, biz uni yozmaymiz va ko‘rmaymiz.',
  '2. `__init__` (boshlang‘ich sozlovchi) — shu obyektni ma’lumot bilan to‘ldiradi: `self.name = name`.',
  'Shuning uchun `__init__` ni ko‘pincha konstruktor deyishadi, lekin aslida obyekt allaqachon yaratilgan, `__init__` uni faqat sozlaydi.',
  '**Yodda tuting:** `__new__` yaratadi, `__init__` to‘ldiradi.',
  'self nima',
  '`self` (shu obyekt) — metod hozir ishlayotgan obyektga havola. «Men» so‘zi kabi: Madina «men» desa — bu Madina, Timur «men» desa — bu Timur.',
  '`Dog("Rex", 3)` chaqiruvida ikkita argument bor, `def __init__(self, name, age)` da esa uchta parametr. Birinchisini, `self` ni, Python o‘zi qo‘yadi.',
  '`self` — kalit so‘z emas, kelishuv. `this` deb yozish mumkin va kod ishlaydi, lekin hamma `self` yozadi — siz ham shunday yozing.',
  'Sxemada itni tanlang: `self` aynan unga ishora qiladi.']), None, 'self'),
 'parameter-attribute': (P([
  'name и self.name — разные вещи',
  'В строке `self.name = dog_name` два разных имени.',
  'Справа `dog_name` — **параметр** (значение из скобок). Он живёт, пока работает `__init__`, потом исчезает.',
  'Слева `self.name` — **атрибут** (данные объекта). Он живёт, пока живёт объект.',
  'Аналогия: параметр — курьер, атрибут — посылка. Курьер приносит посылку и уходит, посылка остаётся дома.',
  'Здесь имена разные, и всё работает. Обычно их делают одинаковыми (`self.name = name`) — так легче читать.',
  '**Запомните:** слева от `=` — что хранит объект, справа — что пришло в скобках.']), P([
  'name va self.name — har xil narsalar',
  '`self.name = dog_name` qatorida ikki xil nom bor.',
  'O‘ngda `dog_name` — **parametr** (qavsdagi qiymat). U `__init__` ishlayotganda yashaydi, keyin yo‘qoladi.',
  'Chapda `self.name` — **atribut** (obyekt ma’lumoti). U obyekt yashaguncha yashaydi.',
  'O‘xshatish: parametr — kuryer, atribut — posilka. Kuryer posilkani olib kelib ketadi, posilka uyda qoladi.',
  'Bu yerda nomlar har xil va hammasi ishlaydi. Odatda ular bir xil qilinadi (`self.name = name`) — o‘qish osonroq.',
  '**Yodda tuting:** `=` ning chap tomonida — obyekt nimani saqlaydi, o‘ng tomonida — qavsdan nima keldi.']), 0, 'courier'),
 'defaults': (P([
  'Значения по умолчанию',
  'Параметру `__init__` можно дать **значение по умолчанию** (если ничего не передали — берётся оно), как у обычной функции.',
  '`Phone("Samsung")` — заряд не передали, поэтому `battery = 100`.',
  '`Phone("iPhone", 45)` — передали 45, оно и сохранится.',
  'Правило как у функций: параметры со значением по умолчанию пишут **после** обычных.']), P([
  'Standart qiymatlar',
  '`__init__` parametriga **standart qiymat** (hech narsa berilmasa — shu olinadi) berish mumkin, xuddi oddiy funksiyadagidek.',
  '`Phone("Samsung")` — zaryad berilmadi, shuning uchun `battery = 100`.',
  '`Phone("iPhone", 45)` — 45 berildi, o‘sha saqlanadi.',
  'Qoida funksiyalardagidek: standart qiymatli parametrlar oddiylaridan **keyin** yoziladi.']), 1, None),
 'computed': (P([
  'Не все атрибуты приходят из параметров',
  'В скобках передаём только `first_name` и `last_name`.',
  '`full_name` **вычисляется** внутри `__init__` из двух имён.',
  '`grades = []` — каждый новый студент начинает с пустого списка оценок, и у каждого свой список.',
  '**Запомните:** в `__init__` можно создавать атрибуты, которых нет в скобках.']), P([
  'Hamma atributlar parametrdan kelmaydi',
  'Qavsda faqat `first_name` va `last_name` ni beramiz.',
  '`full_name` `__init__` ichida ikki ismdan **hisoblanadi**.',
  '`grades = []` — har bir yangi talaba bo‘sh baholar ro‘yxati bilan boshlaydi va har birining o‘z ro‘yxati bor.',
  '**Yodda tuting:** `__init__` ichida qavsda yo‘q atributlarni ham yaratish mumkin.']), 0, None),
 'error-self': (P([
  'Ошибка 1: забыли self в параметрах',
  'Python всегда передаёт объект **первым** аргументом. Здесь он вызывает `__init__(объект, "Rex")` — два аргумента, а место только для одного.',
  'Текст ошибки: `takes 1 positional argument but 2 were given`.',
  'Пример ошибается специально. Исправление: `def __init__(self, name):`.']), P([
  '1-xato: parametrlarda self unutilgan',
  'Python obyektni doim **birinchi** argument qilib beradi. Bu yerda u `__init__(obyekt, "Rex")` ni chaqiradi — ikkita argument, joy esa bittaga.',
  'Xato matni: `takes 1 positional argument but 2 were given`.',
  'Misol ataylab xato. Tuzatish: `def __init__(self, name):`.']), 0, None),
 'error-attribute': (P([
  'Ошибка 2: забыли self. перед атрибутом',
  '`name = name` записывает переменную саму в себя. В объект ничего не попадает, он остаётся пустым.',
  'Поэтому `rex.name` даёт `AttributeError`.',
  'Исправление: `self.name = name`. Слева — место в объекте, справа — то, что пришло в скобках.']), P([
  '2-xato: atribut oldida self. unutilgan',
  '`name = name` o‘zgaruvchini o‘ziga yozadi. Obyektga hech narsa tushmaydi, u bo‘sh qoladi.',
  'Shuning uchun `rex.name` `AttributeError` beradi.',
  'Tuzatish: `self.name = name`. Chapda — obyektdagi joy, o‘ngda — qavsdan kelgan qiymat.']), 0, None),
 'error-init': (P([
  'Ошибка 3: опечатка в имени __init__',
  'Здесь `_init_` — по одному подчёркиванию. Для Python это обычный метод, а не первая настройка. Python не находит `__init__` и считает, что класс не принимает аргументов — `TypeError`.',
  'Ещё частая опечатка — `__int__`.',
  '**Запомните:** `__init__` — два подчёркивания, `init`, два подчёркивания.']), P([
  '3-xato: __init__ nomida xato',
  'Bu yerda `_init_` — bittadan pastki chiziq. Python uchun bu oddiy metod, birinchi sozlash emas. Python `__init__` ni topmaydi va klass argument qabul qilmaydi deb hisoblaydi — `TypeError`.',
  'Yana bir ko‘p uchraydigan xato — `__int__`.',
  '**Yodda tuting:** `__init__` — ikkita pastki chiziq, `init`, ikkita pastki chiziq.']), 0, None),
 'error-return': (P([
  'Ошибка 4: return в __init__',
  '`__init__` ничего не возвращает: объект возвращает сам Python.',
  '`return 5` даёт `TypeError: __init__() should return None`.',
  'Дальше — вкладка «Практика»: пять коротких проверок и задачи для работы в классе.']), P([
  '4-xato: __init__ ichida return',
  '`__init__` hech narsa qaytarmaydi: obyektni Python o‘zi qaytaradi.',
  '`return 5` `TypeError: __init__() should return None` beradi.',
  'Keyin — «Mashq» bo‘limi: beshta qisqa tekshiruv va darsda ishlash uchun masalalar.']), 0, None),
}

CLASS_TASKS = block('class-tasks', 'theory', P([
  'Задачи на уроке',
  'Три задачи решаем вместе в классе:',
  '1. **Книга** — класс `Book` с тремя атрибутами.',
  '2. **Телефон** — значение по умолчанию и атрибут `is_on`, которого нет в скобках.',
  '3. **Найди ошибки** — три ошибки в классе `Car`.',
  'Домашние задачи другие — они в разделе «Задачи».']), P([
  'Darsdagi masalalar',
  'Uchta masalani sinfda birga yechamiz:',
  '1. **Kitob** — uchta atributli `Book` klassi.',
  '2. **Telefon** — standart qiymat va qavsda yo‘q `is_on` atributi.',
  '3. **Xatolarni toping** — `Car` klassidagi uchta xato.',
  'Uy vazifalari boshqa — ular «Masalalar» bo‘limida.']))
CLASS_TASKS['config'].update(practice_tab=True, task_slug='oop-practice-01')


def build_blocks():
    result = []
    for old in OLD_BLOCKS:
        key = old['key']
        if key in ('identity', 'oop-task-book', 'oop-task-phone'):
            continue
        item = deepcopy(old)
        if key in TEXTS:
            ru, uz, code_after, visual = TEXTS[key]
            item['ru'], item['uz'] = ru, uz
            for k in ('diagram', 'table', 'pdf_page', 'code_after'):
                item['config'].pop(k, None)
            if code_after is not None and item['code']:
                item['config']['code_after'] = code_after
            if visual:
                item['config']['oop_visual'] = visual
        else:
            item['config'].pop('pdf_page', None)
        result.append(item)
    result.append(CLASS_TASKS)
    return result


LESSON = lesson(41, 'oop-class-instance', 'Зачем классы: объект, self и __init__', 'Klass nega kerak: obyekt, self va __init__',
 'Зачем нужны классы, чем класс отличается от объекта, что делают __init__ и self.',
 'Klasslar nega kerak, klass obyektdan nimasi bilan farq qiladi, __init__ va self nima qiladi.',
 'Переменные, функции, словари, списки, параметры по умолчанию.',
 'O‘zgaruvchilar, funksiyalar, lug‘atlar, ro‘yxatlar, standart parametrlar.',
 'Отличить класс от объекта, назвать атрибуты и методы, написать __init__, объяснить self и исправить четыре частые ошибки.',
 'Klass va obyektni ajratish, atribut va metodni topish, __init__ yozish, self ni tushuntirish va to‘rtta odatiy xatoni tuzatish.',
 build_blocks())


# ---------- Class practice: the three tasks of the PDF (worked in class) ----------
PRACTICE_SLUG = 'oop-practice-01'
PRACTICE_TITLE = ('41 урок — практика в классе', '41-dars — sinfdagi mashq')
PRACTICE_SUMMARY = ('Три задачи для работы на уроке: книга, телефон, поиск ошибок.',
                    'Darsda ishlash uchun uchta masala: kitob, telefon, xatolarni topish.')
PRACTICE = [
 dict(key='book', title=('Книга', 'Kitob'),
  ru='Создайте класс `Book`. При создании книга получает три значения: название `title`, автора `author` и количество страниц `pages`. Создайте две книги и выведите их как в примере.',
  uz='`Book` klassini yarating. Kitob yaratilganda uchta qiymat oladi: nomi `title`, muallifi `author` va betlar soni `pages`. Ikkita kitob yarating va namunadagidek chiqaring.',
  hint=('Помощь: `class Book` → `def __init__(self, title, author, pages)` → `self.title = title`. Так же сохраните `author` и `pages`.',
        'Yordam: `class Book` → `def __init__(self, title, author, pages)` → `self.title = title`. `author` va `pages` ni ham shunday saqlang.'),
  check=BOOK_TEST, starter=PDF_TASKS[0]['starter'], solution=PDF_TASKS[0]['solution'], output=PDF_TASKS[0]['output']),
 dict(key='phone', title=('Телефон', 'Telefon'),
  ru='Создайте класс `Phone`. При создании он получает `brand`, `model` и `battery`; у `battery` значение по умолчанию 100. Атрибут `is_on` при создании всегда `False` — его не передают в скобках.',
  uz='`Phone` klassini yarating. Yaratilganda `brand`, `model` va `battery` ni oladi; `battery` ning standart qiymati 100. `is_on` atributi yaratilganda doim `False` — u qavsda berilmaydi.',
  hint=('Помощь: параметр со значением по умолчанию пишут последним. `self.is_on = False` — внутри `__init__`.',
        'Yordam: standart qiymatli parametr oxirida yoziladi. `self.is_on = False` — `__init__` ichida.'),
  check=PHONE_TEST, starter='', solution=PDF_TASKS[1]['solution'], output=PDF_TASKS[1]['output']),
 dict(key='errors', title=('Найди ошибки', 'Xatolarni toping'),
  ru='В этом коде три ошибки. Найдите их, объясните, почему это ошибки, и напишите исправленный код в редакторе.',
  uz='Bu kodda uchta xato bor. Ularni toping, nega xato ekanini tushuntiring va tuzatilgan kodni muharrirga yozing.',
  hint=('', ''), source=CAR_BROKEN, starter='', solution=CAR_SOLUTION, output=PDF_TASKS[2]['output']),
]

# ---------- Homework: three new tasks ----------
HOMEWORK_SLUG = 'oop-lesson-41-tasks'
HOMEWORK_TITLE = ('41 урок — задачи', '41-dars — masalalar')
HOMEWORK_SUMMARY = ('Домашние задачи: фильм, банковская карта, пицца с ошибками.',
                    'Uy vazifalari: film, bank kartasi, xatoli pitsa.')
MOVIE_CHECK = '''m1 = Movie("Inception", 2010, 148)
m2 = Movie("Up", 2009, 96)
print(m1.title, m1.year, m1.hours, "h", m1.rest, "min")
print(m2.title, m2.year, m2.hours, "h", m2.rest, "min")'''
MOVIE_SOLUTION = '''class Movie:
    def __init__(self, title, year, minutes):
        self.title = title
        self.year = year
        self.minutes = minutes
        self.hours = minutes // 60
        self.rest = minutes % 60

''' + MOVIE_CHECK
CARD_CHECK = '''c1 = Card("Ali", "8600123412345678")
c2 = Card("Madina", "9860000011112222", 50000)
print(c1.owner, c1.last4, c1.balance, c1.is_blocked)
print(c2.owner, c2.last4, c2.balance, c2.is_blocked)'''
CARD_SOLUTION = '''class Card:
    def __init__(self, owner, number, balance=0):
        self.owner = owner
        self.number = number
        self.balance = balance
        self.last4 = number[-4:]
        self.is_blocked = False

''' + CARD_CHECK
PIZZA_BROKEN = '''class Pizza
    def __init__(self, name, size=30, price):
        self.name = name
        size = size
        self.price = price
        return self

p1 = Pizza("Margherita", 65000)
p2 = Pizza("Pepperoni", 80000, 40)
print(p1.name, p1.size, p1.price)
print(p2.name, p2.size, p2.price)'''
PIZZA_SOLUTION = '''class Pizza:
    def __init__(self, name, price, size=30):
        self.name = name
        self.size = size
        self.price = price

p1 = Pizza("Margherita", 65000)
p2 = Pizza("Pepperoni", 80000, 40)
print(p1.name, p1.size, p1.price)
print(p2.name, p2.size, p2.price)'''
HOMEWORK = [
 dict(key='movie', title=('Кинотеатр', 'Kinoteatr'),
  ru='Кинотеатр хранит фильмы. Создайте класс `Movie`: при создании он получает название `title`, год `year` и длину в минутах `minutes`. Внутри `__init__` вычислите ещё два атрибута: `hours` — целые часы и `rest` — оставшиеся минуты.',
  uz='Kinoteatr filmlarni saqlaydi. `Movie` klassini yarating: yaratilganda nomi `title`, yili `year` va daqiqalardagi davomiyligi `minutes` ni oladi. `__init__` ichida yana ikkita atributni hisoblang: `hours` — butun soatlar va `rest` — qolgan daqiqalar.',
  hint=('Помощь: понадобятся `//` (целая часть) и `%` (остаток).', 'Yordam: `//` (butun qism) va `%` (qoldiq) kerak bo‘ladi.'),
  check=MOVIE_CHECK, starter='', solution=MOVIE_SOLUTION, output='Inception 2010 2 h 28 min\nUp 2009 1 h 36 min\n'),
 dict(key='card', title=('Банковская карта', 'Bank kartasi'),
  ru='Банк выпускает карты. Создайте класс `Card`: владелец `owner`, номер карты `number` (строка) и баланс `balance`, по умолчанию 0. Ещё два атрибута создайте внутри `__init__`: `last4` — последние 4 цифры номера, `is_blocked` — всегда `False` у новой карты.',
  uz='Bank kartalar chiqaradi. `Card` klassini yarating: egasi `owner`, karta raqami `number` (satr) va balansi `balance`, standart qiymati 0. Yana ikkita atributni `__init__` ichida yarating: `last4` — raqamning oxirgi 4 ta raqami, `is_blocked` — yangi kartada doim `False`.',
  hint=('Помощь: значение по умолчанию `balance=0` и срез строки `number[-4:]`.', 'Yordam: standart qiymat `balance=0` va satr kesimi `number[-4:]`.'),
  check=CARD_CHECK, starter='', solution=CARD_SOLUTION, output='Ali 5678 0 False\nMadina 2222 50000 False\n'),
 dict(key='pizza', title=('Пиццерия: найди ошибки', 'Pitsaxona: xatolarni toping'),
  ru='Повар написал класс `Pizza`: у пиццы есть название, цена и размер (по умолчанию 30 см). В коде четыре ошибки. Найдите их и напишите исправленный код, чтобы вывод совпал с примером.',
  uz='Oshpaz `Pizza` klassini yozdi: pitsaning nomi, narxi va o‘lchami (standart 30 sm) bor. Kodda to‘rtta xato bor. Ularni toping va natija namunaga mos kelishi uchun tuzatilgan kodni yozing.',
  hint=('Помощь: проверьте двоеточие, порядок параметров, `self.` и `return`.', 'Yordam: ikki nuqta, parametrlar tartibi, `self.` va `return` ni tekshiring.'),
  source=PIZZA_BROKEN, starter='', solution=PIZZA_SOLUTION, output='Margherita 30 65000\nPepperoni 40 80000\n'),
]


def collection_blocks(tasks):
    result = []
    for t in tasks:
        ins = block(t['key'] + '-instructions', 'theory', t['title'][0] + '\n\n' + t['ru'], t['title'][1] + '\n\n' + t['uz'],
                    hint_ru=t['hint'][0], hint_uz=t['hint'][1], output=t['output'])
        result.append(ins)
        if t.get('source'):
            result.append(block(t['key'] + '-source', 'code', 'Код из задания', 'Masala kodi', code=t['source']))
        if t.get('check'):
            result.append(block(t['key'] + '-check', 'code', 'Проверь себя', 'O‘zingizni tekshiring', code=t['check']))
        result.append(block(t['key'] + '-starter', 'code', 'Ваш Python', 'Sizning Python', code=t['starter']))
    return result


from learning.content.oop.homework_steps import apply as _steps  # noqa: E402
HOMEWORK = _steps(1, HOMEWORK)
