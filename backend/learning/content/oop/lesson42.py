"""Owner-approved second OOP lesson: supplied PDF chapters 4–5, pp.17–26."""
from .common import block, lesson, step

BLOCKS = []
def section(key, ru, uz, code='', output=None, page=17, before=0, **extra):
    item = block(key, 'theory', ru, uz, code=code, output=output)
    item['config'].update(pdf_page=page, **extra)
    if code:
        item['config']['code_after'] = before
    BLOCKS.append(item)

STUDENT = '''class Student:
    school = "IT Academy"

    def __init__(self, name):
        self.name = name'''
PHONE = '''class Phone:
    def __init__(self, brand, battery=100):
        self.brand = brand
        self.battery = battery

    def call(self, minutes):
        used = minutes * 2
        if used > self.battery:
            print("Low battery")
            return
        self.battery -= used
        print(f"{self.brand}: call {minutes} min Battery: {self.battery}%")

    def charge(self):
        self.battery = 100
        print(f"{self.brand} charged")'''
RECTANGLE = '''class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

    def describe(self):
        return f"{self.width}x{self.height}, area {self.area()}"'''

section('intro',
 'Глава 4. Что общее, а что своё\n\nНа прошлом занятии мы создали класс, записали атрибуты через self и разобрали __init__. Теперь различим данные объекта и класса, затем научим объекты действовать. Идём по главам 4–5 документа, страницы 17–26.\n\nАналогия: у учеников одной школы свои имена и возраст, но название школы написано на общей вывеске. Имя удобно хранить в объекте, название школы — в классе.\n\nСегодня: сначала предсказываем результат, потом читаем код и объяснение рядом. В конце — пять коротких проверок и четыре задачи документа с редактором Python.',
 '4-bob. Nima umumiy, nima alohida\n\nO‘tgan darsda klass yaratdik, self orqali atribut yozdik va __init__ni ko‘rdik. Endi obyekt va klass ma’lumotini ajratamiz, keyin obyektlarga amal qo‘shamiz. Hujjatning 4–5-boblari, 17–26-betlari bo‘yicha boramiz.\n\nO‘xshatish: bitta maktab o‘quvchilarining ismi va yoshi alohida, maktab nomi esa umumiy peshlavhada. Ism obyektda, maktab nomi klassda saqlanishi qulay.\n\nBugun: avval natijani taxmin qilamiz, keyin kod va yonidagi izohni o‘qiymiz. Oxirida beshta qisqa tekshiruv va Python muharrirli to‘rtta masala bor.')
section('class-instance',
 'Атрибуты класса и объекта\n\n1. school записан в теле Student, вне __init__. Это атрибут класса: общая настройка.\n\n2. self.name создаётся при инициализации каждого объекта. У a и b разные имена.\n\n3. a.school и b.school читают общую школу из класса. Student.school позволяет явно обратиться к классу.\n\nАтрибут объекта — данные конкретного экземпляра. Атрибут класса — данные самого класса, доступные экземплярам, если у них нет одноимённого атрибута.',
 'Klass va obyekt atributlari\n\n1. school Student tanasida, __init__dan tashqarida yozilgan. Bu klass atributi — umumiy sozlama.\n\n2. self.name har obyektni boshlang‘ich sozlashda yaratiladi. a va b ismlari boshqa.\n\n3. a.school va b.school maktabni klassdan o‘qiydi. Student.school klassga bevosita murojaat qiladi.\n\nObyekt atributi — aniq nusxa ma’lumoti. Klass atributi — klassning ma’lumoti; nusxada shu nomli atribut bo‘lmasa, undan o‘qiladi.',
 STUDENT+'\n\na = Student("Madina")\nb = Student("Timur")\nprint(a.name, a.school)\nprint(b.name, b.school)\nprint(Student.school)', 'Madina IT Academy\nTimur IT Academy\nIT Academy\n')
section('lookup',
 'Где Python ищет school\n\n1. В нашем простом классе Python сначала ищет school в самом a. Там хранится только name.\n\n2. Затем находит school в Student. Поэтому a.school работает, хотя в a.__dict__ этого ключа нет.\n\n3. __dict__ позволяет посмотреть сохранённые атрибуты. Здесь это инструмент наблюдения: редактировать его напрямую не нужно. Если атрибута нет ни в объекте, ни в классе, возникает AttributeError.\n\nУточнение: это правило для обычных атрибутов наших примеров. Дескрипторы и property имеют дополнительные правила; сейчас их не разбираем.',
 'Python schoolni qayerdan izlaydi\n\n1. Oddiy klassimizda Python avval schoolni a obyektidan izlaydi. Unda faqat name saqlangan.\n\n2. Keyin schoolni Studentdan topadi. Shu sabab a.__dict__da bu kalit bo‘lmasa ham a.school ishlaydi.\n\n3. __dict__ saqlangan atributlarni ko‘rsatadi. Uni kuzatish uchun ishlatamiz, bevosita o‘zgartirmaymiz. Atribut obyektda ham, klassda ham topilmasa, AttributeError yuz beradi.\n\nAniqlik: bu misollarimizdagi oddiy atributlar qoidasi. Deskriptor va propertyning qo‘shimcha qoidalari bor; hozir ularni o‘tmaymiz.',
 STUDENT+'\n\na = Student("Madina")\nprint(a.__dict__)\nprint("school" in Student.__dict__)\nprint(a.school)', "{'name': 'Madina'}\nTrue\nIT Academy\n")
section('change-class',
 'Меняем общую вывеску\n\n1. Student.school = "Python School" изменяет атрибут класса.\n\n2. У a и b пока нет собственного school, поэтому оба читают новое значение из Student.\n\n3. Имена не меняются: self.name принадлежит каждому объекту отдельно. Изменение общей настройки не переписывает остальные атрибуты объектов.',
 'Umumiy peshlavhani o‘zgartiramiz\n\n1. Student.school = "Python School" klass atributini o‘zgartiradi.\n\n2. a va bda shaxsiy school yo‘q, shu sabab ikkalasi Studentdan yangi qiymatni o‘qiydi.\n\n3. Ismlar o‘zgarmaydi: self.name har obyektga alohida tegishli. Umumiy sozlamani o‘zgartirish boshqa atributlarni almashtirmaydi.',
 STUDENT+'\n\na = Student("Madina")\nb = Student("Timur")\nStudent.school = "Python School"\nprint(a.school)\nprint(b.school)\nprint(a.name)', 'Python School\nPython School\nMadina\n', page=18)
section('shadow',
 'Ловушка: записали через объект\n\n1. a.school = "New School" создаёт собственный school в a. Класс Student не изменяется.\n\n2. Теперь a читает свой school. Это называют затенением: собственный атрибут закрывает одноимённый атрибут класса.\n\n3. b по-прежнему читает Student.school. Поэтому у двух объектов может получиться разный результат.\n\nПравило для этих примеров: общую настройку меняем через Student.school, собственные данные — через объект. Не путайте присваивание атрибуту с изменением списка: список разберём отдельно.',
 'Ehtiyot bo‘ling: obyekt orqali yozish\n\n1. a.school = "New School" a ichida o‘z schoolini yaratadi. Student klassi o‘zgarmaydi.\n\n2. Endi a o‘z schoolini o‘qiydi. Shaxsiy atribut klassdagi shu nomli atributni berkitadi.\n\n3. b esa Student.schoolni o‘qishda davom etadi. Shu sabab ikki obyektda turli natija chiqadi.\n\nBu misollarda qoida: umumiy sozlamani Student.school orqali, shaxsiy ma’lumotni obyekt orqali o‘zgartiramiz. Atributga qiymat yozish bilan ro‘yxatni o‘zgartirishni aralashtirmang.',
 STUDENT+'\n\na = Student("Madina")\nb = Student("Timur")\nStudent.school = "Python School"\na.school = "New School"\nprint(a.school)\nprint(b.school)\nprint(Student.school)\nprint(a.__dict__)', "New School\nPython School\nPython School\n{'name': 'Madina', 'school': 'New School'}\n",page=18)
section('counter',
 'Счётчик созданных объектов\n\n1. count = 0 хранится в классе. Это один общий счётчик.\n\n2. В __init__ строка Student.count += 1 увеличивает именно его при каждой обычной инициализации нового Student.\n\n3. Три вызова Student(...) дают значение 3. Мы считаем создания, а не количество объектов, которые ещё существуют: удаление объекта счётчик не уменьшает.\n\nВопрос классу: где должна стоять эта строка, чтобы каждое создание прибавляло ровно один?',
 'Yaratilgan obyektlar hisoblagichi\n\n1. count = 0 klassda saqlanadi. Bu bitta umumiy hisoblagich.\n\n2. __init__ ichidagi Student.count += 1 yangi Student odatiy yaratilganda aynan shu hisoblagichni oshiradi.\n\n3. Student(...) uch marta chaqirilsa, natija 3. Hozir mavjud obyektlar emas, yaratilishlar sonini sanaymiz: obyekt o‘chsa hisob kamaymaydi.\n\nSavol: har yaratilishda aynan bir marta qo‘shilishi uchun satr qayerda turishi kerak?',
 '''class Student:
    count = 0

    def __init__(self, name):
        self.name = name
        Student.count += 1

a = Student("Madina")
b = Student("Timur")
c = Student("Ali")
print(Student.count)''','3\n',page=18)
section('wrong-counter',
 'Почему self.count не считает всех\n\n1. self.count += 1 сначала читает self.count. У нового объекта его нет, поэтому берётся 0 из класса.\n\n2. Затем результат 1 записывается в сам объект. Это похоже на self.count = self.count + 1.\n\n3. У a и b получается по одному, а Wrong.count остаётся нулём. Исправление для общего счётчика — Wrong.count += 1.\n\nЗдесь код запускается без исключения, но решает другую задачу. Не всякая ошибка проявляется сообщением Python.',
 'Nega self.count hammani sanamaydi\n\n1. self.count += 1 avval self.countni o‘qiydi. Yangi obyektda u yo‘q, klassdan 0 olinadi.\n\n2. So‘ng 1 natijasi obyektning o‘ziga yoziladi. Bu self.count = self.count + 1ga o‘xshaydi.\n\n3. a va bda bittadan, Wrong.count esa nol bo‘lib qoladi. Umumiy hisoblagich uchun Wrong.count += 1 yozamiz.\n\nKod istisnosiz ishlaydi, ammo boshqa vazifani bajaradi. Har bir xato Python xabari bilan ko‘rinmaydi.',
 '''class Wrong:
    count = 0

    def __init__(self):
        self.count += 1

a = Wrong()
b = Wrong()
print(a.count, b.count)
print(Wrong.count)''','1 1\n0\n',page=19)
section('shared-list',
 'Один список на всех: намеренная ошибка\n\n1. grades = [] выполняется в теле класса. Создаётся один список, а не новый список для каждого Student.\n\n2. a.grades.append(5) сначала находит этот список, затем изменяет его. Это не a.grades = ...: новый атрибут в a не создаётся.\n\n3. b.grades находит тот же список, поэтому у Тимура тоже видна оценка 5. Для личных оценок такое поведение неправильно.\n\nСам общий список не запрещён Python. Ошибка здесь в том, что по условию оценки должны быть отдельными.',
 'Bitta ro‘yxat hammaga: ataylab xato\n\n1. grades = [] klass tanasida bajariladi. Har Student uchun yangi ro‘yxat emas, bitta ro‘yxat yaratiladi.\n\n2. a.grades.append(5) shu ro‘yxatni topib o‘zgartiradi. Bu a.grades = ... emas: a ichida yangi atribut yaratilmaydi.\n\n3. b.grades ham o‘sha ro‘yxatni topadi, Timurda ham 5 ko‘rinadi. Shaxsiy baholar uchun bu noto‘g‘ri.\n\nPython umumiy ro‘yxatni taqiqlamaydi. Bu yerda xato — shart bo‘yicha baholar alohida bo‘lishi kerak.',
 '''class Student:
    grades = []

    def __init__(self, name):
        self.name = name

a = Student("Madina")
b = Student("Timur")
a.grades.append(5)
print(a.grades)
print(b.grades)
print(a.grades is b.grades)''','[5]\n[5]\nTrue\n',page=19)
section('own-list',
 'Исправление: отдельный список в __init__\n\n1. self.grades = [] выполняется при инициализации каждого объекта. Каждый раз создаётся новый список.\n\n2. Добавление через a меняет только оценки Мадины. У Тимура список остаётся пустым.\n\n3. is показывает, что списки — разные объекты. Не нужно копировать оценки из одного студента в другого.\n\nВыбор: имя, баланс, оценки — обычно атрибуты объекта; название школы, общая настройка или счётчик — атрибуты класса. Выбирайте по смыслу данных, а не только по их типу.',
 'Tuzatish: __init__da alohida ro‘yxat\n\n1. self.grades = [] har obyekt boshlang‘ich sozlanganda bajariladi. Har safar yangi ro‘yxat yaratiladi.\n\n2. a orqali qo‘shish faqat Madinaning baholarini o‘zgartiradi. Timurning ro‘yxati bo‘sh qoladi.\n\n3. is ro‘yxatlar boshqa obyektlar ekanini ko‘rsatadi. Baholarni bir talabadan boshqasiga ko‘chirish kerak emas.\n\nTanlash: ism, balans, baholar odatda obyekt atributi; maktab nomi, umumiy sozlama yoki hisoblagich klass atributi. Faqat turiga emas, ma’nosiga qarab tanlang.',
 '''class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

a = Student("Madina")
b = Student("Timur")
a.grades.append(5)
print(a.grades)
print(b.grades)
print(a.grades is b.grades)''','[5]\n[]\nFalse\n',page=20)
# Original owner-requested reminder, after both shadowing and shared-list examples.
section('attribute-choice-memo',
 'Короткая памятка: общее или своё?\n\n1. Правило «95% времени»: почти всё, что вы записываете в __init__ через self., — атрибуты экземпляра. Например, self.name = name сохраняет имя конкретного объекта. «95%» — ориентир для запоминания, а не точная статистика.\n\n2. Исключение — общее для класса: константу, настройку по умолчанию или общий счётчик объявляйте вверху тела класса, вне методов, без self. Это атрибут класса. Такая «глобальная константа» относится к классу, а не ко всей программе; Python не запрещает её изменить.\n\nПеред созданием атрибута спросите: «Это общее правило для класса или личные данные каждого объекта?»\n\nЛичные данные — атрибут экземпляра: self.name, self.score, self.color. Обычно задаём их в __init__. Даже если у двух учеников одинаковое имя, каждый хранит своё значение.\n\nОбщее правило — атрибут класса: school, общая настройка или счётчик созданных объектов. Записываем в теле класса, вне методов. Общую настройку меняем явно через Student.school.\n\nВ примере имена принадлежат a и b отдельно, а школу оба читают из Student. Важно: a.school = ... создаст личное значение и не изменит школу у остальных. Личные списки оценок создаём через self.grades = [] в __init__, чтобы они не стали общими.',
 'Qisqa eslatma: umumiymi yoki shaxsiymi?\n\n1. «95% hollarda» qoidasi: __init__da self. orqali yozadigan deyarli barcha ma’lumotlaringiz — nusxa atributlari. Masalan, self.name = name aniq obyektning ismini saqlaydi. «95%» — eslab qolish uchun qoida, aniq statistika emas.\n\n2. Istisno — klass uchun umumiy ma’lumot: konstanta, standart sozlama yoki umumiy hisoblagichni klass tanasining yuqorisida, metodlardan tashqarida, selfsiz e’lon qiling. Bu klass atributi. Bunday «global konstanta» butun dasturga emas, klassga tegishli; Python uni o‘zgartirishni taqiqlamaydi.\n\nAtribut yaratishdan oldin so‘rang: «Bu klass uchun umumiy qoidami yoki har bir obyektning shaxsiy ma’lumotimi?»\n\nShaxsiy ma’lumot — nusxa atributi: self.name, self.score, self.color. Odatda __init__da beramiz. Ikki o‘quvchining ismi bir xil bo‘lsa ham, har biri o‘z qiymatini saqlaydi.\n\nUmumiy qoida — klass atributi: school, umumiy sozlama yoki yaratilgan obyektlar hisoblagichi. Klass tanasida, metodlardan tashqarida yozamiz. Umumiy sozlamani Student.school orqali aniq o‘zgartiramiz.\n\nMisolda a va bning ismlari alohida, maktabni esa ikkalasi Studentdan o‘qiydi. Muhim: a.school = ... shaxsiy qiymat yaratadi va boshqalarning maktabini o‘zgartirmaydi. Shaxsiy baholar ro‘yxati umumiy bo‘lib qolmasligi uchun __init__da self.grades = [] yaratamiz.',
 STUDENT+'\n\na = Student("Madina")\nb = Student("Timur")\nStudent.school = "Python School"\nprint(a.name, a.school)\nprint(b.name, b.school)',
 'Madina Python School\nTimur Python School\n')
BLOCKS[-1]['config'].pop('pdf_page')  # Added explanation, not a quotation from PDF.

section('attributes-recap',
 'Перед методами: проверьте понимание\n\nОбъясните своими словами: почему Student.school изменяет общее значение, a.school = ... создаёт личное, а a.grades.append(...) может изменить общий список?\n\nОбъекты уже хранят данные. Теперь научим их действовать: звонить, заряжаться, считать площадь. В задачах главы 4 нужно написать Car со счётчиком и исправить общий список у Team. Ссылка на все задания этого урока есть в конце теории.',
 'Metodlardan oldin: tushunganingizni tekshiring\n\nO‘z so‘zingiz bilan ayting: nega Student.school umumiy qiymatni o‘zgartiradi, a.school = ... shaxsiy atribut yaratadi, a.grades.append(...) esa umumiy ro‘yxatni o‘zgartirishi mumkin?\n\nObyektlar ma’lumot saqlay oladi. Endi ularga qo‘ng‘iroq, zaryadlash, yuzani hisoblashni o‘rgatamiz. 4-bob masalalarida hisoblagichli Car yozish va Team umumiy ro‘yxatini tuzatish kerak. Darsning barcha masalalariga havola nazariya oxirida.',page=21)
section('methods-intro',
 'Глава 5. Методы: что объект умеет делать\n\nАтрибуты — существительные: бренд, заряд, ширина. Методы — глаголы: позвонить, зарядить, посчитать.\n\nМетод — функция внутри класса. В наших примерах он получает self и работает с данными конкретного объекта. Параметр minutes — длительность одного вызова, а self.battery — состояние телефона между вызовами.\n\nТелефон тратит 2% заряда за минуту. Если заряда не хватает, печатает сообщение и не меняет батарею. Это учебная модель: используем положительные минуты и не добавляем сложную проверку типов.',
 '5-bob. Metodlar: obyekt nima qila oladi\n\nAtributlar — otlar: brend, zaryad, kenglik. Metodlar — fe’llar: qo‘ng‘iroq qilish, zaryadlash, hisoblash.\n\nMetod — klass ichidagi funksiya. Misollarimizda selfni olib, aniq obyekt ma’lumoti bilan ishlaydi. minutes bitta chaqiruv davomiyligi, self.battery esa chaqiruvlar orasida saqlanadigan telefon holati.\n\nTelefon bir daqiqada 2% zaryad sarflaydi. Zaryad yetmasa xabar chiqaradi va batareyani o‘zgartirmaydi. Bu o‘quv modeli: musbat daqiqalar olamiz, murakkab tur tekshiruvini qo‘shmaymiz.',page=22)
section('phone-methods',
 'Телефон звонит и заряжается\n\n1. __init__ сохраняет бренд и начальный заряд. p начинается с 30%.\n\n2. call(10) вычисляет used = 20. Заряда хватает, self.battery уменьшается до 10.\n\n3. Второй call(10) требует 20 при оставшихся 10. Сообщение и ранний return останавливают метод до изменения батареи.\n\n4. charge() присваивает 100. Следующий call(10) оставляет 80. Каждый вызов видит текущее состояние, а не начальные 30.\n\nВ этом примере методы печатают сообщения для наблюдения. Ниже отдельно сравним печать и возвращаемое значение.',
 'Telefon qo‘ng‘iroq qiladi va zaryadlanadi\n\n1. __init__ brend va boshlang‘ich zaryadni saqlaydi. p 30% bilan boshlaydi.\n\n2. call(10) used = 20ni hisoblaydi. Zaryad yetadi, self.battery 10gacha kamayadi.\n\n3. Ikkinchi call(10) qolgan 10dan 20 talab qiladi. Xabar va erta return batareyani o‘zgartirishdan oldin metodni to‘xtatadi.\n\n4. charge() 100 yozadi. Keyingi call(10) 80 qoldiradi. Har chaqiruv boshlang‘ich 30ni emas, hozirgi holatni ko‘radi.\n\nBu misolda metodlar kuzatish uchun xabar chiqaradi. Pastda chop etish bilan qiymat qaytarishni alohida solishtiramiz.',
 PHONE+'\n\np = Phone("Samsung", 30)\np.call(10)\np.call(10)\np.charge()\np.call(10)', 'Samsung: call 10 min Battery: 10%\nLow battery\nSamsung charged\nSamsung: call 10 min Battery: 80%\n',page=22)
section('bound-method',
 'Как p попадает в self\n\n1. При p.call(5) Python находит метод класса и связывает его с p. Объект передаётся первым аргументом автоматически.\n\n2. Для нашего обычного метода Phone.call(p, 5) — явная форма того же действия. В повседневном коде используйте p.call(5).\n\n3. В примере два вызова идут последовательно: 80 → 70 → 60. Они выполняются по одному разу, поэтому конечный заряд 60.\n\nЗачем self: метод call описан один раз в классе, а телефонов много. self указывает, данные какого телефона менять.',
 'p qanday qilib selfga keladi\n\n1. p.call(5)da Python klass metodini topib p bilan bog‘laydi. Obyekt birinchi argument sifatida avtomatik uzatiladi.\n\n2. Oddiy metodimiz uchun Phone.call(p, 5) — shu amalning aniq yozilgan ko‘rinishi. Odatdagi kodda p.call(5) ishlating.\n\n3. Ikki chaqiruv ketma-ket bajariladi: 80 → 70 → 60. Har biri bir marta ishlaydi, oxirgi zaryad 60.\n\nself nega kerak: call klassda bir marta yozilgan, telefonlar esa ko‘p. self qaysi telefon ma’lumotini o‘zgartirishni ko‘rsatadi.',
 PHONE+'\n\np = Phone("Samsung", 80)\np.call(5)\nPhone.call(p, 5)\nprint(p.battery)', 'Samsung: call 5 min Battery: 70%\nSamsung: call 5 min Battery: 60%\n60\n',page=23)
BLOCKS.append(block('trace','visualization',
 'Проследим заряд по шагам\n\nЭто пошаговая схема тех же вызовов Phone, а не ещё одна программа. Нажимайте следующий шаг и заранее называйте заряд. При отказе значение остаётся прежним.',
 'Zaryadni qadamma-qadam kuzatamiz\n\nBu yana bir dastur emas, o‘sha Phone chaqiruvlarining sxemasi. Keyingi qadamni bosishdan oldin zaryadni ayting. Rad etilganda qiymat o‘zgarmaydi.',steps=[
 step('p создан','p yaratildi','Начальный заряд 30%.','Boshlang‘ich zaryad 30%.',[('p',{'brand':'Samsung','battery':'30'})]),
 step('p.call(10)','p.call(10)','20% потрачено, осталось 10%.','20% sarflandi, 10% qoldi.',[('p',{'brand':'Samsung','battery':'10'})]),
 step('Повторный звонок','Takroriy qo‘ng‘iroq','Заряда не хватает: return до изменения. Осталось 10%.','Zaryad yetmaydi: o‘zgartirishdan oldin return. 10% qoldi.',[('p',{'brand':'Samsung','battery':'10'})]),
 step('p.charge()','p.charge()','Заряд снова 100%.','Zaryad yana 100%.',[('p',{'brand':'Samsung','battery':'100'})]),
 step('p.call(10) после зарядки','Zaryadlangach p.call(10)','100 − 20 = 80%.','100 − 20 = 80%.',[('p',{'brand':'Samsung','battery':'80'})]),
]))
section('rectangle',
 'Метод вызывает другой метод\n\n1. area() возвращает ширину × высоту, perimeter() — удвоенную сумму сторон. Они читают одни данные, но вычисляют разные результаты.\n\n2. is_square() возвращает True или False. Для 3 и 4 ответ False.\n\n3. describe() вызывает self.area(). Это тот же объект r: метод использует его ширину и высоту.\n\n4. Внутри класса пишем self.area(), а не просто area(). Иначе Python ищет отдельную функцию с таким именем.',
 'Metod boshqa metodni chaqiradi\n\n1. area() kenglik × balandlikni, perimeter() tomonlar yig‘indisining ikki baravarini qaytaradi. Ma’lumot bir xil, natijalar boshqa.\n\n2. is_square() True yoki False qaytaradi. 3 va 4 uchun javob False.\n\n3. describe() self.area()ni chaqiradi. Bu o‘sha r obyekti: uning kengligi va balandligi ishlatiladi.\n\n4. Klass ichida shunchaki area() emas, self.area() yozamiz. Aks holda Python shu nomli alohida funksiyani izlaydi.',
 RECTANGLE+'\n\nr = Rectangle(3, 4)\nprint(r.area())\nprint(r.perimeter())\nprint(r.is_square())\nprint(r.describe())','12\n14\nFalse\n3x4, area 12\n',page=23)
section('return-print',
 'return возвращает, print показывает\n\n1. area_print() показывает 12, но не возвращает вычисленную area. Поэтому printed получает None. Саму переменную printed создать можно, но складывать её как число нельзя.\n\n2. area() возвращает число. Его можно сохранить, сложить с другой areaю, сравнить или вывести.\n\n3. Две площади 12 и 4 дают total = 16. Вызов print(total) расположен снаружи класса.\n\nПравило: если метод вычисляет значение для дальнейшей работы, используйте return. print нужен, когда хотите показать сообщение; он не заменяет возврат.',
 'return qaytaradi, print ko‘rsatadi\n\n1. area_print() 12ni ko‘rsatadi, ammo hisoblangan yuzani qaytarmaydi. Shu sabab printed None oladi. printed o‘zgaruvchisini yaratish mumkin, ammo uni number kabi qo‘shib bo‘lmaydi.\n\n2. area() number qaytaradi. Uni saqlash, boshqa yuzaga qo‘shish, solishtirish yoki chiqarish mumkin.\n\n3. 12 va 4 yuzalari total = 16 beradi. print(total) klass tashqarisida.\n\nQoida: metod keyingi ish uchun qiymat hisoblasa, return ishlating. print xabarni ko‘rsatish uchun kerak; qiymat qaytarishni almashtirmaydi.',
 '''class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area_print(self):
        print(self.width * self.height)

    def area(self):
        return self.width * self.height

r1 = Rectangle(3, 4)
r2 = Rectangle(2, 2)
printed = r1.area_print()
print(printed)
total = r1.area() + r2.area()
print(total)''','12\nNone\n16\n',page=24)
section('missing-parentheses',
 'Ошибка 1. Метод без скобок\n\n1. r.area — сам связанный метод. Здесь вычисление ещё не началось.\n\n2. r.area() — вызов: выполняется тело метода и возвращается площадь 12.\n\n3. callable(r.area) подтверждает, что метод можно вызвать. Мы используем его вместо вывода технического адреса, который меняется при каждом запуске.\n\nКогда ожидаете результат вычисления, проверьте круглые скобки после имени метода.',
 '1-xato. Metod qavssiz\n\n1. r.area — bog‘langan metodning o‘zi. Hisoblash hali boshlanmagan.\n\n2. r.area() — chaqiruv: metod tanasi bajariladi va 12 yuza qaytadi.\n\n3. callable(r.area) metodni chaqirish mumkinligini ko‘rsatadi. Har ishga tushganda o‘zgaradigan texnik manzil o‘rniga shu tekshiruvni ishlatamiz.\n\nHisob natijasini kutayotgan bo‘lsangiz, metod nomidan keyingi yumaloq qavsni tekshiring.',
 RECTANGLE+'\n\nr = Rectangle(3, 4)\nprint(callable(r.area))\nprint(r.area())','True\n12\n',page=24)
section('missing-self',
 'Ошибка 2. Забыли self в определении\n\n1. r.area() автоматически передаёт r первым аргументом.\n\n2. В def area(): нет параметра, который его примет. Поэтому возникает TypeError до выполнения return.\n\n3. Исправьте определение на def area(self):. Сам вызов r.area() менять не нужно. В примере исключение перехвачено, чтобы показать его тип без длинной трассировки.',
 '2-xato. Ta’rifda self unutilgan\n\n1. r.area() rni birinchi argument sifatida avtomatik uzatadi.\n\n2. def area():da uni oladigan parametr yo‘q. Shu sabab return bajarilishidan oldin TypeError yuz beradi.\n\n3. Ta’rifni def area(self):ga tuzating. r.area() chaqiruvini o‘zgartirmang. Misolda uzun traceback o‘rniga istisno turi ko‘rsatiladi.',
 '''class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area():
        return 0

try:
    Rectangle(3, 4).area()
except TypeError:
    print("TypeError")''','TypeError\n',page=25)
section('missing-self-call',
 'Ошибка 3. Забыли self. при вызове\n\n1. describe() пишет area() без self. Python ищет обычное имя функции, а не метод текущего объекта. В этом примере такого имени нет.\n\n2. Получаем NameError. Исправление: return self.area(). Метод area уже описан в классе.\n\n3. Не путайте две ошибки: def area(self) принимает объект, а self.area() вызывает метод этого объекта.',
 '3-xato. Chaqiruvda self. unutilgan\n\n1. describe() ichida selfsiz area() yozilgan. Python joriy obyekt metodini emas, oddiy funksiya nomini izlaydi. Misolda bu nom yo‘q.\n\n2. NameError chiqadi. Tuzatish: return self.area(). area metodi klassda allaqachon yozilgan.\n\n3. Ikki joyni farqlang: def area(self) obyektni qabul qiladi, self.area() esa shu obyekt metodini chaqiradi.',
 '''class Rectangle:
    def area(self):
        return 12

    def describe(self):
        return area()

try:
    Rectangle().describe()
except NameError:
    print("NameError")''','NameError\n',page=25)
section('wrap-up',
 'Закрепляем главы 4–5\n\nТеперь вы различаете общее и личное состояние, умеете вызывать методы, менять атрибуты и возвращать результат. Сначала пройдите пять коротких проверок во вкладке «Практика». Затем откройте задачи документа: Car, Team, Counter и Student.\n\nВ задачах даны условия и код «Проверь себя». Реализацию класса пишете сами; только у первой задачи есть каркас и подсказка. Остальные редакторы пустые.\n\nНа следующем занятии перейдём к __str__ и взаимодействию объектов. Не добавляем их в сегодняшний урок, чтобы сначала уверенно освоить обычные атрибуты и методы.',
 '4–5-boblarni mustahkamlaymiz\n\nEndi umumiy va shaxsiy holatni ajratasiz, metod chaqirasiz, atributni o‘zgartirasiz va natija qaytarasiz. Avval «Amaliyot»dagi beshta qisqa tekshiruvdan o‘ting. Keyin hujjat masalalarini oching: Car, Team, Counter va Student.\n\nMasalalarda shart va «O‘zingizni tekshiring» kodi berilgan. Klassni o‘zingiz yozasiz; faqat birinchi masalada karkas va maslahat bor. Qolgan muharrirlar bo‘sh.\n\nKeyingi darsda __str__ va obyektlar hamkorligiga o‘tamiz. Avval oddiy atribut va metodlarni mustahkam o‘zlashtiramiz.',page=26,task_slug='oop-lesson-42-tasks')

for key,ru,uz,code,answer,hru,huz in [
 ('check-shadow','Общий атрибут или личный?\n\nКакое число выведет последняя строка?','Umumiy yoki shaxsiy atribut?\n\nOxirgi satr qaysi sonni chiqaradi?', '''class Box:
    size = 4

a = Box()
b = Box()
a.size = 9
print(b.size)''','4','Изменение a.size не меняет Box.size.','a.size yozuvi Box.sizeni o‘zgartirmaydi.'),
 ('check-count','Сколько созданий?\n\nВведите значение Student.count.','Nechta yaratilish?\n\nStudent.count qiymatini kiriting.', '''class Student:
    count = 0

    def __init__(self):
        Student.count += 1

a = Student()
b = Student()
friend = a
print(Student.count)''','2','friend = a не вызывает Student().','friend = a Student()ni chaqirmaydi.'),
 ('check-list','Чей список?\n\nСколько элементов в b.grades после добавления?','Ro‘yxat kimniki?\n\nQo‘shilgach b.gradesda nechta element bor?', '''class Student:
    def __init__(self):
        self.grades = []

a = Student()
b = Student()
a.grades.append(5)
print(len(b.grades))''','0','При каждом __init__ создаётся отдельный список.','Har __init__da alohida ro‘yxat yaratiladi.'),
 ('check-state','Состояние после двух вызовов\n\nКакое значение выведет print?','Ikki chaqiruvdan keyingi holat\n\nprint qaysi qiymatni chiqaradi?', '''class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

c = Counter()
c.increment()
c.increment()
print(c.value)''','2','Каждый вызов прибавляет один к тому же объекту.','Har chaqiruv o‘sha obyektga bir qo‘shadi.'),
 ('check-return','Используем возвращённое число\n\nВведите результат последней строки.','Qaytgan sondan foydalanamiz\n\nOxirgi satr natijasini kiriting.', '''class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

r = Rectangle(3, 4)
print(r.area() + 5)''','17','area() возвращает 12, затем прибавляется 5.','area() 12 qaytaradi, keyin 5 qo‘shiladi.'),
]:
    BLOCKS.append(block(key,'practice',ru,uz,code=code,answer=answer,hint_ru=hru,hint_uz=huz))

LESSON = lesson(42,'oop-methods-state','Атрибуты и методы','Atributlar va metodlar',
 'Главы 4–5 документа: общие и личные атрибуты, методы, состояние объекта и return.',
 'Hujjatning 4–5-boblari: umumiy va shaxsiy atributlar, metodlar, obyekt holati va return.',
 'Урок 41: класс, объект, self, __init__. Функции, условия, списки и исключения уже изучены.',
 '41-dars: klass, obyekt, self, __init__. Funksiya, shart, ro‘yxat va istisnolar o‘tilgan.',
 'Различать атрибуты класса и объекта; исправлять общий список; писать методы, меняющие состояние; возвращать и использовать результат.',
 'Klass va obyekt atributlarini ajratish; umumiy ro‘yxatni tuzatish; holatni o‘zgartiruvchi metod yozish; natijani qaytarib ishlatish.',BLOCKS)
