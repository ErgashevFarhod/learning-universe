"""OOP lesson 03 revision (2026-11-14): texts, visuals, no @property block, class practice, new homework."""
from .common import lesson
from .lesson43 import LESSON as OLD
from .remaining_tasks import TASKS as PDF_ALL
from .revision_common import P, revise, class_tasks_block, task

TEXTS = {
 'intro': (P([
  'Объекты вместе',
  'Сегодня три шага: **понятная подпись** объекта (`__str__`), объекты **внутри** других объектов (плейлист хранит песни) и **правило** для данных (цена не может быть меньше 1).']), P([
  'Obyektlar birga',
  'Bugun uch qadam: obyektning **tushunarli matni** (`__str__`), boshqa obyektlar **ichidagi** obyektlar (pleylist qo‘shiqlarni saqlaydi) va ma’lumot uchun **qoida** (narx 1 dan kam bo‘lmaydi).'])),
 'str-problem': (P([
  'Почему print(book) пока неудобен',
  'Без `__str__` Python печатает техническую строку: `<__main__.Book object at 0x...>` — имя класса и адрес в памяти.',
  'Адрес меняется при каждом запуске, а названия книги нет. Пример проверяет только начало этой строки.',
  'Нам нужна понятная подпись — сделаем её сами.']), P([
  'Nega print(book) hozircha noqulay',
  '`__str__` bo‘lmasa, Python texnik satrni chiqaradi: `<__main__.Book object at 0x...>` — klass nomi va xotiradagi manzil.',
  'Manzil har ishga tushirishda o‘zgaradi, kitob nomi esa yo‘q. Misol faqat shu satrning boshini tekshiradi.',
  'Bizga tushunarli matn kerak — uni o‘zimiz yasaymiz.']), 0),
 'str': (P([
  '__str__ возвращает строку',
  '`__str__` (текст объекта для человека) — специальный метод. Python сам вызывает его в `print(b)`, `str(b)` и в f-строке.',
  '`return` возвращает текст. Печатает внешний `print`, а не сам метод.',
  '`self.title` и `self.author` берутся у текущей книги — один метод подходит всем книгам.',
  'Переключите схему: без `__str__` и с ним.']), P([
  '__str__ satr qaytaradi',
  '`__str__` (obyektning odam uchun matni) — maxsus metod. Python uni `print(b)`, `str(b)` va f-satrda o‘zi chaqiradi.',
  '`return` matnni qaytaradi. Tashqi `print` chiqaradi, metodning o‘zi emas.',
  '`self.title` va `self.author` joriy kitobdan olinadi — bitta metod barcha kitoblarga mos.',
  'Sxemani almashtiring: `__str__` siz va u bilan.']), 0),
 'str-error': (P([
  'Ошибка: print вместо return',
  '`print` внутри `__str__` выводит название, но метод ничего не возвращает — получается `None`.',
  'Python ждёт строку, получает `None` и выдаёт `TypeError`. Текст на экране ещё не значит, что метод правильный.',
  '**Запомните:** `__str__` всегда делает `return` строки и ничего не печатает.']), P([
  'Xato: return o‘rniga print',
  '`__str__` ichidagi `print` nomni chiqaradi, lekin metod hech narsa qaytarmaydi — `None` hosil bo‘ladi.',
  'Python satr kutadi, `None` oladi va `TypeError` beradi. Ekrandagi matn metod to‘g‘ri ekanini anglatmaydi.',
  '**Yodda tuting:** `__str__` doim satrni `return` qiladi va hech narsa chop etmaydi.']), 0),
 'composition': (P([
  'Объект хранит другие объекты',
  '**Композиция** (объект состоит из других объектов) — плейлист хранит песни, корзина хранит товары, машина имеет двигатель.',
  'У каждого класса своя работа: `Song` знает название и длину песни, `Playlist` управляет списком песен. Поля песни в плейлист не копируем.']), P([
  'Obyekt boshqa obyektlarni saqlaydi',
  '**Kompozitsiya** (obyekt boshqa obyektlardan tashkil topgan) — pleylist qo‘shiqlarni, savat mahsulotlarni saqlaydi, mashinada dvigatel bor.',
  'Har bir klassning o‘z ishi bor: `Song` qo‘shiq nomi va uzunligini biladi, `Playlist` qo‘shiqlar ro‘yxatini boshqaradi. Qo‘shiq maydonlarini pleylistga ko‘chirmaymiz.'])),
 'song': (P([
  'Сначала отдельная песня',
  '`Song` хранит название, исполнителя и длину в секундах.',
  '`//` — целые минуты, `%` — остаток секунд: 215 секунд = 3 минуты 35 секунд.',
  '`{sec:02d}` дописывает ноль спереди: 8 → `08`.',
  'Плейлисту потом хватит `print(song)` — подпись песня делает сама.']), P([
  'Avval alohida qo‘shiq',
  '`Song` nomi, ijrochisi va soniyalardagi uzunligini saqlaydi.',
  '`//` — butun daqiqalar, `%` — qolgan soniyalar: 215 soniya = 3 daqiqa 35 soniya.',
  '`{sec:02d}` oldiga nol qo‘shadi: 8 → `08`.',
  'Keyin pleylistga `print(song)` yetadi — matnni qo‘shiq o‘zi yasaydi.']), 0),
 'playlist': (P([
  'Плейлист хранит объекты Song',
  '`self.songs = []` в `__init__` — у каждого плейлиста свой список.',
  '`add(song)` сохраняет **весь объект** песни, а не только название. Поэтому потом доступны и `seconds`, и `__str__`.',
  '`total_seconds()` складывает `song.seconds` всех песен.',
  '`show()` печатает номер и песню; `enumerate(..., start=1)` даёт номера с 1.']), P([
  'Pleylist Song obyektlarini saqlaydi',
  '`__init__` dagi `self.songs = []` — har bir pleylistning o‘z ro‘yxati.',
  '`add(song)` faqat nomni emas, qo‘shiqning **butun obyektini** saqlaydi. Shuning uchun keyin `seconds` ham, `__str__` ham bor.',
  '`total_seconds()` barcha qo‘shiqlarning `song.seconds` ini qo‘shadi.',
  '`show()` raqam va qo‘shiqni chiqaradi; `enumerate(..., start=1)` raqamlarni 1 dan beradi.']), 0),
 'shared-reference': (P([
  'Одна песня в двух плейлистах',
  'В `study` и `sport` добавлена **одна и та же** песня. Копия не создаётся — оба списка хранят **ссылку** на один объект.',
  'Поэтому после `song.title = "Good morning"` новое название видно в обоих плейлистах.',
  'У `empty` свой список, он остаётся пустым.',
  '**Запомните:** список хранит ссылку на объект, а не копию.']), P([
  'Bitta qo‘shiq ikki pleylistda',
  '`study` va `sport` ga **aynan bitta** qo‘shiq qo‘shilgan. Nusxa yaratilmaydi — ikkala ro‘yxat bitta obyektga **havola** saqlaydi.',
  'Shuning uchun `song.title = "Good morning"` dan keyin yangi nom ikkala pleylistda ko‘rinadi.',
  '`empty` ning o‘z ro‘yxati bor, u bo‘sh qoladi.',
  '**Yodda tuting:** ro‘yxat obyektga havola saqlaydi, nusxa emas.']), 0),
 'trace': (P([
  'Схема ссылок',
  'Следите за одним объектом `song`: плейлисты указывают на него, а не хранят копии.']), P([
  'Havolalar sxemasi',
  'Bitta `song` obyektini kuzating: pleylistlar unga ishora qiladi, nusxa saqlamaydi.'])),
 'has-is': (P([
  '«Имеет» или «является»',
  'Плейлист **имеет** песни, но **не является** песней. Поэтому `Playlist` хранит `Song` в списке.',
  'Собака **является** животным — это наследование, следующий урок.',
  'Корзина **имеет** товары, но не является товаром.',
  'Проверьте себя в схеме: выберите связь для каждой пары.']), P([
  '«Ega» yoki «hisoblanadi»',
  'Pleylist qo‘shiqlarga **ega**, lekin qo‘shiq **hisoblanmaydi**. Shuning uchun `Playlist` `Song` ni ro‘yxatda saqlaydi.',
  'It hayvon **hisoblanadi** — bu vorislik, keyingi dars.',
  'Savat mahsulotlarga **ega**, lekin mahsulot hisoblanmaydi.',
  'Sxemada o‘zingizni tekshiring: har bir juftlik uchun bog‘lanishni tanlang.'])),
 'rows': (P([
  'Товар и количество в одной строке',
  '**Кортеж** `(book, 2)` хранит вместе ссылку на товар и количество.',
  '`for product, quantity in items` раскладывает каждую пару на две переменные.',
  '`product.price * quantity` — стоимость строки. Так будет считать корзина в уроке 05.']), P([
  'Mahsulot va miqdor bitta qatorda',
  '**Kortej** `(book, 2)` mahsulotga havola va miqdorni birga saqlaydi.',
  '`for product, quantity in items` har bir juftni ikki o‘zgaruvchiga ajratadi.',
  '`product.price * quantity` — qator narxi. 05-darsda savat shunday hisoblaydi.']), 0),
 'encapsulation': (P([
  'Инкапсуляция: данные и правила рядом',
  '**Инкапсуляция** (данные и правила работы с ними — в одном классе). Как банкомат: деньги внутри, а снаружи только кнопки «пополнить» и «снять», и каждая кнопка проверяет действие.',
  'Само слово `class` ничего не защищает: цену можно записать напрямую. Поэтому договоримся менять цену **методом с проверкой** — `set_price`.']), P([
  'Inkapsulyatsiya: ma’lumot va qoidalar yonma-yon',
  '**Inkapsulyatsiya** (ma’lumot va u bilan ishlash qoidalari — bitta klassda). Bankomat kabi: pul ichkarida, tashqarida faqat «to‘ldirish» va «yechish» tugmalari, har bir tugma amalni tekshiradi.',
  '`class` so‘zining o‘zi hech narsani himoya qilmaydi: narxni to‘g‘ridan-to‘g‘ri yozish mumkin. Shuning uchun narxni **tekshiruvli metod** — `set_price` bilan o‘zgartirishga kelishamiz.'])),
 'set-price': (P([
  'Метод с проверкой цены',
  '`__init__` вызывает `self.set_price(price)` — и первая цена, и все изменения проходят одну проверку.',
  'Если `price <= 0`, `raise ValueError(...)` останавливает метод **до** записи — старая цена остаётся.',
  'Иначе `self.price = price`.',
  '**Запомните:** сначала проверка, потом запись.',
  'В схеме попробуйте разные цены.']), P([
  'Narxni tekshiruvchi metod',
  '`__init__` `self.set_price(price)` ni chaqiradi — birinchi narx ham, barcha o‘zgarishlar ham bitta tekshiruvdan o‘tadi.',
  '`price <= 0` bo‘lsa, `raise ValueError(...)` metodni yozishdan **oldin** to‘xtatadi — eski narx qoladi.',
  'Aks holda `self.price = price`.',
  '**Yodda tuting:** avval tekshiruv, keyin yozish.',
  'Sxemada turli narxlarni sinab ko‘ring.']), 0),
 'summary': (P([
  'Итог урока',
  '`__str__` даёт понятную подпись. Композиция: объект хранит другие объекты (ссылки, не копии). Инкапсуляция: правило проверки лежит рядом с данными.',
  'Дальше — вкладка «Практика»: пять коротких проверок и задачи для работы в классе.']), P([
  'Dars yakuni',
  '`__str__` tushunarli matn beradi. Kompozitsiya: obyekt boshqa obyektlarni saqlaydi (nusxa emas, havola). Inkapsulyatsiya: tekshiruv qoidasi ma’lumot yonida.',
  'Keyin — «Mashq» bo‘limi: beshta qisqa tekshiruv va darsda ishlash uchun masalalar.'])),
}
VISUALS = {'str': 'str-toggle', 'has-is': 'has-is', 'set-price': 'price-guard'}

PRACTICE_SLUG = 'oop-practice-03'
CLASS_TASKS = class_tasks_block(PRACTICE_SLUG,
 ['1. **Подпись книги** — `__str__`.', '2. **Школьный класс** — список учеников внутри класса `Classroom`.', '3. **Каталог** — проверка цены и сумма товаров.'],
 ['1. **Kitob matni** — `__str__`.', '2. **Maktab sinfi** — `Classroom` ichidagi o‘quvchilar ro‘yxati.', '3. **Katalog** — narx tekshiruvi va mahsulotlar summasi.'])

LESSON = lesson(43, 'oop-encapsulation-composition', 'Объекты вместе: __str__, композиция и правила', 'Obyektlar birga: __str__, kompozitsiya va qoidalar',
 '__str__, объекты внутри объектов, ссылки и проверка цены методом.',
 '__str__, obyekt ichidagi obyektlar, havolalar va narxni metod bilan tekshirish.',
 'Уроки 01–02: атрибуты, методы, self, return. Списки, кортежи, циклы, исключения.',
 '01–02-darslar: atribut, metod, self, return. Ro‘yxat, kortej, sikl, istisnolar.',
 'Писать __str__; хранить объекты в другом объекте; понимать ссылки; проверять цену методом.',
 '__str__ yozish; obyektlarni boshqa obyektda saqlash; havolani tushunish; narxni metod bilan tekshirish.',
 revise(OLD['blocks'], TEXTS, drop=('property',), visuals=VISUALS, extra=[CLASS_TASKS]))

_by = {t['key']: t for t in PDF_ALL[43]}
def _sol(k): return _by[k]['solution'] + '\n\n' + _by[k]['check']
PRACTICE_TITLE = ('43 урок — практика в классе', '43-dars — sinfdagi mashq')
PRACTICE_SUMMARY = ('Три задачи для работы на уроке: книга, школьный класс, каталог.', 'Darsda ishlash uchun uchta masala: kitob, maktab sinfi, katalog.')
PRACTICE = [
 task('book', ('Подпись книги', 'Kitob matni'),
  'Создайте класс `Book(title, author, year)`. `__str__` возвращает строку вида `«Название», Автор (Год)`. Внутри `__str__` ничего не печатайте.',
  '`Book(title, author, year)` klassini yarating. `__str__` `«Nom», Muallif (Yil)` ko‘rinishidagi satrni qaytaradi. `__str__` ichida hech narsa chop etmang.',
  _by['book']['check'], _sol('book'), _by['book']['output'],
  hint=('Помощь: `__init__` сохраняет три атрибута, `__str__` возвращает f-строку. Кавычки «» — часть текста.', 'Yordam: `__init__` uchta atributni saqlaydi, `__str__` f-satr qaytaradi. «» qavslari matnning qismi.'), starter=_by['book']['starter']),
 task('classroom', ('Школьный класс', 'Maktab sinfi'),
  'Создайте `Student(name, score)` с `__str__` вида `Имя: Балл`. `Classroom(name)` хранит свой список `students`. Методы: `add(student)` добавляет ученика, `average()` возвращает средний балл (для пустого класса 0), `names()` возвращает список имён.',
  '`Student(name, score)` ni `Ism: Ball` ko‘rinishidagi `__str__` bilan yarating. `Classroom(name)` o‘z `students` ro‘yxatini saqlaydi. Metodlar: `add(student)` o‘quvchi qo‘shadi, `average()` o‘rtacha ballni (bo‘sh sinfda 0), `names()` ismlar ro‘yxatini qaytaradi.',
  _by['classroom']['check'], _sol('classroom'), _by['classroom']['output']),
 task('catalog', ('Товары в каталоге', 'Katalogdagi mahsulotlar'),
  'Создайте `Product(name, price)` с методом `set_price(price)`: если цена 0 или меньше — `ValueError`, цена не меняется. `__init__` тоже использует `set_price`. `__str__` — `Название — Цена UZS`. `Catalog` хранит свой список `products`, `add(product)` добавляет товар, `total_price()` возвращает сумму цен (для пустого 0).',
  '`Product(name, price)` ni `set_price(price)` metodi bilan yarating: narx 0 yoki kam bo‘lsa — `ValueError`, narx o‘zgarmaydi. `__init__` ham `set_price` dan foydalanadi. `__str__` — `Nom — Narx UZS`. `Catalog` o‘z `products` ro‘yxatini saqlaydi, `add(product)` mahsulot qo‘shadi, `total_price()` narxlar summasini qaytaradi (bo‘shda 0).',
  _by['catalog']['check'], _sol('catalog'), _by['catalog']['output']),
]

HOMEWORK_SLUG = 'oop-lesson-43-tasks'
HOMEWORK_TITLE = ('43 урок — задачи', '43-dars — masalalar')
HOMEWORK_SUMMARY = ('Домашние задачи: телефонная книга, заказ в кафе, термостат.', 'Uy vazifalari: telefon kitobi, kafedagi buyurtma, termostat.')
PHONEBOOK_CHECK = '''book = PhoneBook()
book.add(Contact("Ali", "+998901112233"))
book.add(Contact("Madina", "+998935556677"))
book.show()
print(book.find("Madina"))
print(book.find("Timur"))
print(len(PhoneBook().contacts))'''
PHONEBOOK = '''class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"{self.name}: {self.phone}"


class PhoneBook:
    def __init__(self):
        self.contacts = []

    def add(self, contact):
        self.contacts.append(contact)

    def find(self, name):
        for contact in self.contacts:
            if contact.name == name:
                return contact
        return None

    def show(self):
        for i, contact in enumerate(self.contacts, start=1):
            print(f"{i}. {contact}")

''' + PHONEBOOK_CHECK
ORDER_CHECK = '''plov = Dish("Plov", 35000)
tea = Dish("Tea", 5000)
order = Order(7)
print(order.total())
order.add(plov, 2)
order.add(tea)
print(plov)
print(order.total())
plov.price = 40000
print(order.total())'''
ORDER = '''class Dish:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} — {self.price} UZS"


class Order:
    def __init__(self, table):
        self.table = table
        self.items = []

    def add(self, dish, quantity=1):
        self.items.append((dish, quantity))

    def total(self):
        result = 0
        for dish, quantity in self.items:
            result += dish.price * quantity
        return result

''' + ORDER_CHECK
THERMO_CHECK = '''t = Thermostat("Kitchen", 22)
print(t)
t.set_temp(25)
print(t)
try:
    t.set_temp(40)
except ValueError:
    print("ValueError")
print(t)'''
THERMO = '''class Thermostat:
    def __init__(self, room, temp):
        self.room = room
        self.set_temp(temp)

    def set_temp(self, temp):
        if temp < 16 or temp > 30:
            raise ValueError("Bad temperature")
        self.temp = temp

    def __str__(self):
        return f"{self.room}: {self.temp} C"

''' + THERMO_CHECK
HOMEWORK = [
 task('phonebook', ('Телефонная книга', 'Telefon kitobi'),
  'Создайте `Contact(name, phone)` с `__str__` вида `Ali: +998901112233`. Создайте `PhoneBook` со своим списком `contacts`. Методы: `add(contact)` — добавить, `find(name)` — вернуть контакт с таким именем или `None`, `show()` — напечатать все контакты с номерами 1, 2, 3…',
  '`Contact(name, phone)` ni `Ali: +998901112233` ko‘rinishidagi `__str__` bilan yarating. O‘z `contacts` ro‘yxatiga ega `PhoneBook` ni yarating. Metodlar: `add(contact)` — qo‘shish, `find(name)` — shu ismli kontaktni yoki `None` ni qaytarish, `show()` — barcha kontaktlarni 1, 2, 3… raqamlari bilan chiqarish.',
  PHONEBOOK_CHECK, PHONEBOOK, '1. Ali: +998901112233\n2. Madina: +998935556677\nMadina: +998935556677\nNone\n0\n',
  hint=('Помощь: `__str__`, свой список в `__init__`, цикл с `return` внутри `find`, `enumerate(..., start=1)`.', 'Yordam: `__str__`, `__init__` da o‘z ro‘yxati, `find` ichida `return` li sikl, `enumerate(..., start=1)`.')),
 task('order', ('Заказ в кафе', 'Kafedagi buyurtma'),
  'Создайте `Dish(name, price)` с `__str__` вида `Plov — 35000 UZS`. `Order(table)` хранит свой список строк `(блюдо, количество)`. `add(dish, quantity=1)` добавляет строку, `total()` возвращает сумму `цена × количество` (пустой заказ — 0). Если цена блюда изменилась, `total()` должен посчитать уже новую цену.',
  '`Dish(name, price)` ni `Plov — 35000 UZS` ko‘rinishidagi `__str__` bilan yarating. `Order(table)` `(taom, miqdor)` qatorlarining o‘z ro‘yxatini saqlaydi. `add(dish, quantity=1)` qator qo‘shadi, `total()` `narx × miqdor` summasini qaytaradi (bo‘sh buyurtma — 0). Taom narxi o‘zgarsa, `total()` yangi narxni hisoblashi kerak.',
  ORDER_CHECK, ORDER, '0\nPlov — 35000 UZS\n75000\n85000\n',
  hint=('Помощь: кортеж `(dish, quantity)`, распаковка `for dish, quantity in self.items`.', 'Yordam: `(dish, quantity)` korteji, `for dish, quantity in self.items` ajratish.')),
 task('thermostat', ('Термостат', 'Termostat'),
  'Создайте `Thermostat(room, temp)`. Температура меняется только методом `set_temp(temp)`: если она меньше 16 или больше 30 — `ValueError`, и старая температура остаётся. `__init__` тоже использует `set_temp`. `__str__` возвращает `Kitchen: 22 C`.',
  '`Thermostat(room, temp)` ni yarating. Harorat faqat `set_temp(temp)` metodi bilan o‘zgaradi: 16 dan kam yoki 30 dan ko‘p bo‘lsa — `ValueError`, eski harorat qoladi. `__init__` ham `set_temp` dan foydalanadi. `__str__` `Kitchen: 22 C` ni qaytaradi.',
  THERMO_CHECK, THERMO, 'Kitchen: 22 C\nKitchen: 25 C\nValueError\nKitchen: 25 C\n',
  hint=('Помощь: сначала проверка и `raise ValueError(...)`, потом `self.temp = temp`.', 'Yordam: avval tekshiruv va `raise ValueError(...)`, keyin `self.temp = temp`.')),
]


from learning.content.oop.homework_steps import apply as _steps  # noqa: E402
HOMEWORK = _steps(3, HOMEWORK)
