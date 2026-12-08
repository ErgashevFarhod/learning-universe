"""OOP lesson 04 revision (2026-11-14): texts, visuals, class practice, new homework."""
from .common import lesson
from .lesson44 import LESSON as OLD
from .remaining_tasks import TASKS as PDF_ALL
from .revision_common import P, revise, class_tasks_block, task

TEXTS = {
 'intro': (P([
  'Наследование и полиморфизм',
  'В уроке 03 плейлист **имел** песни — это композиция. Сегодня другая связь: собака **является** животным.',
  '**Наследование** (новый класс получает всё от родителя) — общее пишем один раз в родителе, отличия — в наследниках.',
  '**Полиморфизм** (одна команда — разный результат) — один и тот же вызов `speak()` у собаки и кошки работает по-разному.']), P([
  'Vorislik va polimorfizm',
  '03-darsda pleylist qo‘shiqlarga **ega edi** — bu kompozitsiya. Bugun boshqa bog‘lanish: it hayvon **hisoblanadi**.',
  '**Vorislik** (yangi klass ota-klassdan hammasini oladi) — umumiyni ota-klassda bir marta yozamiz, farqlarni — vorislarda.',
  '**Polimorfizm** (bitta buyruq — turli natija) — bitta `speak()` chaqiruvi it va mushukda turlicha ishlaydi.'])),
 'duplication': (P([
  'Зачем общий родитель',
  'У собаки и кошки есть имя, возраст и сон. Если копировать `__init__` и `sleep` в каждый класс, любую правку придётся повторять дважды.',
  '`Animal` хранит **общее**: `name`, `age`, `sleep()`. Особенности собаки и кошки добавим в наследниках.']), P([
  'Umumiy ota-klass nega kerak',
  'It va mushukda ism, yosh va uxlash bor. `__init__` va `sleep` ni har bir klassga ko‘chirsak, har bir tuzatishni ikki marta qilishga to‘g‘ri keladi.',
  '`Animal` **umumiyni** saqlaydi: `name`, `age`, `sleep()`. It va mushukning o‘ziga xosligini vorislarda qo‘shamiz.']), 0),
 'inherit': (P([
  'Dog(Animal): берём общее',
  '`class Dog(Animal):` — в скобках **родитель**. `Dog` получает все его методы.',
  'У `Dog` нет своего `__init__`, поэтому работает `Animal.__init__`: `name` и `age` записываются в `rex`.',
  '`rex.sleep()` — метод родителя, `rex.bark()` — свой метод собаки.',
  '`Cat` получает `sleep`, но не `bark`: наследники берут у родителя, а не друг у друга.']), P([
  'Dog(Animal): umumiyni olamiz',
  '`class Dog(Animal):` — qavsda **ota-klass**. `Dog` uning barcha metodlarini oladi.',
  '`Dog` da o‘z `__init__` i yo‘q, shuning uchun `Animal.__init__` ishlaydi: `name` va `age` `rex` ga yoziladi.',
  '`rex.sleep()` — ota-klass metodi, `rex.bark()` — itning o‘z metodi.',
  '`Cat` `sleep` ni oladi, lekin `bark` ni emas: vorislar ota-klassdan oladi, bir-biridan emas.']), 0),
 'sibling-error': (P([
  'Наследники не делятся методами',
  '`murka.sleep()` работает — метод есть у родителя `Animal`.',
  '`murka.bark()` — Python ищет `bark` в `Cat`, потом в `Animal`, не находит → `AttributeError`.',
  'В схеме выберите объект и метод — увидите, где Python его ищет.']), P([
  'Vorislar metodlarini bo‘lishmaydi',
  '`murka.sleep()` ishlaydi — metod ota-klass `Animal` da bor.',
  '`murka.bark()` — Python `bark` ni avval `Cat` da, keyin `Animal` da qidiradi, topmaydi → `AttributeError`.',
  'Sxemada obyekt va metodni tanlang — Python uni qayerdan qidirishini ko‘rasiz.']), 0),
 'override': (P([
  'Переопределение: своя версия метода',
  '**Переопределение** (наследник пишет метод с тем же именем) — `Dog` пишет свой `sleep`, и для собаки работает он.',
  '`Cat` свой `sleep` не пишет — работает версия `Animal`.',
  'Вызов один и тот же — `.sleep()`, а результат зависит от объекта. Это и есть начало полиморфизма.']), P([
  'Qayta yozish: metodning o‘z versiyasi',
  '**Qayta yozish** (voris xuddi shu nomli metodni yozadi) — `Dog` o‘z `sleep` ini yozadi va it uchun u ishlaydi.',
  '`Cat` o‘z `sleep` ini yozmaydi — `Animal` versiyasi ishlaydi.',
  'Chaqiruv bir xil — `.sleep()`, natija esa obyektga bog‘liq. Bu polimorfizmning boshlanishi.']), 0),
 'init-error': (P([
  'Свой __init__ не вызывает родительский сам',
  '`Dog.__init__` записывает только `breed`. Раз у `Dog` есть свой `__init__`, `Animal.__init__` **не запускается**.',
  'Имя и возраст пришли в параметры, но их никто не сохранил: `d.name` → `AttributeError`.',
  'Нужно явно позвать родителя — `super()`.']), P([
  'O‘z __init__ i ota-klassnikini o‘zi chaqirmaydi',
  '`Dog.__init__` faqat `breed` ni yozadi. `Dog` da o‘z `__init__` i borligi uchun `Animal.__init__` **ishga tushmaydi**.',
  'Ism va yosh parametrlarga keldi, lekin ularni hech kim saqlamadi: `d.name` → `AttributeError`.',
  'Ota-klassni aniq chaqirish kerak — `super()`.']), 0),
 'super-init': (P([
  'super().__init__: родитель + своё',
  '`super().__init__(name, age)` — вызвать `__init__` **родителя**. Он записывает `name` и `age`. `self` в скобках писать не нужно.',
  'Потом `Dog` дописывает своё: `self.breed = breed`.',
  'Всё это — **один** объект `d`. `super()` не создаёт второе животное.',
  '**Запомните:** свой `__init__` в наследнике → первой строкой `super().__init__(...)`.',
  'Пройдите схему по шагам.']), P([
  'super().__init__: ota-klass + o‘ziniki',
  '`super().__init__(name, age)` — **ota-klass** `__init__` ini chaqirish. U `name` va `age` ni yozadi. Qavsga `self` yozish shart emas.',
  'Keyin `Dog` o‘zinikini qo‘shadi: `self.breed = breed`.',
  'Bularning hammasi — **bitta** `d` obyekti. `super()` ikkinchi hayvon yaratmaydi.',
  '**Yodda tuting:** vorisda o‘z `__init__` i bo‘lsa → birinchi qatorda `super().__init__(...)`.',
  'Sxemani qadamma-qadam o‘ting.']), 0),
 'super-method': (P([
  'super() в обычном методе',
  '`Animal.info()` делает общую подпись `Name: Rex`.',
  '`Dog.info()` берёт её через `super().info()` и добавляет породу.',
  'Общую часть не копируем: изменится подпись у родителя — изменится и у собаки.']), P([
  'Oddiy metodda super()',
  '`Animal.info()` umumiy `Name: Rex` matnini yasaydi.',
  '`Dog.info()` uni `super().info()` orqali olib, zotni qo‘shadi.',
  'Umumiy qismni ko‘chirmaymiz: ota-klassda matn o‘zgarsa — itda ham o‘zgaradi.']), 0),
 'isinstance': (P([
  'Проверяем связь классов',
  '`isinstance(rex, Dog)` — `True`: `rex` — собака. `isinstance(rex, Animal)` — тоже `True`: собака является животным.',
  '`issubclass(Dog, Animal)` — проверка классов: `Dog` — наследник `Animal`. Наоборот — `False`.']), P([
  'Klasslar bog‘lanishini tekshiramiz',
  '`isinstance(rex, Dog)` — `True`: `rex` — it. `isinstance(rex, Animal)` — ham `True`: it hayvon hisoblanadi.',
  '`issubclass(Dog, Animal)` — klasslarni tekshirish: `Dog` — `Animal` vorisi. Teskarisi — `False`.']), 0),
 'polymorphism': (P([
  'Полиморфизм: одна команда — разное действие',
  'Аналогия: кнопка Play запускает музыку, фильм или игру. Кнопка одна, а действие зависит от устройства.',
  'В коде так же: мы вызываем один метод, а каждый объект выполняет его по-своему. Проверять тип каждого объекта через `if` не нужно.']), P([
  'Polimorfizm: bitta buyruq — turli amal',
  'O‘xshatish: Play tugmasi musiqa, film yoki o‘yinni ishga tushiradi. Tugma bitta, amal esa qurilmaga bog‘liq.',
  'Kodda ham shunday: bitta metodni chaqiramiz, har bir obyekt uni o‘zicha bajaradi. Har bir obyekt turini `if` bilan tekshirish shart emas.'])),
 'voices': (P([
  'Цикл не спрашивает: собака или кошка?',
  'В списке разные объекты, у всех есть `speak()`.',
  '`Dog` и `Cat` переопределили `speak`, `Fish` — нет, поэтому получает `"..."` от `Animal`.',
  'В цикле один вызов `animal.speak()` — без `if` по типам.']), P([
  'Sikl so‘ramaydi: itmi yoki mushukmi?',
  'Ro‘yxatda turli obyektlar, hammasida `speak()` bor.',
  '`Dog` va `Cat` `speak` ni qayta yozgan, `Fish` — yo‘q, shuning uchun `Animal` dan `"..."` ni oladi.',
  'Siklda bitta `animal.speak()` chaqiruvi — turlar bo‘yicha `if` siz.']), 0),
 'extend': (P([
  'Добавили корову — цикл прежний',
  'Новый класс `Cow` со своим `speak()` — и он сразу работает в том же цикле.',
  'Код цикла не меняли: новое поведение лежит в новом классе.',
  'В схеме добавьте корову и посмотрите на цикл.']), P([
  'Sigir qo‘shdik — sikl o‘sha',
  'O‘z `speak()` i bor yangi `Cow` klassi — va u darhol o‘sha siklda ishlaydi.',
  'Sikl kodini o‘zgartirmadik: yangi xatti-harakat yangi klassda.',
  'Sxemada sigir qo‘shing va siklga qarang.']), 0),
 'product-parent': (P([
  'То же для товаров',
  '`Product` — знакомые `name`, `set_price` и `__str__` из урока 03.',
  'Новый метод `delivery_cost()` возвращает 0 — доставка по умолчанию.',
  'Цены — целые сумы больше нуля.']), P([
  'Mahsulotlar uchun ham shunday',
  '`Product` — 03-darsdan tanish `name`, `set_price` va `__str__`.',
  'Yangi `delivery_cost()` metodi 0 qaytaradi — standart yetkazish.',
  'Narxlar — noldan katta butun so‘mlar.']), 0),
 'product-types': (P([
  'Два вида товара: доставка разная',
  '`PhysicalProduct` через `super().__init__` сохраняет имя и цену, потом свой вес. Доставка — 5000.',
  '`DigitalProduct` (курс, файл) — доставка 0.',
  'Цикл одинаково вызывает `delivery_cost()` у обоих — как `speak()` у животных.',
  'В магазине доставка берётся один раз за строку корзины.']), P([
  'Ikki xil mahsulot: yetkazish har xil',
  '`PhysicalProduct` `super().__init__` orqali nom va narxni, keyin o‘z vaznini saqlaydi. Yetkazish — 5000.',
  '`DigitalProduct` (kurs, fayl) — yetkazish 0.',
  'Sikl ikkalasida ham bir xil `delivery_cost()` ni chaqiradi — hayvonlardagi `speak()` kabi.',
  'Do‘konda yetkazish savatning har bir qatori uchun bir marta olinadi.']), 0),
 'trace': (P([
  'Один вызов, две реализации',
  'Оба товара берут имя и цену из `Product`, но `delivery_cost()` у каждого свой.']), P([
  'Bitta chaqiruv, ikki xil bajarilish',
  'Ikkala mahsulot nom va narxni `Product` dan oladi, lekin `delivery_cost()` har birida o‘ziniki.'])),
 'abstraction': (P([
  'Абстракция: видим только нужное',
  '**Абстракция** (пользуемся главным, не думая о деталях). Корзине нужны только `price` и `delivery_cost()` товара. Как считается доставка внутри — ей неважно.',
  'Наследование и композиция работают вместе: физический товар **является** `Product`, корзина **имеет** товары.']), P([
  'Abstraksiya: faqat keraklisini ko‘ramiz',
  '**Abstraksiya** (tafsilotlarni o‘ylamay, asosiysidan foydalanamiz). Savatga mahsulotning faqat `price` va `delivery_cost()` i kerak. Yetkazish ichkarida qanday hisoblanishi unga muhim emas.',
  'Vorislik va kompozitsiya birga ishlaydi: jismoniy mahsulot `Product` **hisoblanadi**, savat mahsulotlarga **ega**.'])),
 'summary': (P([
  'Итог урока',
  'Наследник берёт общее у родителя, `super()` дополняет его, переопределение даёт свою версию метода, а один цикл работает со всеми видами объектов.',
  'Дальше — вкладка «Практика»: пять коротких проверок и задачи для работы в классе. В уроке 05 соберём из этого магазин.']), P([
  'Dars yakuni',
  'Voris umumiyni ota-klassdan oladi, `super()` uni to‘ldiradi, qayta yozish metodning o‘z versiyasini beradi, bitta sikl esa barcha turdagi obyektlar bilan ishlaydi.',
  'Keyin — «Mashq» bo‘limi: beshta qisqa tekshiruv va darsda ishlash uchun masalalar. 05-darsda bulardan do‘kon yig‘amiz.'])),
}
VISUALS = {'sibling-error': 'method-lookup', 'super-init': 'super-steps', 'extend': 'poly-loop'}

PRACTICE_SLUG = 'oop-practice-04'
CLASS_TASKS = class_tasks_block(PRACTICE_SLUG,
 ['1. **Собака дополняет животное** — `super().__init__` и `super().info()`.', '2. **Площади фигур** — один `area()` у разных фигур.', '3. **Два вида товара** — разная доставка.'],
 ['1. **It hayvonni to‘ldiradi** — `super().__init__` va `super().info()`.', '2. **Shakllar yuzasi** — turli shakllarda bitta `area()`.', '3. **Ikki xil mahsulot** — har xil yetkazish.'])

LESSON = lesson(44, 'oop-inheritance', 'Наследование и полиморфизм', 'Vorislik va polimorfizm',
 'Общий родитель, super(), переопределение и один вызов для разных объектов; два вида товаров.',
 'Umumiy ota-klass, super(), qayta yozish va turli obyektlar uchun bitta chaqiruv; ikki xil mahsulot.',
 'Уроки 01–03: методы, __str__, композиция, проверка цены. Условия и циклы.', '01–03-darslar: metod, __str__, kompozitsiya, narx tekshiruvi. Shart va sikllar.',
 OLD['ru']['objectives'], OLD['uz']['objectives'],
 revise(OLD['blocks'], TEXTS, visuals=VISUALS, extra=[CLASS_TASKS]))

_by = {t['key']: t for t in PDF_ALL[44]}
def _sol(k): return _by[k]['solution'] + '\n\n' + _by[k]['check']
PRACTICE_TITLE = ('44 урок — практика в классе', '44-dars — sinfdagi mashq')
PRACTICE_SUMMARY = ('Три задачи для работы на уроке: собака, фигуры, два вида товара.', 'Darsda ishlash uchun uchta masala: it, shakllar, ikki xil mahsulot.')
PRACTICE = [
 task('dog', ('Собака дополняет животное', 'It hayvonni to‘ldiradi'),
  'Создайте `Animal(name, age)` с методом `info()`, который возвращает `Имя, Возраст`. `Dog(Animal)` получает ещё `breed`: в `__init__` вызовите `super().__init__(name, age)`, потом сохраните `breed`. Переопределите `info()`: возьмите `super().info()` и добавьте `, Порода`.',
  '`info()` metodi `Ism, Yosh` ni qaytaradigan `Animal(name, age)` ni yarating. `Dog(Animal)` yana `breed` oladi: `__init__` da `super().__init__(name, age)` ni chaqiring, keyin `breed` ni saqlang. `info()` ni qayta yozing: `super().info()` ni olib, `, Zot` ni qo‘shing.',
  _by['dog']['check'], _sol('dog'), _by['dog']['output'],
  hint=('Помощь: в `super().__init__(name, age)` `self` не пишут. В `info` нужен `return`.', 'Yordam: `super().__init__(name, age)` da `self` yozilmaydi. `info` da `return` kerak.'), starter=_by['dog']['starter']),
 task('shapes', ('Площади фигур одним вызовом', 'Shakllar yuzasi bitta chaqiruvda'),
  '`Shape.area()` возвращает 0. `Rectangle(Shape)` получает `width` и `height`, его `area()` — произведение. `Square(Rectangle)` получает `side` и вызывает `super().__init__(side, side)`. Посчитайте сумму площадей списка фигур циклом, без `if` по типам.',
  '`Shape.area()` 0 qaytaradi. `Rectangle(Shape)` `width` va `height` oladi, uning `area()` i — ko‘paytma. `Square(Rectangle)` `side` oladi va `super().__init__(side, side)` ni chaqiradi. Shakllar ro‘yxati yuzalari yig‘indisini turlar bo‘yicha `if` siz, sikl bilan hisoblang.',
  _by['shapes']['check'], _sol('shapes'), _by['shapes']['output']),
 task('delivery', ('Два вида товара', 'Ikki xil mahsulot'),
  '`Product(name, price)`: проверка цены в `set_price`, `__str__` вида `Название — Цена UZS`, `delivery_cost()` возвращает 0. `PhysicalProduct(Product)` получает ещё `weight_kg` (через `super`), доставка 5000. `DigitalProduct(Product)` — доставка 0. Циклом выведите подпись и доставку каждого товара.',
  '`Product(name, price)`: `set_price` da narx tekshiruvi, `Nom — Narx UZS` ko‘rinishidagi `__str__`, `delivery_cost()` 0 qaytaradi. `PhysicalProduct(Product)` yana `weight_kg` oladi (`super` orqali), yetkazish 5000. `DigitalProduct(Product)` — yetkazish 0. Har bir mahsulot matni va yetkazishini sikl bilan chiqaring.',
  _by['delivery']['check'], _sol('delivery'), _by['delivery']['output']),
]

HOMEWORK_SLUG = 'oop-lesson-44-tasks'
HOMEWORK_TITLE = ('44 урок — задачи', '44-dars — masalalar')
HOMEWORK_SUMMARY = ('Домашние задачи: сотрудники и премии, уведомления, животные с ошибками.', 'Uy vazifalari: xodimlar va mukofotlar, bildirishnomalar, xatoli hayvonlar.')
STAFF_CHECK = '''staff = [Employee("Ali", 5000000), Manager("Madina", 8000000, 5), Developer("Timur", 7000000)]
total = 0
for person in staff:
    print(person.info(), "| bonus:", person.bonus())
    total += person.salary + person.bonus()
print(total)'''
STAFF = '''class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def bonus(self):
        return 0

    def info(self):
        return f"{self.name}: {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def bonus(self):
        return self.salary * 20 // 100

    def info(self):
        return super().info() + f", team: {self.team_size}"


class Developer(Employee):
    def bonus(self):
        return 1000000

''' + STAFF_CHECK
NOTIFY_CHECK = '''messages = [Notification("Hello"), SMS("Lesson at 14:00"), Email("New task", "ali@mail.uz")]
for message in messages:
    print(message.send())'''
NOTIFY = '''class Notification:
    def __init__(self, text):
        self.text = text

    def send(self):
        return f"Message: {self.text}"


class SMS(Notification):
    def send(self):
        return f"SMS: {self.text}"


class Email(Notification):
    def __init__(self, text, address):
        super().__init__(text)
        self.address = address

    def send(self):
        return f"Email to {self.address}: {self.text}"

''' + NOTIFY_CHECK
ZOO_BROKEN = '''class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


class Dog(Animal):
    def __init__(self, name, breed):
        self.breed = breed

    def speak():
        return "Woof!"


class Cat:
    def speak(self):
        return "Meow!"

animals = [Dog("Rex", "shepherd"), Cat("Mia")]
for animal in animals:
    print(animal.name, animal.speak())'''
ZOO = '''class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def speak(self):
        return "Woof!"


class Cat(Animal):
    def speak(self):
        return "Meow!"

animals = [Dog("Rex", "shepherd"), Cat("Mia")]
for animal in animals:
    print(animal.name, animal.speak())'''
HOMEWORK = [
 task('staff', ('Сотрудники и премии', 'Xodimlar va mukofotlar'),
  'Создайте `Employee(name, salary)`: `bonus()` возвращает 0, `info()` — `Имя: Зарплата`. `Manager(Employee)` получает ещё `team_size` (через `super`), его премия — 20% зарплаты, а `info()` дописывает `, team: N` через `super().info()`. `Developer(Employee)` получает премию 1000000. Посчитайте в цикле, сколько компания платит всем вместе (зарплата + премия).',
  '`Employee(name, salary)` ni yarating: `bonus()` 0 qaytaradi, `info()` — `Ism: Maosh`. `Manager(Employee)` yana `team_size` oladi (`super` orqali), uning mukofoti — maoshning 20%, `info()` esa `super().info()` orqali `, team: N` ni qo‘shadi. `Developer(Employee)` 1000000 mukofot oladi. Kompaniya hammaga birga qancha to‘lashini (maosh + mukofot) siklda hisoblang.',
  STAFF_CHECK, STAFF, 'Ali: 5000000 | bonus: 0\nMadina: 8000000, team: 5 | bonus: 1600000\nTimur: 7000000 | bonus: 1000000\n22600000\n',
  hint=('Помощь: `super().__init__`, переопределение `bonus()` и `info()`, 20% — это `salary * 20 // 100`.', 'Yordam: `super().__init__`, `bonus()` va `info()` ni qayta yozish, 20% — bu `salary * 20 // 100`.')),
 task('notify', ('Уведомления', 'Bildirishnomalar'),
  'Создайте `Notification(text)` с методом `send()`, который возвращает `Message: текст`. `SMS(Notification)` возвращает `SMS: текст`. `Email(Notification)` получает ещё `address` (через `super`) и возвращает `Email to адрес: текст`. Отправьте список уведомлений одним циклом.',
  '`send()` metodi `Message: matn` ni qaytaradigan `Notification(text)` ni yarating. `SMS(Notification)` `SMS: matn` ni qaytaradi. `Email(Notification)` yana `address` oladi (`super` orqali) va `Email to manzil: matn` ni qaytaradi. Bildirishnomalar ro‘yxatini bitta sikl bilan yuboring.',
  NOTIFY_CHECK, NOTIFY, 'Message: Hello\nSMS: Lesson at 14:00\nEmail to ali@mail.uz: New task\n',
  hint=('Помощь: наследование, переопределение `send()`, `super().__init__(text)` в `Email`.', 'Yordam: vorislik, `send()` ni qayta yozish, `Email` da `super().__init__(text)`.')),
 task('zoo', ('Зоопарк: найди ошибки', 'Hayvonot bog‘i: xatolarni toping'),
  'В коде три ошибки, связанные с наследованием. Найдите их и исправьте, чтобы программа напечатала `Rex Woof!` и `Mia Meow!`.',
  'Kodda vorislik bilan bog‘liq uchta xato bor. Ularni toping va dastur `Rex Woof!` va `Mia Meow!` ni chiqarishi uchun tuzating.',
  '', ZOO, 'Rex Woof!\nMia Meow!\n', source=ZOO_BROKEN,
  hint=('Помощь: проверьте `super().__init__`, `self` в методах и родителя у `Cat`.', 'Yordam: `super().__init__`, metodlardagi `self` va `Cat` ning ota-klassini tekshiring.')),
]


from learning.content.oop.homework_steps import apply as _steps  # noqa: E402
HOMEWORK = _steps(4, HOMEWORK)
