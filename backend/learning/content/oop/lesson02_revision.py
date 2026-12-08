"""OOP lesson 02 revision (2026-11-14): texts, visuals, class practice (PDF tasks 4.1–5.2), new homework."""
from .common import lesson
from .lesson42 import LESSON as OLD
from .lesson42_tasks import TASKS as PDF
from .revision_common import P, revise, class_tasks_block, task

TEXTS = {
 'intro': (P([
  'Атрибуты класса и методы',
  'В уроке 01 мы создали класс и записали данные в объект через `self`. Сегодня два вопроса: какие данные **общие** для всех объектов, а какие **свои** у каждого, и как объект **действует** — методы.',
  'Аналогия: у учеников одной школы свои имена, но название школы одно — на общей вывеске. Имя храним в объекте, название школы — в классе.']), P([
  'Klass atributlari va metodlar',
  '01-darsda klass yaratdik va `self` orqali obyektga ma’lumot yozdik. Bugun ikki savol: qaysi ma’lumot barcha obyektlar uchun **umumiy**, qaysi biri har birining **o‘ziniki**, va obyekt qanday **harakat qiladi** — metodlar.',
  'O‘xshatish: bitta maktab o‘quvchilarining ismlari har xil, lekin maktab nomi bitta — umumiy peshlavhada. Ismni obyektda, maktab nomini klassda saqlaymiz.'])),
 'class-instance': (P([
  'Атрибут класса и атрибут объекта',
  '`school = "IT Academy"` записан в классе, **вне** `__init__`. Это **атрибут класса** (общий для всех объектов).',
  '`self.name = name` создаётся в `__init__` у каждого объекта. Это **атрибут объекта** (свой у каждого): у `a` — Madina, у `b` — Timur.',
  '`a.school` и `b.school` читают одну и ту же школу из класса. `Student.school` — то же значение, но через имя класса.',
  '**Запомните:** через `self.` — своё у объекта, в теле класса без `self` — общее.']), P([
  'Klass atributi va obyekt atributi',
  '`school = "IT Academy"` klassda, `__init__` dan **tashqarida** yozilgan. Bu **klass atributi** (barcha obyektlar uchun umumiy).',
  '`self.name = name` har bir obyektda `__init__` ichida yaratiladi. Bu **obyekt atributi** (har biriniki o‘zi): `a` da — Madina, `b` da — Timur.',
  '`a.school` va `b.school` klassdan bitta maktabni o‘qiydi. `Student.school` — o‘sha qiymat, lekin klass nomi orqali.',
  '**Yodda tuting:** `self.` orqali — obyektning o‘ziniki, klass tanasida `self` siz — umumiy.']), 0),
 'lookup': (P([
  'Где Python ищет school',
  '`a.__dict__` показывает, что лежит **в самом объекте**: только `name`.',
  'Когда пишем `a.school`, Python ищет так: сначала в объекте `a` → не нашёл → в классе `Student` → нашёл.',
  'Если атрибута нет ни в объекте, ни в классе — ошибка `AttributeError`.',
  'В схеме нажимайте кнопки и смотрите, откуда Python берёт `school`.']), P([
  'Python school ni qayerdan qidiradi',
  '`a.__dict__` **obyektning o‘zida** nima borligini ko‘rsatadi: faqat `name`.',
  '`a.school` deb yozsak, Python shunday qidiradi: avval `a` obyektida → topilmadi → `Student` klassida → topildi.',
  'Atribut na obyektda, na klassda bo‘lmasa — `AttributeError` xatosi.',
  'Sxemadagi tugmalarni bosing va Python `school` ni qayerdan olishini kuzating.']), 0),
 'change-class': (P([
  'Меняем общую вывеску',
  '`Student.school = "Python School"` меняет атрибут **класса**.',
  'У `a` и `b` своего `school` нет, поэтому оба сразу видят новое значение.',
  'Имена не изменились: `name` у каждого объекта своё.']), P([
  'Umumiy peshlavhani o‘zgartiramiz',
  '`Student.school = "Python School"` **klass** atributini o‘zgartiradi.',
  '`a` va `b` da o‘z `school` i yo‘q, shuning uchun ikkalasi ham darhol yangi qiymatni ko‘radi.',
  'Ismlar o‘zgarmadi: `name` har bir obyektda o‘ziniki.']), 0),
 'shadow': (P([
  'Ловушка: записали через объект',
  '`a.school = "New School"` **не меняет** класс. Python создаёт в `a` **свой** атрибут `school`.',
  'Теперь `a` читает свой `school`, а `b` — по-прежнему из класса. Свой атрибут «закрывает» общий.',
  '`a.__dict__` это показывает: в объекте появился `school`.',
  '**Запомните:** общее меняем через класс (`Student.school = ...`), своё — через объект.']), P([
  'Tuzoq: obyekt orqali yozdik',
  '`a.school = "New School"` klassni **o‘zgartirmaydi**. Python `a` da **o‘zining** `school` atributini yaratadi.',
  'Endi `a` o‘z `school` ini o‘qiydi, `b` esa avvalgidek klassdan. O‘z atributi umumiysini «yopib qo‘yadi».',
  '`a.__dict__` buni ko‘rsatadi: obyektda `school` paydo bo‘ldi.',
  '**Yodda tuting:** umumiyni klass orqali (`Student.school = ...`), o‘zinikini — obyekt orqali o‘zgartiramiz.']), 0),
 'counter': (P([
  'Счётчик созданных объектов',
  '`count = 0` — атрибут класса: **один** общий счётчик.',
  'В `__init__` строка `Student.count += 1` прибавляет 1 при создании каждого студента.',
  'Создали трёх студентов — `Student.count` равен 3.']), P([
  'Yaratilgan obyektlar hisoblagichi',
  '`count = 0` — klass atributi: **bitta** umumiy hisoblagich.',
  '`__init__` dagi `Student.count += 1` qatori har bir talaba yaratilganda 1 qo‘shadi.',
  'Uchta talaba yaratdik — `Student.count` 3 ga teng.']), 0),
 'wrong-counter': (P([
  'Почему self.count не считает всех',
  '`self.count += 1` — это `self.count = self.count + 1`. Справа Python читает 0 из класса, а слева записывает 1 **в объект**.',
  'В итоге у `a` и `b` по 1, а общий `Wrong.count` остался 0.',
  'Ошибки на экране нет, но программа считает неправильно. Исправление: `Wrong.count += 1`.']), P([
  'Nega self.count hammani sanamaydi',
  '`self.count += 1` — bu `self.count = self.count + 1`. O‘ngda Python klassdan 0 ni o‘qiydi, chapda esa 1 ni **obyektga** yozadi.',
  'Natijada `a` va `b` da 1 dan, umumiy `Wrong.count` esa 0 bo‘lib qoldi.',
  'Ekranda xato yo‘q, lekin dastur noto‘g‘ri sanaydi. Tuzatish: `Wrong.count += 1`.']), 0),
 'shared-list': (P([
  'Один список на всех: частая ошибка',
  '`grades = []` в теле класса создаёт **один** список для всех студентов.',
  '`a.grades.append(5)` не создаёт новый атрибут, а меняет этот общий список.',
  'Поэтому у Тимура тоже появилась пятёрка, а `a.grades is b.grades` даёт `True` — это один и тот же список.']), P([
  'Hammaga bitta ro‘yxat: ko‘p uchraydigan xato',
  'Klass tanasidagi `grades = []` barcha talabalar uchun **bitta** ro‘yxat yaratadi.',
  '`a.grades.append(5)` yangi atribut yaratmaydi, balki shu umumiy ro‘yxatni o‘zgartiradi.',
  'Shuning uchun Timurda ham besh paydo bo‘ldi, `a.grades is b.grades` esa `True` beradi — bu bitta ro‘yxat.']), 0),
 'own-list': (P([
  'Исправление: свой список в __init__',
  '`self.grades = []` выполняется при создании **каждого** объекта — у каждого свой новый список.',
  'Оценка Мадины не попадает к Тимуру, а `is` даёт `False`.',
  '**Запомните:** списки и словари для данных объекта создаём в `__init__` через `self.`.',
  'Переключите схему и сравните оба варианта.']), P([
  'Tuzatish: __init__ da o‘z ro‘yxati',
  '`self.grades = []` **har bir** obyekt yaratilganda bajariladi — har birida o‘z yangi ro‘yxati.',
  'Madinaning bahosi Timurga tushmaydi, `is` esa `False` beradi.',
  '**Yodda tuting:** obyekt ma’lumoti uchun ro‘yxat va lug‘atlarni `__init__` da `self.` orqali yaratamiz.',
  'Sxemani almashtirib, ikki variantni solishtiring.']), 0),
 'attribute-choice-memo': (P([
  'Памятка: общее или своё?',
  'Перед тем как создать атрибут, спросите: «Это **общее** для всех объектов или **своё** у каждого?»',
  '**Своё** (имя, баланс, оценки) — атрибут объекта: `self.name` в `__init__`. Так почти всегда.',
  '**Общее** (название школы, настройка, счётчик) — атрибут класса: в теле класса, без `self`. Меняем через `Student.school`.']), P([
  'Eslatma: umumiy yoki o‘ziniki?',
  'Atribut yaratishdan oldin so‘rang: «Bu barcha obyektlar uchun **umumiymi** yoki har birining **o‘zinikimi**?»',
  '**O‘ziniki** (ism, balans, baholar) — obyekt atributi: `__init__` da `self.name`. Deyarli doim shunday.',
  '**Umumiy** (maktab nomi, sozlama, hisoblagich) — klass atributi: klass tanasida, `self` siz. `Student.school` orqali o‘zgartiramiz.']), 0),
 'attributes-recap': (P([
  'Проверьте себя',
  'Объясните своими словами: почему `Student.school = ...` меняет значение у всех, `a.school = ...` — только у `a`, а `a.grades.append(...)` может изменить список у всех?',
  'Дальше — методы: научим объекты действовать.']), P([
  'O‘zingizni tekshiring',
  'O‘z so‘zlaringiz bilan tushuntiring: nega `Student.school = ...` hammada qiymatni o‘zgartiradi, `a.school = ...` — faqat `a` da, `a.grades.append(...)` esa hammada ro‘yxatni o‘zgartirishi mumkin?',
  'Keyin — metodlar: obyektlarni harakat qilishga o‘rgatamiz.'])),
 'methods-intro': (P([
  'Методы: что объект умеет делать',
  '**Метод** (функция внутри класса) — действие объекта. Атрибуты — существительные (бренд, заряд), методы — глаголы (позвонить, зарядить).',
  'Первый параметр метода — `self`: через него метод видит данные **своего** объекта.',
  'Пример: телефон тратит 2% заряда за минуту разговора. Если заряда мало — печатает сообщение и ничего не меняет.']), P([
  'Metodlar: obyekt nima qila oladi',
  '**Metod** (klass ichidagi funksiya) — obyekt amali. Atributlar — otlar (brend, zaryad), metodlar — fe’llar (qo‘ng‘iroq qilish, zaryadlash).',
  'Metodning birinchi parametri — `self`: u orqali metod **o‘z** obyektining ma’lumotini ko‘radi.',
  'Misol: telefon gaplashishning har daqiqasiga 2% zaryad sarflaydi. Zaryad kam bo‘lsa — xabar chiqaradi va hech narsani o‘zgartirmaydi.'])),
 'phone-methods': (P([
  'Телефон звонит и заряжается',
  '1. `p` создаётся с зарядом 30.',
  '2. `p.call(10)` — нужно 20, заряда хватает: `self.battery` становится 10.',
  '3. Второй `p.call(10)` — нужно 20, а есть 10: печатается `Low battery`, и `return` сразу выходит из метода. Заряд не меняется.',
  '4. `p.charge()` ставит 100, следующий звонок оставляет 80.',
  'Каждый вызов видит **текущий** заряд объекта, а не начальные 30.']), P([
  'Telefon qo‘ng‘iroq qiladi va zaryadlanadi',
  '1. `p` 30 zaryad bilan yaratiladi.',
  '2. `p.call(10)` — 20 kerak, zaryad yetadi: `self.battery` 10 bo‘ladi.',
  '3. Ikkinchi `p.call(10)` — 20 kerak, bor-yo‘g‘i 10: `Low battery` chiqadi va `return` metoddan darhol chiqadi. Zaryad o‘zgarmaydi.',
  '4. `p.charge()` 100 qo‘yadi, keyingi qo‘ng‘iroq 80 qoldiradi.',
  'Har bir chaqiruv obyektning **joriy** zaryadini ko‘radi, boshlang‘ich 30 ni emas.']), 0),
 'bound-method': (P([
  'Как p попадает в self',
  '`p.call(5)` — Python сам подставляет `p` первым аргументом: получается `Phone.call(p, 5)`.',
  'Обе строки в примере делают одно и то же. В обычном коде пишем короткую форму `p.call(5)`.',
  'Метод `call` написан в классе **один раз**, а телефонов много. `self` говорит, заряд **какого** телефона менять.',
  'В схеме вызовите метод у разных телефонов.']), P([
  'p qanday qilib self ga tushadi',
  '`p.call(5)` — Python `p` ni o‘zi birinchi argument qilib qo‘yadi: `Phone.call(p, 5)` hosil bo‘ladi.',
  'Misoldagi ikkala qator bir xil ishni qiladi. Oddiy kodda qisqa shakl `p.call(5)` yoziladi.',
  '`call` metodi klassda **bir marta** yozilgan, telefonlar esa ko‘p. `self` **qaysi** telefonning zaryadini o‘zgartirishni aytadi.',
  'Sxemada metodni turli telefonlarda chaqiring.']), 0),
 'trace': (P([
  'Заряд по шагам',
  'Те же вызовы `Phone`, что выше. Перед каждым шагом назовите заряд, потом проверьте. При `Low battery` заряд не меняется.']), P([
  'Zaryad qadamma-qadam',
  'Yuqoridagi o‘sha `Phone` chaqiruvlari. Har qadamdan oldin zaryadni ayting, keyin tekshiring. `Low battery` da zaryad o‘zgarmaydi.'])),
 'rectangle': (P([
  'Метод вызывает другой метод',
  '`area()` возвращает площадь, `perimeter()` — периметр, `is_square()` — `True` или `False`.',
  '`describe()` внутри вызывает `self.area()` — метод того же объекта.',
  '**Запомните:** внутри класса другой метод вызываем через `self.`: `self.area()`, а не `area()`.']), P([
  'Metod boshqa metodni chaqiradi',
  '`area()` yuzani, `perimeter()` perimetrni, `is_square()` — `True` yoki `False` ni qaytaradi.',
  '`describe()` ichida `self.area()` ni chaqiradi — shu obyektning metodini.',
  '**Yodda tuting:** klass ichida boshqa metodni `self.` orqali chaqiramiz: `self.area()`, `area()` emas.']), 0),
 'return-print': (P([
  'return возвращает, print показывает',
  '`area_print()` **показывает** 12 на экране, но ничего не возвращает. Поэтому `printed` равно `None`.',
  '`area()` **возвращает** число. Его можно сохранить, сложить, сравнить: `r1.area() + r2.area()` = 16.',
  '**Запомните:** если результат нужен дальше — `return`. `print` только показывает.']), P([
  'return qaytaradi, print ko‘rsatadi',
  '`area_print()` ekranda 12 ni **ko‘rsatadi**, lekin hech narsa qaytarmaydi. Shuning uchun `printed` `None` ga teng.',
  '`area()` sonni **qaytaradi**. Uni saqlash, qo‘shish, solishtirish mumkin: `r1.area() + r2.area()` = 16.',
  '**Yodda tuting:** natija keyin kerak bo‘lsa — `return`. `print` faqat ko‘rsatadi.']), 0),
 'missing-parentheses': (P([
  'Ошибка 1. Метод без скобок',
  '`r.area` — это сам метод, он ещё **не выполнен**.',
  '`r.area()` — вызов: метод выполняется и возвращает 12.',
  '`callable(r.area)` даёт `True`: метод можно вызвать. Нужен результат — ставьте скобки.']), P([
  '1-xato. Qavssiz metod',
  '`r.area` — bu metodning o‘zi, u hali **bajarilmagan**.',
  '`r.area()` — chaqiruv: metod bajariladi va 12 ni qaytaradi.',
  '`callable(r.area)` `True` beradi: metodni chaqirish mumkin. Natija kerak bo‘lsa — qavs qo‘ying.']), 0),
 'missing-self': (P([
  'Ошибка 2. Забыли self в определении',
  '`r.area()` всегда передаёт объект первым аргументом, а в `def area():` для него нет места.',
  'Получаем `TypeError`. Исправление: `def area(self):`, вызов `r.area()` менять не нужно.',
  '`try/except` в примере только показывает имя ошибки коротко.']), P([
  '2-xato. Ta’rifda self unutilgan',
  '`r.area()` obyektni doim birinchi argument qilib beradi, `def area():` da esa unga joy yo‘q.',
  '`TypeError` olamiz. Tuzatish: `def area(self):`, `r.area()` chaqiruvini o‘zgartirish shart emas.',
  'Misoldagi `try/except` faqat xato nomini qisqa ko‘rsatadi.']), 0),
 'missing-self-call': (P([
  'Ошибка 3. Забыли self. при вызове',
  'В `describe()` написано `area()` без `self.`. Python ищет обычную функцию `area` и не находит — `NameError`.',
  'Исправление: `return self.area()`.',
  'Не путайте: `def area(self)` — метод **принимает** объект, `self.area()` — **вызывает** метод этого объекта.']), P([
  '3-xato. Chaqirishda self. unutilgan',
  '`describe()` da `self.` siz `area()` yozilgan. Python oddiy `area` funksiyasini qidiradi va topmaydi — `NameError`.',
  'Tuzatish: `return self.area()`.',
  'Adashtirmang: `def area(self)` — metod obyektni **qabul qiladi**, `self.area()` — shu obyekt metodini **chaqiradi**.']), 0),
 'wrap-up': (P([
  'Итог урока',
  'Общее — атрибут класса, своё — атрибут объекта. Списки для объекта — в `__init__`. Метод меняет состояние через `self` и возвращает результат через `return`.',
  'Дальше — вкладка «Практика»: пять коротких проверок и задачи для работы в классе.']), P([
  'Dars yakuni',
  'Umumiy — klass atributi, o‘ziniki — obyekt atributi. Obyekt ro‘yxatlari — `__init__` da. Metod holatni `self` orqali o‘zgartiradi va natijani `return` bilan qaytaradi.',
  'Keyin — «Mashq» bo‘limi: beshta qisqa tekshiruv va darsda ishlash uchun masalalar.'])),
}
VISUALS = {'lookup': 'class-attr', 'own-list': 'shared-list', 'bound-method': 'method-self', 'return-print': 'return-print'}

PRACTICE_SLUG = 'oop-practice-02'
CLASS_TASKS = class_tasks_block(PRACTICE_SLUG,
 ['1. **Машины** — общий счётчик `Car.count` и общие `wheels`.', '2. **Найди ошибку** — общий список у команд `Team`.', '3. **Счётчик** — методы, которые меняют состояние.', '4. **Оценки студента** — проверка оценки и `return`.'],
 ['1. **Mashinalar** — umumiy `Car.count` hisoblagichi va umumiy `wheels`.', '2. **Xatoni toping** — `Team` jamoalaridagi umumiy ro‘yxat.', '3. **Hisoblagich** — holatni o‘zgartiruvchi metodlar.', '4. **Talaba baholari** — bahoni tekshirish va `return`.'])

LESSON = lesson(42, 'oop-methods-state', 'Атрибуты и методы', 'Atributlar va metodlar',
 'Общие и личные атрибуты, методы, состояние объекта и return.',
 'Umumiy va shaxsiy atributlar, metodlar, obyekt holati va return.',
 'Урок 01: класс, объект, self, __init__. Функции, условия, списки.',
 '01-dars: klass, obyekt, self, __init__. Funksiyalar, shartlar, ro‘yxatlar.',
 OLD['ru']['objectives'], OLD['uz']['objectives'],
 revise(OLD['blocks'], TEXTS, visuals=VISUALS, extra=[CLASS_TASKS]))

_by = {t['key']: t for t in PDF}
def _sol(k): return _by[k]['solution'] + '\n\n' + _by[k]['check']
PRACTICE_TITLE = ('42 урок — практика в классе', '42-dars — sinfdagi mashq')
PRACTICE_SUMMARY = ('Четыре задачи для работы на уроке: машины, команды, счётчик, оценки.', 'Darsda ishlash uchun to‘rtta masala: mashinalar, jamoalar, hisoblagich, baholar.')
PRACTICE = [
 task('car', ('Машины', 'Mashinalar'),
  'Создайте класс `Car`. Общие атрибуты класса: `wheels = 4` и счётчик `count = 0`. При создании машина получает `brand` и `color` и сохраняет их в себе. В `__init__` увеличьте общий счётчик.',
  '`Car` klassini yarating. Klassning umumiy atributlari: `wheels = 4` va `count = 0` hisoblagichi. Mashina yaratilganda `brand` va `color` ni oladi va o‘zida saqlaydi. `__init__` da umumiy hisoblagichni oshiring.',
  _by['car']['check'], _sol('car'), _by['car']['output'],
  hint=('Помощь: счётчик меняем через `Car.count += 1`, данные машины — через `self.`.', 'Yordam: hisoblagichni `Car.count += 1` orqali, mashina ma’lumotini `self.` orqali o‘zgartiramiz.'), starter=_by['car']['starter']),
 task('team', ('Найди ошибку: команды', 'Xatoni toping: jamoalar'),
  'Запустите код и объясните, почему «Ali» появился и во второй команде. Исправьте `Team`, чтобы у каждой команды был свой список `members`.',
  'Kodni ishga tushiring va nega «Ali» ikkinchi jamoada ham paydo bo‘lganini tushuntiring. Har bir jamoada o‘z `members` ro‘yxati bo‘lishi uchun `Team` ni tuzating.',
  _by['team']['check'], _sol('team'), _by['team']['output'], source=_by['team']['source']),
 task('counter', ('Счётчик', 'Hisoblagich'),
  'Создайте класс `Counter`, значение `value` при создании 0. Методы: `increment()` +1, `decrement()` −1, но не ниже нуля, `reset()` — снова 0, `get()` возвращает текущее число через `return`.',
  '`Counter` klassini yarating, `value` qiymati yaratilganda 0. Metodlar: `increment()` +1, `decrement()` −1, lekin noldan pastga emas, `reset()` — yana 0, `get()` joriy sonni `return` bilan qaytaradi.',
  _by['counter']['check'], _sol('counter'), _by['counter']['output']),
 task('student', ('Оценки студента', 'Talaba baholari'),
  'Создайте класс `Student(name)` со своим пустым списком `grades`. `add_grade(grade)` добавляет оценку от 1 до 5; иначе печатает `Bad score` и ничего не добавляет. `average()` возвращает средний балл (для пустого списка 0), `best()` — лучшую оценку (для пустого списка `None`).',
  '`Student(name)` klassini o‘z bo‘sh `grades` ro‘yxati bilan yarating. `add_grade(grade)` 1 dan 5 gacha baho qo‘shadi; aks holda `Bad score` chiqaradi va hech narsa qo‘shmaydi. `average()` o‘rtacha bahoni (bo‘sh ro‘yxatda 0), `best()` — eng yaxshi bahoni (bo‘sh ro‘yxatda `None`) qaytaradi.',
  _by['student']['check'], _sol('student'), _by['student']['output']),
]

HOMEWORK_SLUG = 'oop-lesson-42-tasks'
HOMEWORK_TITLE = ('42 урок — задачи', '42-dars — masalalar')
HOMEWORK_SUMMARY = ('Домашние задачи: лифт, банковский счёт, список покупок с ошибками.', 'Uy vazifalari: lift, bank hisobi, xatoli xaridlar ro‘yxati.')
ELEVATOR_CHECK = '''e = Elevator()
e.up()
e.up()
print(e.floor)
e.go_to(12)
print(e.floor)
e.go_to(9)
e.up()
print(e.floor)
e.down()
print(e.floor)
print(Elevator.max_floor)'''
ELEVATOR = '''class Elevator:
    max_floor = 9

    def __init__(self):
        self.floor = 1

    def up(self):
        if self.floor == Elevator.max_floor:
            print("Top floor")
            return
        self.floor += 1

    def down(self):
        if self.floor == 1:
            print("Ground floor")
            return
        self.floor -= 1

    def go_to(self, floor):
        if floor < 1 or floor > Elevator.max_floor:
            print("No such floor")
            return
        self.floor = floor

''' + ELEVATOR_CHECK
ACCOUNT_CHECK = '''a = Account("Ali")
b = Account("Madina", 50000)
a.deposit(20000)
a.withdraw(5000)
a.withdraw(100000)
print(a.get_balance())
print(b.get_balance())
print(a.bank, b.bank)
print(Account.count)'''
ACCOUNT = '''class Account:
    bank = "Kapital"
    count = 0

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        Account.count += 1

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough money")
            return
        self.balance -= amount

    def get_balance(self):
        return self.balance

''' + ACCOUNT_CHECK
SHOPPING_BROKEN = '''class ShoppingList:
    items = []

    def __init__(self, owner):
        self.owner = owner

    def add(item):
        self.items.append(item)

    def count(self):
        print(len(self.items))

a = ShoppingList("Ali")
b = ShoppingList("Madina")
a.add("milk")
a.add("bread")
print(a.count())
print(b.count())
print(a.count() + b.count())'''
SHOPPING = '''class ShoppingList:
    def __init__(self, owner):
        self.owner = owner
        self.items = []

    def add(self, item):
        self.items.append(item)

    def count(self):
        return len(self.items)

a = ShoppingList("Ali")
b = ShoppingList("Madina")
a.add("milk")
a.add("bread")
print(a.count())
print(b.count())
print(a.count() + b.count())'''
HOMEWORK = [
 task('elevator', ('Лифт', 'Lift'),
  'В доме 9 этажей. Создайте класс `Elevator`: общий атрибут класса `max_floor = 9`, у каждого лифта свой `floor`, при создании 1. Методы: `up()` — на этаж выше, на 9-м печатает `Top floor`; `down()` — ниже, на 1-м печатает `Ground floor`; `go_to(floor)` — сразу на нужный этаж, а если такого нет — печатает `No such floor` и остаётся на месте.',
  'Uyda 9 qavat bor. `Elevator` klassini yarating: umumiy klass atributi `max_floor = 9`, har bir liftda o‘z `floor` i, yaratilganda 1. Metodlar: `up()` — bir qavat yuqoriga, 9-qavatda `Top floor` chiqaradi; `down()` — pastga, 1-qavatda `Ground floor` chiqaradi; `go_to(floor)` — darhol kerakli qavatga, bunday qavat bo‘lmasa `No such floor` chiqaradi va joyida qoladi.',
  ELEVATOR_CHECK, ELEVATOR, '3\nNo such floor\n3\nTop floor\n9\n8\n9\n',
  hint=('Помощь: понадобятся атрибут класса, `self.floor`, `if` и `return`.', 'Yordam: klass atributi, `self.floor`, `if` va `return` kerak bo‘ladi.')),
 task('account', ('Банковский счёт', 'Bank hisobi'),
  'Создайте класс `Account`. Общие атрибуты класса: название банка `bank = "Kapital"` и счётчик `count`. При создании счёт получает владельца `owner` и баланс `balance` (по умолчанию 0), счётчик растёт. Методы: `deposit(amount)` пополняет, `withdraw(amount)` снимает, а если денег мало — печатает `Not enough money` и ничего не меняет; `get_balance()` возвращает баланс.',
  '`Account` klassini yarating. Klassning umumiy atributlari: bank nomi `bank = "Kapital"` va `count` hisoblagichi. Hisob yaratilganda egasi `owner` va balansi `balance` ni (standart 0) oladi, hisoblagich oshadi. Metodlar: `deposit(amount)` to‘ldiradi, `withdraw(amount)` yechadi, pul yetmasa `Not enough money` chiqaradi va hech narsani o‘zgartirmaydi; `get_balance()` balansni qaytaradi.',
  ACCOUNT_CHECK, ACCOUNT, 'Not enough money\n15000\n50000\nKapital Kapital\n2\n',
  hint=('Помощь: атрибуты класса, значение по умолчанию, `if` + `return`, `return self.balance`.', 'Yordam: klass atributlari, standart qiymat, `if` + `return`, `return self.balance`.')),
 task('shopping', ('Список покупок: найди ошибки', 'Xaridlar ro‘yxati: xatolarni toping'),
  'В классе `ShoppingList` три ошибки: у Мадины видны покупки Али, метод `add` не работает, а `count()` нельзя сложить. Найдите ошибки и напишите исправленный код, чтобы вывод совпал с примером.',
  '`ShoppingList` klassida uchta xato bor: Madinada Alining xaridlari ko‘rinadi, `add` metodi ishlamaydi, `count()` ni esa qo‘shib bo‘lmaydi. Xatolarni toping va natija namunaga mos kelishi uchun tuzatilgan kodni yozing.',
  '', SHOPPING, '2\n0\n2\n', source=SHOPPING_BROKEN,
  hint=('Помощь: где создаётся список, есть ли `self` в `add`, `print` или `return` в `count`.', 'Yordam: ro‘yxat qayerda yaratiladi, `add` da `self` bormi, `count` da `print` yoki `return`.')),
]


from learning.content.oop.homework_steps import apply as _steps  # noqa: E402
HOMEWORK = _steps(2, HOMEWORK)
