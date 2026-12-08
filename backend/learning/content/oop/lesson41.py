"""Lesson 41 revision: supplied PDF pp.6–15 in order; original visual introduction, no embedded video."""
from .common import block, lesson

# Number of explanatory paragraphs placed before code (the heading is always first).
# Introductions stay before examples; observations and line-by-line analysis follow them.
CODE_AFTER = {
    'why-dictionaries': 0, 'solution-class': 0, 'already-objects': 0,
    'empty-class': 0, 'missing-attribute': 0, 'init': 4,
    'identity': 0, 'parameter-attribute': 0, 'defaults': 1,
    'computed': 0, 'error-self': 0, 'error-attribute': 0,
    'error-init': 0, 'error-return': 0,
}
BLOCKS = []
def section(key, ru, uz, code='', output=None, page=None, **extra):
    item = block(key, 'theory', ru, uz, code=code, output=output)
    if page: item['config']['pdf_page'] = page
    if key in CODE_AFTER: item['config']['code_after'] = CODE_AFTER[key]
    item['config'].update(extra)
    BLOCKS.append(item)

section('intro',
 'ООП: что это и зачем\n\nООП — способ организовать программу вокруг объектов: их данных и действий. Представьте несколько телефонов: у каждого свой бренд и заряд, но понятные общие действия. Один класс описывает общую структуру; отдельные объекты хранят конкретные значения.\n\nЗатем идите по документу со страницы 6 до страницы 15: без перескоков к магазину, property или наследованию в коде. Сегодня важно понять класс, объект, атрибут, метод, self и __init__. Код и объяснения расположены рядом.\n\nВводное объяснение и схемы подготовлены для этого урока. Четыре принципа ниже — наглядная карта: подробно реализовывать их все сегодня не нужно. Далее полностью сохраняем порядок и материал страниц 6–15 документа.',
 'OOP: bu nima va nega kerak\n\nOOP — dasturni obyektlar, ularning ma’lumoti va amallari atrofida tartiblash usuli. Bir nechta telefonni tasavvur qiling: har birining brendi va zaryadi alohida, umumiy amallari tushunarli. Bitta klass umumiy tuzilmani tasvirlaydi; alohida obyektlar aniq qiymat saqlaydi.\n\nKeyin hujjatning 6–15-betlarini tartib bilan o‘ting: do‘kon, property yoki koddagi vorislikka sakramang. Bugun klass, obyekt, atribut, metod, self va __init__ni tushunish muhim. Kod va tushuntirish yonma-yon joylashgan.\n\nKirish izohi va sxemalar shu dars uchun tayyorlangan. To‘rt tamoyil — ko‘rgazmali xarita: bugun barchasini kodda yozish shart emas. Keyin hujjatning 6–15-betlari materiali va tartibi to‘liq saqlanadi.', diagram='objects')
section('principles',
 'Четыре принципа: сначала представим\n\nАбстракция: пользуемся важными возможностями, не разбирая каждую внутреннюю деталь. Чтобы позвонить, выбираем контакт и нажимаем кнопку; устройство связи скрыто за понятным действием.\n\nИнкапсуляция: данные и действия объединены в одном объекте; правила изменения находятся рядом с данными. Телефон хранит заряд и предоставляет действие «зарядить». Само слово class ещё не защищает данные — правила нужно написать.\n\nНаследование: новый класс использует общие возможности базового. Смартфон — разновидность телефона: общие действия сохраняются, новые добавляются.\n\nПолиморфизм: одно и то же действие может выполняться по-разному у разных объектов. «Подать звук» для собаки и кошки означает разные звуки. Сегодня это только знакомство: сначала научимся создавать отдельный объект.',
 'To‘rt tamoyil: avval tasavvur qilamiz\n\nAbstraksiya: har bir ichki detalni o‘rganmasdan muhim imkoniyatdan foydalanamiz. Qo‘ng‘iroq uchun kontakt tanlab tugma bosamiz; aloqa qurilmasi tushunarli amal ortida qoladi.\n\nInkapsulyatsiya: ma’lumot va amallar bir obyektda birlashadi; o‘zgartirish qoidalari ma’lumot yonida turadi. Telefon zaryadni saqlab, «zaryadlash» amalini beradi. class so‘zining o‘zi himoya qilmaydi — qoidani yozish kerak.\n\nVorislik: yangi klass asosiy klassning umumiy imkoniyatidan foydalanadi. Smartfon — telefon turi: umumiy amallar saqlanadi, yangilari qo‘shiladi.\n\nPolimorfizm: bir xil amal turli obyektlarda boshqacha bajarilishi mumkin. It va mushukning «ovoz berishi» turli tovushdir. Bugun bu tanishuv: avval alohida obyekt yaratishni o‘rganamiz.', diagram='principles')
section('why-variables',
 'Глава 1. Зачем нужны классы\n\nПрежде чем учить новый инструмент, нужно понять, какую проблему он решает. Давайте попробуем написать программу для учёта студентов без классов.\n\nПопытка 1: отдельные переменные\n\nЭто работает для двух студентов. Но для 100 студентов нужно 300 переменных; легко перепутать student1_age и student2_age; нельзя пройти по всем студентам в цикле.',
 '1-bob. Klasslar nega kerak\n\nYangi vositani o‘rganishdan oldin u qaysi muammoni hal qilishini tushunaylik. Talabalar hisobini klasslarsiz yuritadigan dastur yozib ko‘ramiz.\n\n1-urinish: alohida o‘zgaruvchilar\n\nIkkita talaba uchun ishlaydi. Ammo 100 talabaga 300 o‘zgaruvchi kerak; student1_age va student2_age adashishi oson; barcha talabani siklda aylanib bo‘lmaydi.',
 '''student1_name = "Madina"
student1_age = 20
student1_grades = [5, 4, 5]

student2_name = "Timur"
student2_age = 22
student2_grades = [3, 4, 4]''',page=6)
section('why-dictionaries',
 'Попытка 2: словари и функции\n\nСтало лучше. Но проблемы остались.\n\nОпечатки. student1["nmae"] вызовет KeyError только во время работы программы.\n\nНет защиты. Никто не мешает написать student1["age"] = -5.\n\nНет единого вида. Можно создать словарь, в котором нет ключа "grades".\n\nДанные и действия живут отдельно. Функция average лежит где-то в файле. Непонятно, какие функции работают со студентом, а какие — нет.\n\nПримечание к документу: класс помогает организовать структуру, но сам по себе не запрещает опечатки и отрицательный возраст. Проверки данных нужно реализовать отдельно.',
 '2-urinish: lug‘atlar va funksiyalar\n\nYaxshiroq bo‘ldi, ammo muammolar qoldi.\n\nXato yozish. student1["nmae"] faqat dastur ishlaganda KeyError beradi.\n\nHimoya yo‘q. student1["age"] = -5 yozishga hech narsa to‘sqinlik qilmaydi.\n\nYagona shakl yo‘q. "grades" kalitisiz lug‘at ham yaratish mumkin.\n\nMa’lumot va amallar alohida yashaydi. average funksiyasi faylning boshqa joyida. Qaysi funksiya talaba bilan ishlashi noma’lum.\n\nHujjatga izoh: klass tuzilmani tartiblaydi, ammo xato nom yoki manfiy yoshni o‘zi taqiqlamaydi. Ma’lumot tekshiruvini alohida yozish kerak.',
 '''student1 = {"name": "Madina", "age": 20, "grades": [5, 4, 5]}
student2 = {"name": "Timur", "age": 22, "grades": [3, 4, 4]}

def average(student):
    return sum(student["grades"]) / len(student["grades"])

print(average(student1))''',output='4.666666666666667\n',page=6)
section('solution-class',
 'Решение: класс\n\nТеперь данные студента (name, age, grades) и действия со студентом (average) живут вместе, в одном месте. У каждого студента одинаковая структура.\n\nПока не страшно, если непонятны __init__ и self. В следующих частях разберём каждую строку. Здесь только увидим, какую задачу решает класс.',
 'Yechim: klass\n\nEndi talaba ma’lumoti (name, age, grades) va amali (average) bir joyda yashaydi. Har talabada bir xil tuzilma.\n\nHozircha __init__ va self tushunarsiz bo‘lsa qo‘rqmang. Keyingi qismlarda har qatorni ko‘ramiz. Bu yerda klass qaysi vazifani hal qilishini ko‘ramiz.',
 '''class Student:
    def __init__(self, name, age, grades):
        self.name = name
        self.age = age
        self.grades = grades

    def average(self):
        return sum(self.grades) / len(self.grades)

madina = Student("Madina", 20, [5, 4, 5])
timur = Student("Timur", 22, [3, 4, 4])
print(madina.name)
print(timur.average())''',output='Madina\n3.6666666666666665\n',page=7)
section('already-objects',
 'Вы уже используете объекты\n\nВ Python всё является объектом: числа, строки, списки, функции. Посмотрите на последние две строки. str и list — это классы. Переменная text хранит объект класса str. А upper() — это метод класса str.\n\nЗначит, вы уже давно пользуетесь классами. Создатели Python написали класс list. Вы создаёте объекты-списки и вызываете их методы: append, sort, pop. Сейчас научимся писать свои классы так же.\n\nЧто дальше: мы увидели, что классы удобны. Теперь разберёмся с двумя главными словами: класс и объект.',
 'Siz allaqachon obyektlardan foydalanasiz\n\nPythonda hamma narsa obyekt: son, satr, ro‘yxat, funksiya. Oxirgi ikki qatorga qarang. str va list — klasslar. text o‘zgaruvchisi str klassi obyektini saqlaydi. upper() esa str metodidir.\n\nDemak, klasslardan anchadan beri foydalanasiz. Python yaratuvchilari list klassini yozgan. Siz ro‘yxat obyektlarini yaratib append, sort, pop metodlarini chaqirasiz. Endi o‘z klassimizni yozishni o‘rganamiz.\n\nKeyin: klasslar qulayligini ko‘rdik. Endi ikkita asosiy so‘z — klass va obyektni ajratamiz.',
 '''text = "planet"
print(text.upper())
numbers = [3, 1, 2]
numbers.append(5)
print(numbers)
print(type(text))
print(type(numbers))''',output="PLANET\n[3, 1, 2, 5]\n<class 'str'>\n<class 'list'>\n",page=7)
section('analogies',
 'Глава 2. Класс и объект\n\nАналогия: чертёж и дома\n\nАрхитектор рисует чертёж дома. По одному чертежу строят много домов. У всех домов одинаковая форма: есть двери, окна, крыша. Но в одном доме живут Каримовы, а в другом — Юсуповы. Один дом покрашен в синий цвет, другой — в белый. Класс — это чертёж. Объект — конкретный дом, построенный по чертежу.\n\nАналогия: форма для печенья\n\nФорма для печенья — класс. Печенье — объекты. Форма одна, печенья много. Каждое печенье можно украсить по-своему: одно шоколадом, другое орехами.',
 '2-bob. Klass va obyekt\n\nO‘xshatish: chizma va uylar\n\nMe’mor uy chizmasini chizadi. Bitta chizmadan ko‘p uy quriladi. Barchasida bir xil shakl: eshik, deraza, tom bor. Ammo birida Karimovlar, boshqasida Yusupovlar yashaydi. Biri ko‘k, biri oq. Klass — chizma. Obyekt — shu chizmadan qurilgan aniq uy.\n\nO‘xshatish: pechenye qolipi\n\nQolip — klass. Pechenyelar — obyektlar. Qolip bitta, pechenye ko‘p. Har birini o‘zicha bezash mumkin: birini shokolad, boshqasini yong‘oq bilan.',page=8,diagram='blueprint')
section('vocabulary',
 'Четыре главных слова\n\nКласс — шаблон. Он описывает, какие данные будут у объекта и что объект умеет делать.\n\nОбъект (или экземпляр класса) — конкретная вещь, созданная по шаблону.\n\nАтрибуты — данные объекта. Например, имя и возраст.\n\nМетоды — действия объекта. Это функции, которые написаны внутри класса.\n\nСовет: чтобы найти атрибуты, ищите существительные: «у студента есть имя». Чтобы найти методы, ищите глаголы: «студент сдаёт экзамен».',
 'To‘rtta asosiy so‘z\n\nKlass — andoza. Obyekt qanday ma’lumotga ega va nima qila olishini tasvirlaydi.\n\nObyekt (yoki klass nusxasi) — andozadan yaratilgan aniq narsa.\n\nAtributlar — obyekt ma’lumoti. Masalan, ism va yosh.\n\nMetodlar — obyekt amallari. Klass ichida yozilgan funksiyalar.\n\nMaslahat: atribut topish uchun otlarni izlang: «talabaning ismi bor». Metod uchun fe’l izlang: «talaba imtihon topshiradi».',page=8,table='objects')
section('empty-class',
 'Самый простой класс\n\n1. class Dog: — создаём класс с именем Dog. Python запоминает этот «чертёж». Объектов пока нет.\n\n2. pass — тело класса пустое. Python требует хотя бы одну строку внутри блока. pass значит «ничего не делать».\n\n3. Dog() — круглые скобки вызывают класс. Python создаёт новый объект и возвращает его.\n\n4. rex = Dog() — сохраняем созданный объект в переменную rex.\n\n5. spot = Dog() — создаём второй объект. Класс тот же, но объект другой.\n\n6. type(rex) показывает класс объекта. __main__ — имя главного файла программы. Класс Dog создан в нём.\n\n7. rex == spot даёт False. Это два разных объекта в памяти, как два разных дома. Здесь сравнение используется у простого класса без собственного __eq__.',
 'Eng sodda klass\n\n1. class Dog: — Dog nomli klass yaratamiz. Python bu «chizma»ni eslab qoladi. Hali obyekt yo‘q.\n\n2. pass — klass tanasi bo‘sh. Blokda kamida bitta qator bo‘lishi kerak. pass «hech nima qilma» degani.\n\n3. Dog() — qavslar klassni chaqiradi. Python yangi obyekt yaratib qaytaradi.\n\n4. rex = Dog() — yaratilgan obyektni rexga saqlaymiz.\n\n5. spot = Dog() — ikkinchi obyektni yaratamiz. Klass bir xil, obyekt boshqa.\n\n6. type(rex) obyekt klassini ko‘rsatadi. __main__ — dasturning asosiy fayli nomi. Dog shu yerda yaratilgan.\n\n7. rex == spot False beradi. Xotirada ikkita uyga o‘xshab turli obyekt bor. Bu yerda o‘z __eq__isiz sodda klass solishtiriladi.',
 '''class Dog:
    pass

rex = Dog()
spot = Dog()
print(type(rex))
print(rex == spot)''',output="<class '__main__.Dog'>\nFalse\n",page=9)
section('naming',
 'Как называть классы\n\nИмена классов пишут с большой буквы, слова слитно: Student, BankAccount, OnlineShop. Это стиль CamelCase.\n\nИмена переменных, функций и методов пишут маленькими буквами через _: bank_account, get_balance. Это стиль snake_case.\n\nЭто правила из PEP 8 — официального руководства по стилю Python.\n\nУ каждого объекта свои данные. Объекту можно добавить атрибут через точку. Посмотрим, почему при ручном добавлении легко забыть одно из полей.',
 'Klasslarni qanday nomlaymiz\n\nKlass nomi bosh harf bilan, so‘zlar birga yoziladi: Student, BankAccount, OnlineShop. Bu CamelCase uslubi.\n\nO‘zgaruvchi, funksiya va metod nomlari kichik harf, _ orqali: bank_account, get_balance. Bu snake_case.\n\nBular Pythonning rasmiy uslub qo‘llanmasi PEP 8 qoidalari.\n\nHar obyektning o‘z ma’lumoti bor. Nuqta orqali atribut qo‘shish mumkin. Qo‘lda qo‘shganda bir maydonni unutish nega osonligini ko‘ramiz.',page=9)
section('missing-attribute',
 'У каждого объекта свои данные\n\nrex.name = "Rex" записывает данные только в объект rex. У spot своё «хранилище». Мы забыли дать spot возраст. Поэтому spot.age вызывает AttributeError: «у объекта нет такого атрибута». Последняя строка намеренно показывает ошибку.\n\nЧастая ошибка\n\nВ реальном коде так атрибуты обычно не добавляют. Мы сделали это только для понимания. Проблема видна сразу: легко забыть атрибут, и у разных собак будут разные наборы данных.\n\nЧто дальше: хотим, чтобы каждая собака сразу при создании получала имя и возраст. Для этого есть специальный метод __init__.',
 'Har obyektning o‘z ma’lumoti\n\nrex.name = "Rex" faqat rexga yozadi. Sharikning o‘z «ombori» bor. Unga yosh berishni unutdik. Shu sabab spot.age AttributeError beradi: «obyektda bunday atribut yo‘q». Oxirgi qator atay xatoni ko‘rsatadi.\n\nKo‘p uchraydigan xato\n\nHaqiqiy kodda atributlar odatda bunday qo‘shilmaydi. Buni tushunish uchun qildik. Muammo ko‘rinadi: atributni unutish oson, turli itlarda turli maydonlar qoladi.\n\nKeyin: har it yaratilishda darhol ism va yosh olishini xohlaymiz. Buning uchun __init__ maxsus metodi bor.',
 '''class Dog:
    pass

rex = Dog()
rex.name = "Rex"
rex.age = 3
spot = Dog()
spot.name = "Spot"
print(rex.name)
print(spot.name)
print(spot.age)''',output='Rex\nSpot\nAttributeError',page=10,expected_error='AttributeError')
section('init',
 'Глава 3. Конструктор __init__ и self\n\nАналогия: первое включение телефона\n\nВы купили новый телефон и включили его первый раз. Телефон сразу просит: выберите язык, введите имя, подключите Wi-Fi. Это происходит один раз — в момент «рождения» телефона. После этого телефон готов к работе.\n\n__init__ — такая «первая настройка» объекта. Python запускает её автоматически, когда создаёт новый объект.\n\nРазобранный пример\n\nТеперь невозможно создать собаку без имени и возраста. Python сам этого не даст: наш __init__ требует эти аргументы.',
 '3-bob. __init__ konstruktori va self\n\nO‘xshatish: telefonni birinchi yoqish\n\nYangi telefon olib birinchi marta yoqasiz. U darhol til, ism va Wi-Fi so‘raydi. Bu telefon «tug‘ilganida» bir marta bo‘ladi. Keyin telefon ishlashga tayyor.\n\n__init__ — obyektning shunday «birinchi sozlanishi». Python yangi obyekt yaratganda uni avtomatik chaqiradi.\n\nTahlil qilingan misol\n\nEndi ism va yoshsiz it yaratib bo‘lmaydi. Python bunga yo‘l qo‘ymaydi: __init__imiz bu argumentlarni talab qiladi.',
 '''class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

rex = Dog("Rex", 3)
spot = Dog("Spot", 5)
print(rex.name, rex.age)
print(spot.name, spot.age)''',output='Rex 3\nSpot 5\n',page=11)
section('init-steps',
 'Что происходит при Dog("Rex", 3) — по шагам\n\n1. Python видит вызов класса Dog(...).\n\n2. Python создаёт новый пустой объект. Назовём его «объект №1».\n\n3. Python сам вызывает метод __init__ и передаёт в него: self = объект №1, name = "Rex", age = 3.\n\n4. self.name = name записывает "Rex" в атрибут name объекта №1.\n\n5. self.age = age записывает 3 в атрибут age.\n\n6. __init__ заканчивает работу. Python возвращает объект №1.\n\n7. Объект попадает в переменную rex.',
 'Dog("Rex", 3)da nima bo‘ladi — qadamlar\n\n1. Python Dog(...) klass chaqiruvini ko‘radi.\n\n2. Yangi bo‘sh obyekt yaratadi. Uni «1-obyekt» deymiz.\n\n3. Python __init__ni o‘zi chaqirib self = 1-obyekt, name = "Rex", age = 3 uzatadi.\n\n4. self.name = name 1-obyekt name atributiga "Rex"ni yozadi.\n\n5. self.age = age agega 3 yozadi.\n\n6. __init__ tugaydi. Python 1-obyektni qaytaradi.\n\n7. Obyekt rex o‘zgaruvchisiga tushadi.',page=11,diagram='self')
section('inside',
 'Как это работает внутри\n\nНа шаге 2 пустой объект создаёт другой специальный метод — __new__. Его почти никогда не пишут вручную. Поэтому __init__ правильнее называть не «создателем», а «инициализатором»: он не создаёт объект, а заполняет уже созданный объект данными.\n\nОбратите внимание: в вызове Dog("Rex", 3) два аргумента. А в def __init__(self, name, age) три параметра. Первый параметр, self, Python передаёт автоматически.\n\nЧто такое self\n\nself — ссылка на тот объект, с которым сейчас работает метод. Аналогия: слово «я». Когда Мадина говорит «я», это значит Мадина. Когда Тимур говорит «я», это значит Тимур. Слово одно, но каждый раз указывает на того, кто говорит. В классе написано одно слово self. Но для rex это rex, а для spot — spot.',
 'Ichkarida qanday ishlaydi\n\n2-qadamda bo‘sh obyektni boshqa maxsus metod — __new__ yaratadi. Uni deyarli qo‘lda yozmaymiz. Shu sabab __init__ni «yaratuvchi» emas, «boshlang‘ich sozlovchi» deyish to‘g‘riroq: u yaratmaydi, tayyor obyektni ma’lumot bilan to‘ldiradi.\n\nDog("Rex", 3)da ikki argument bor. def __init__(self, name, age)da esa uch parametr. Birinchi selfni Python avtomatik uzatadi.\n\nSelf nima\n\nself — metod hozir ishlayotgan obyektga havola. O‘xshatish: «men». Madina «men» desa Madina, Timur desa Timur nazarda tutiladi. So‘z bir xil, lekin gapirayotgan kishiga ishora qiladi. Klassda self bitta so‘z. Ammo rex uchun rex, spot uchun spot.',page=12)
section('identity',
 'Докажем: self и rex — один объект\n\nФункция id() возвращает идентификатор объекта в памяти. На вашем компьютере числа будут другими. Но они совпадают: self внутри __init__ и rex снаружи — один объект. Пример возможного вывода: id(self) = 140245187310672 и id(rex) = 140245187310672. Не запоминайте сами числа.\n\nПочему именно self?\n\nЭто не ключевое слово, а договорённость. Технически можно написать def __init__(this, name), и код будет работать. Но программисты на Python пишут self. Не нарушайте эту договорённость.',
 'Isbot: self va rex — bitta obyekt\n\nid() xotiradagi obyekt identifikatorini qaytaradi. Kompyuteringizda sonlar boshqacha bo‘ladi. Ammo ular teng: __init__ ichidagi self va tashqaridagi rex bitta obyekt. Mumkin natija: id(self) = 140245187310672 va id(rex) = 140245187310672. Sonlarning o‘zini yodlamang.\n\nNega aynan self?\n\nBu kalit so‘z emas, kelishuv. Texnik jihatdan def __init__(this, name) ham ishlaydi. Ammo Python dasturchilari self yozadi. Kelishuvni buzmang.',
 '''class Dog:
    def __init__(self, name):
        print("id(self) =", id(self))
        self.name = name

rex = Dog("Rex")
print("id(rex)  =", id(rex))''',page=12)
section('parameter-attribute',
 'name и self.name — разные вещи\n\nВ строке self.name = name есть два разных имени. Справа name — параметр функции. Он живёт, только пока работает __init__. Потом он исчезает. Слева self.name — атрибут объекта. Он живёт столько же, сколько сам объект.\n\nАналогия: курьер и посылка. Параметр — курьер. Он приносит посылку и уходит. Атрибут — посылка. Она остаётся в доме.\n\nИмена могут быть разными. Этот код тоже работает. Но обычно имена делают одинаковыми: так код легче читать.\n\nУточнение: атрибут можно удалить или заменить явно; здесь сравниваем обычный срок жизни локального параметра и сохранённого атрибута.',
 'name va self.name — boshqa narsalar\n\nself.name = nameda ikkita nom bor. O‘ngdagi name funksiya parametri. U __init__ ishlaguncha yashaydi, keyin yo‘qoladi. Chapdagi self.name obyekt atributi. Obyekt bilan birga yashaydi.\n\nO‘xshatish: kuryer va posilka. Parametr — kuryer: posilkani keltirib ketadi. Atribut — posilka: uyda qoladi.\n\nNomlar turlicha bo‘lishi mumkin. Bu kod ham ishlaydi. Lekin odatda nomlar bir xil: o‘qish osonroq.\n\nAniqlik: atributni aniq o‘chirish yoki almashtirish mumkin; bu yerda lokal parametr va saqlangan atributning odatiy umrini solishtiramiz.',
 '''class Dog:
    def __init__(self, dog_name):
        self.name = dog_name

print(Dog("Rex").name)''',output='Rex\n',page=13)
section('defaults',
 'Значения по умолчанию\n\nПараметры __init__ работают так же, как параметры обычной функции. Можно задать значение по умолчанию.\n\nПравило то же, что у функций: параметры со значением по умолчанию пишут после параметров без него. Первый телефон получает battery = 100 автоматически; второму передали 45 явно.',
 'Standart qiymatlar\n\n__init__ parametrlari oddiy funksiya parametridek ishlaydi. Standart qiymat berish mumkin.\n\nQoida funksiyadagidek: standart qiymatli parametrlar majburiylardan keyin yoziladi. Birinchi telefon avtomatik battery = 100 oladi; ikkinchisiga 45 aniq berilgan.',
 '''class Phone:
    def __init__(self, brand, battery=100):
        self.brand = brand
        self.battery = battery

p1 = Phone("Samsung")
p2 = Phone("iPhone", 45)
print(p1.battery)
print(p2.battery)''',output='100\n45\n',page=13)
section('computed',
 'Не все атрибуты приходят из параметров\n\nfull_name вычисляется из других данных. grades — пустой список. Каждый новый студент начинает без оценок. У каждого студента будет свой отдельный список.\n\nЗдесь first_name и last_name приходят в скобках, а full_name и grades создаются внутри __init__. Не нужно передавать каждое поле отдельным аргументом.',
 'Hamma atribut parametrdan kelmaydi\n\nfull_name boshqa ma’lumotdan hisoblanadi. grades — bo‘sh ro‘yxat. Har yangi talaba bahosiz boshlaydi. Har birining alohida ro‘yxati bo‘ladi.\n\nfirst_name va last_name qavs ichida keladi, full_name va grades __init__ ichida yaratiladi. Har maydonni alohida argument bilan uzatish shart emas.',
 '''class Student:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.full_name = first_name + " " + last_name
        self.grades = []

s = Student("Madina", "Karimova")
print(s.full_name)
print(s.grades)''',output='Madina Karimova\n[]\n',page=14)
section('error-self',
 'Ошибка 1: забыли self в параметрах\n\nPython всегда передаёт объект первым аргументом. Если для него нет места, будет ошибка. Python пытается вызвать __init__(объект, "Rex") — это два аргумента. А функция принимает только один. Текст ошибки: takes 1 positional argument but 2 were given.\n\nЭтот пример намеренно ошибочный. Исправление: def __init__(self, name).',
 '1-xato: parametrlarda self yo‘q\n\nPython obyektni doim birinchi argument qilib uzatadi. Joy bo‘lmasa xato. __init__(obyekt, "Rex") — ikki argument, funksiya esa bitta qabul qiladi. Xato: takes 1 positional argument but 2 were given.\n\nBu misol atay noto‘g‘ri. Tuzatish: def __init__(self, name).',
 '''class Dog:
    def __init__(name):
        pass

Dog("Rex")''',output='TypeError',page=14,expected_error='TypeError')
section('error-attribute',
 'Ошибка 2: забыли self. перед атрибутом\n\nСтрока name = name просто записывает локальную переменную саму в себя. В объект ничего не попадает. Объект остаётся пустым.\n\nИсправление: self.name = name. Не добавляйте self. к каждому слову механически: слева — место хранения в объекте, справа — полученный параметр.',
 '2-xato: atribut oldida self. yo‘q\n\nname = name lokal o‘zgaruvchini o‘ziga yozadi. Obyektga hech narsa tushmaydi, u bo‘sh qoladi.\n\nTuzatish: self.name = name. Har so‘zga self.ni mexanik qo‘shmang: chapda obyektdagi joy, o‘ngda olingan parametr.',
 '''class Dog:
    def __init__(self, name):
        name = name

rex = Dog("Rex")
print(rex.name)''',output='AttributeError',page=14,expected_error='AttributeError')
section('error-init',
 'Ошибка 3: опечатка в имени __init__\n\nЗдесь по одному подчёркиванию с каждой стороны. Для Python это обычный метод с именем _init_. Python не находит __init__ и считает, что класс не принимает аргументов. Ещё одна частая опечатка — __int__.\n\nПишите ровно __init__: по два подчёркивания с каждой стороны, затем два обычных символа i и n, затем i и t.',
 '3-xato: __init__ nomidagi xato\n\nBu yerda har tomonda bittadan pastki chiziq. Python uchun _init_ oddiy metod. Python __init__ni topmay, klass argument qabul qilmaydi deb hisoblaydi. Yana bir xato — __int__.\n\nAynan __init__ yozing: har tomonda ikkitadan pastki chiziq, ichida i, n, i, t.',
 '''class Dog:
    def _init_(self, name):
        self.name = name

Dog("Rex")''',output='TypeError',page=15,expected_error='TypeError')
section('error-return',
 'Ошибка 4: return в __init__\n\n__init__ не должен ничего возвращать. Объект возвращает сам Python. Если написать return 5, будет TypeError: __init__() should return None.\n\nПосле этого материала переходите к пяти коротким проверкам в «Практике», затем к двум заданиям документа в главном разделе «Задачи». Подсказка структуры класса есть у первой задачи. Код можно выполнить прямо в браузере.',
 '4-xato: __init__da return\n\n__init__ qiymat qaytarmasligi kerak. Obyektni Pythonning o‘zi qaytaradi. return 5 yozilsa TypeError: __init__() should return None bo‘ladi.\n\nEndi «Mashq»dagi beshta qisqa tekshiruv, keyin asosiy «Masalalar»dagi hujjatning ikkita vazifasiga o‘ting. Birinchi vazifada klass tuzilishi maslahati bor. Kodni brauzerda bajarish mumkin.',
 '''class Dog:
    def __init__(self, name):
        self.name = name
        return 5

Dog("Rex")''',output='TypeError',page=15,expected_error='TypeError')

from .intro_tasks import TASKS, BOOK_TEST
for task in TASKS[:2]:
    section(task['slug'], task['title_ru']+'\n\n'+task['ru'], task['title_uz']+'\n\n'+task['uz'],
            code=BOOK_TEST if task['slug']=='oop-task-book' else '',
            output=task['output'] if task['slug']=='oop-task-book' else None,
            page=15, task_slug='oop-lesson-41-tasks')

CHECKS = [
 ('objects','Сколько объектов?\n\nВызвали Dog() два раза: rex = Dog(), spot = Dog(). Затем friend = rex. Сколько создано объектов Dog?', 'Nechta obyekt?\n\nDog() ikki marta chaqirildi: rex = Dog(), spot = Dog(). Keyin friend = rex. Nechta Dog obyekti yaratildi?', '2', 'Новая ссылка не создаёт новый объект.', 'Yangi havola yangi obyekt yaratmaydi.'),
 ('arguments','Сколько аргументов передаём?\n\ndef __init__(self, name, age). Сколько аргументов нужно написать в Dog(...), не считая self?', 'Nechta argument uzatamiz?\n\ndef __init__(self, name, age). Selfni hisoblamay Dog(...) ichida nechta argument yozamiz?', '2', 'Self Python передаёт автоматически.', 'Selfni Python avtomatik uzatadi.'),
 ('age','Какой возраст?\n\nrex = Dog("Rex", 3), spot = Dog("Spot", 5). В __init__ записали self.age = age. Что выведет print(spot.age)?', 'Yosh qancha?\n\nrex = Dog("Rex", 3), spot = Dog("Spot", 5). __init__da self.age = age yozilgan. print(spot.age) nima chiqaradi?', '5', 'У каждого объекта свои данные.', 'Har obyektning o‘z ma’lumoti bor.'),
 ('battery','Значение по умолчанию\n\nВ __init__ телефона записано battery=100. Создали p = Phone("Samsung"). Какое число хранится в p.battery?', 'Standart qiymat\n\nTelefon __init__ida battery=100. p = Phone("Samsung") yaratildi. p.batteryda qanday son bor?', '100', 'Явное значение не передали.', 'Aniq qiymat berilmadi.'),
 ('fields','Сколько атрибутов?\n\nВ Student.__init__ записаны self.first_name, self.last_name, self.full_name и self.grades. Сколько атрибутов получает один студент?', 'Nechta atribut?\n\nStudent.__init__da self.first_name, self.last_name, self.full_name va self.grades yozilgan. Bitta talaba nechta atribut oladi?', '4', 'Считайте поля объекта, а не аргументы.', 'Argument emas, obyekt maydonlarini sanang.'),
]
PRACTICE_CODES = {
 'objects': 'class Dog:\n    pass\n\nrex = Dog()\nspot = Dog()\nfriend = rex',
 'arguments': 'class Dog:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n\nrex = Dog("Rex", 3)',
 'age': 'class Dog:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n\nrex = Dog("Rex", 3)\nspot = Dog("Spot", 5)\nprint(spot.age)',
 'battery': 'class Phone:\n    def __init__(self, brand, battery=100):\n        self.brand = brand\n        self.battery = battery\n\np = Phone("Samsung")\nprint(p.battery)',
 'fields': 'class Student:\n    def __init__(self, first_name, last_name):\n        self.first_name = first_name\n        self.last_name = last_name\n        self.full_name = first_name + " " + last_name\n        self.grades = []',
}
for key,ru,uz,answer,hru,huz in CHECKS:
    BLOCKS.append(block(key,'practice',ru,uz,code=PRACTICE_CODES[key],answer=answer,hint_ru=hru,hint_uz=huz))

LESSON = lesson(41,'oop-class-instance','Зачем классы: объект, self и __init__','Klass nega kerak: obyekt, self va __init__',
 'Наглядное введение и последовательный разбор страниц 6–15 вашего документа. Объяснение, код и таблицы вместе.',
 'Ko‘rgazmali kirish va hujjatning 6–15-betlari tartibli tahlili. Tushuntirish, kod va jadvallar birga.',
 'Переменные, функции, словари, списки, параметры по умолчанию. Сегодня не нужны property и сложные иерархии.',
 'O‘zgaruvchi, funksiya, lug‘at, ro‘yxat va standart parametrlar. Bugun property va murakkab iyerarxiyalar kerak emas.',
 'Отличить класс от объекта, назвать атрибуты и методы, написать __init__, объяснить self и исправить четыре частые ошибки.',
 'Klass va obyektni ajratish, atribut va metodni topish, __init__ yozish, selfni tushuntirish va to‘rtta odatiy xatoni tuzatish.',BLOCKS)
