"""Compact reference to the five approved OOP lessons, not a new curriculum."""
from .common import block
ENTRIES=[]
def entry(key,title,ru,uz,hint_ru,hint_uz,code,output,lesson):
    item=block(key,'theory',title+'\n'+ru,title+'\n'+uz,code=code,output=output,hint_ru=hint_ru,hint_uz=hint_uz)
    item['config']['lesson_slug']=lesson
    ENTRIES.append(item)
L41='oop-class-instance';L42='oop-methods-state';L43='oop-encapsulation-composition';L44='oop-inheritance';L45='oop-shop-project'
entry('basics-class','class · Dog()',
 'Класс (чертёж) описывает, какими будут объекты. Dog() (вызов класса) создаёт новый объект по этому чертежу.',
 'Klass (chizma) obyektlar qanday bo‘lishini tasvirlaydi. Dog() (klassni chaqirish) shu chizma bo‘yicha yangi obyekt yaratadi.',
 'rex = Dog() и spot = Dog() — два разных объекта, поэтому rex is spot даёт False. pass ставим, пока в классе ничего нет. Запомните: каждый вызов Dog() — новый объект.',
 'rex = Dog() va spot = Dog() — ikki xil obyekt, shuning uchun rex is spot False beradi. Klassda hali hech narsa bo‘lmasa, pass yozamiz. Eslab qoling: har bir Dog() chaqiruvi — yangi obyekt.',
 '''class Dog:
    pass

rex = Dog()
spot = Dog()
print(rex is spot)''','False\n',L41)
entry('basics-init','__init__',
 '__init__ (заполнение нового объекта) получает значения и записывает их в объект через self.',
 '__init__ (yangi obyektni to‘ldirish) qiymatlarni oladi va ularni self orqali obyektga yozadi.',
 'Student("Madina", 20): Python создаёт пустой объект, вызывает __init__, и тот записывает self.name = "Madina", self.age = 20. Запомните: __init__ только заполняет объект, return в нём не пишем.',
 'Student("Madina", 20): Python bo‘sh obyekt yaratadi, __init__ ni chaqiradi, u self.name = "Madina", self.age = 20 deb yozadi. Eslab qoling: __init__ faqat obyektni to‘ldiradi, unda return yozmaymiz.',
 '''class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s = Student("Madina", 20)
print(s.name, s.age)''','Madina 20\n',L41)
entry('basics-self','self',
 'Метод (функция внутри класса) работает с данными своего объекта. self (тот объект, у которого вызвали метод) — первый параметр каждого метода.',
 'Metod (klass ichidagi funksiya) o‘z obyektining ma’lumotlari bilan ishlaydi. self (metod chaqirilgan obyekt) — har bir metodning birinchi parametri.',
 'В a.rename("Aziz") Python сам подставляет a вместо self, поэтому меняется только a.name, а b.name остаётся "Timur". Запомните: name — то, что передали в скобках, self.name — то, что хранится в объекте.',
 'a.rename("Aziz") da Python self o‘rniga o‘zi a ni qo‘yadi, shuning uchun faqat a.name o‘zgaradi, b.name esa "Timur" bo‘lib qoladi. Eslab qoling: name — qavsda berilgan qiymat, self.name — obyektda saqlangan qiymat.',
 '''class Student:
    def __init__(self, name):
        self.name = name

    def rename(self, name):
        self.name = name

a = Student("Ali")
b = Student("Timur")
a.rename("Aziz")
print(a.name)
print(b.name)''','Aziz\nTimur\n',L41)
entry('basics-default','battery=100',
 'Значение по умолчанию (battery=100) берётся, если при создании объекта его не передали.',
 'Standart qiymat (battery=100) obyekt yaratilganda u berilmasa ishlatiladi.',
 'Phone("Samsung") — батарею не передали, поэтому battery = 100. Phone("Xiaomi", 40) — передали, поэтому 40. self.is_on = False записан прямо в __init__: каждый телефон сначала выключен. Запомните: параметры со значением по умолчанию пишем в конце.',
 'Phone("Samsung") — batareya berilmadi, shuning uchun battery = 100. Phone("Xiaomi", 40) — berildi, shuning uchun 40. self.is_on = False to‘g‘ridan-to‘g‘ri __init__ da yozilgan: har bir telefon avval o‘chiq. Eslab qoling: standart qiymatli parametrlar oxirida yoziladi.',
 '''class Phone:
    def __init__(self, brand, battery=100):
        self.brand = brand
        self.battery = battery
        self.is_on = False

print(Phone("Samsung").battery)
print(Phone("Xiaomi", 40).battery)
print(Phone("Samsung").is_on)''','100\n40\nFalse\n',L41)
entry('basics-reference','a = b · is',
 'b = a (ещё одно имя) не делает копию: a и b указывают на один и тот же объект.',
 'b = a (yana bitta nom) nusxa yaratmaydi: a va b bitta obyektni ko‘rsatadi.',
 'Меняем b.value на 20 — и a.value тоже 20, потому что объект один. a is b даёт True. Запомните: новый объект создаёт только вызов класса Box(...).',
 'b.value ni 20 qilamiz — a.value ham 20, chunki obyekt bitta. a is b True beradi. Eslab qoling: yangi obyektni faqat Box(...) chaqiruvi yaratadi.',
 '''class Box:
    def __init__(self, value):
        self.value = value

a = Box(10)
b = a
b.value = 20
print(a.value)
print(a is b)''','20\nTrue\n',L41)
entry('attributes-instance','self.name · self.grades',
 'Атрибут объекта (self.name, self.grades) — данные, которые есть только у этого объекта.',
 'Obyekt atributi (self.name, self.grades) — faqat shu obyektda bo‘lgan ma’lumot.',
 'self.grades = [] стоит внутри __init__, поэтому у каждого студента свой список: оценка одного не попадает к другому. Запомните: личные списки создаём в __init__.',
 'self.grades = [] __init__ ichida turibdi, shuning uchun har bir talabaning o‘z ro‘yxati bor: birining bahosi boshqasiga tushmaydi. Eslab qoling: shaxsiy ro‘yxatlar __init__ da yaratiladi.',
 '''class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

a = Student("Madina")
b = Student("Timur")
a.grades.append(5)
print(a.grades)
print(b.grades)''','[5]\n[]\n',L42)
entry('attributes-class','Student.school',
 'Атрибут класса (school = ... в теле класса) — одно общее значение для всех объектов.',
 'Klass atributi (klass tanasidagi school = ...) — barcha obyektlar uchun bitta umumiy qiymat.',
 'У a и b нет своего school, поэтому Python берёт его из класса. Меняем Student.school — и оба печатают "Python School". Запомните: общее значение меняем через имя класса.',
 'a va b da o‘z school i yo‘q, shuning uchun Python uni klassdan oladi. Student.school ni o‘zgartiramiz — ikkalasi ham "Python School" chiqaradi. Eslab qoling: umumiy qiymat klass nomi orqali o‘zgartiriladi.',
 '''class Student:
    school = "IT Academy"

    def __init__(self, name):
        self.name = name

a = Student("Madina")
b = Student("Timur")
Student.school = "Python School"
print(a.school)
print(b.school)''','Python School\nPython School\n',L42)
entry('attributes-shadow','a.school = ...',
 'a.school = ... (запись через объект) создаёт свой school только у a. Общий school в классе не меняется.',
 'a.school = ... (obyekt orqali yozish) faqat a da o‘z school ini yaratadi. Klassdagi umumiy school o‘zgarmaydi.',
 'После записи a видит свой "New School", а b и Student по-прежнему видят "IT Academy". Запомните: Python сначала ищет атрибут в объекте, потом в классе.',
 'Yozgandan keyin a o‘zining "New School" ini ko‘radi, b va Student esa avvalgidek "IT Academy" ni ko‘radi. Eslab qoling: Python atributni avval obyektda, keyin klassda qidiradi.',
 '''class Student:
    school = "IT Academy"

a = Student()
b = Student()
a.school = "New School"
print(a.school)
print(b.school)
print(Student.school)''','New School\nIT Academy\nIT Academy\n',L42)
entry('attributes-count','Student.count += 1',
 'Общий счётчик (count в классе) увеличиваем через имя класса: Student.count += 1.',
 'Umumiy hisoblagich (klassdagi count) klass nomi orqali oshiriladi: Student.count += 1.',
 'Student() вызвали два раза — count = 2. friend = a новый объект не создаёт, поэтому счётчик не растёт. Запомните: self.count += 1 создал бы личный count у объекта, а общий остался бы 0.',
 'Student() ikki marta chaqirildi — count = 2. friend = a yangi obyekt yaratmaydi, shuning uchun hisoblagich oshmaydi. Eslab qoling: self.count += 1 obyektda shaxsiy count yaratardi, umumiysi esa 0 bo‘lib qolardi.',
 '''class Student:
    count = 0

    def __init__(self):
        Student.count += 1

a = Student()
b = Student()
friend = a
print(Student.count)''','2\n',L42)
entry('methods-call','def method(self, value)',
 'Метод (функция внутри класса) работает с данными своего объекта через self.',
 'Metod (klass ichidagi funksiya) self orqali o‘z obyektining ma’lumoti bilan ishlaydi.',
 'Каждый c.increment() добавляет 1 к c.value. Значение хранится в объекте, поэтому после двух вызовов там 2. Запомните: без скобок метод не выполняется.',
 'Har bir c.increment() c.value ga 1 qo‘shadi. Qiymat obyektda saqlanadi, shuning uchun ikki chaqiruvdan keyin u yerda 2. Eslab qoling: qavssiz metod bajarilmaydi.',
 '''class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

c = Counter()
c.increment()
c.increment()
print(c.value)''','2\n',L42)
entry('methods-return','return · print',
 'return (отдать результат) возвращает значение туда, где вызвали метод. print только показывает текст на экране.',
 'return (natijani qaytarish) qiymatni metod chaqirilgan joyga qaytaradi. print esa faqat ekranga matn chiqaradi.',
 'r.area() вернул 12, мы сохранили его в result и посчитали result + 5 = 17. Если бы area только печатал, result был бы None. Запомните: нужен результат дальше — пишите return.',
 'r.area() 12 ni qaytardi, biz uni result ga saqladik va result + 5 = 17 ni hisobladik. Agar area faqat chop etganida, result None bo‘lardi. Eslab qoling: natija keyin kerak bo‘lsa — return yozing.',
 '''class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

r = Rectangle(3, 4)
result = r.area()
print(result)
print(result + 5)''','12\n17\n',L42)
entry('methods-str','__str__',
 '__str__ (текст объекта) — что покажет print(b) вместо <__main__.Book object ...>.',
 '__str__ (obyekt matni) — print(b) <__main__.Book object ...> o‘rniga nima ko‘rsatishi.',
 'print(b) и f"Read: {b}" сами вызывают __str__ и берут его строку. Запомните: в __str__ пишем return строки, а не print.',
 'print(b) va f"Read: {b}" o‘zlari __str__ ni chaqirib, uning satrini oladi. Eslab qoling: __str__ da print emas, satrni return qilamiz.',
 '''class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"«{self.title}», {self.author}"

b = Book("Small Book", "Sam")
print(b)
print(f"Read: {b}")''','«Small Book», Sam\nRead: «Small Book», Sam\n',L43)
entry('composition-list','self.songs = [] · add(song)',
 'Композиция («имеет»): объект хранит внутри себя другие объекты. Плейлист имеет песни.',
 'Kompozitsiya («ega»): obyekt o‘z ichida boshqa obyektlarni saqlaydi. Pleylist qo‘shiqlarga ega.',
 'p.add(Song(60)) кладёт песню в список self.songs. total_seconds проходит по списку и складывает song.seconds: 60 + 90 = 150. Запомните: пустой плейлист даёт 0.',
 'p.add(Song(60)) qo‘shiqni self.songs ro‘yxatiga qo‘yadi. total_seconds ro‘yxatni aylanib song.seconds ni qo‘shadi: 60 + 90 = 150. Eslab qoling: bo‘sh pleylist 0 beradi.',
 '''class Song:
    def __init__(self, seconds):
        self.seconds = seconds


class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def total_seconds(self):
        total = 0
        for song in self.songs:
            total += song.seconds
        return total

p = Playlist()
p.add(Song(60))
p.add(Song(90))
print(p.total_seconds())''','150\n',L43)
entry('composition-pair','(product, quantity)',
 'Пара (product, quantity) — товар и сколько штук. Цикл for product, quantity in items сразу разбирает пару на две переменные.',
 '(product, quantity) jufti — mahsulot va necha dona. for product, quantity in items sikli juftni darhol ikki o‘zgaruvchiga ajratadi.',
 'Считаем: 100 × 2 = 200, 50 × 3 = 150, всего 350. Это обычный кортеж, отдельный класс для пары не нужен. Запомните: цена × количество — стоимость одной строки корзины.',
 'Hisoblaymiz: 100 × 2 = 200, 50 × 3 = 150, jami 350. Bu oddiy kortej, juft uchun alohida klass kerak emas. Eslab qoling: narx × miqdor — savatning bitta qatori qiymati.',
 '''class Product:
    def __init__(self, price):
        self.price = price

items = [(Product(100), 2), (Product(50), 3)]
total = 0
for product, quantity in items:
    total += product.price * quantity
print(total)''','350\n',L43)
entry('rules-price','set_price(price)',
 'set_price (метод с проверкой) сначала проверяет цену и только потом записывает её в объект.',
 'set_price (tekshiruvli metod) avval narxni tekshiradi, keyin uni obyektga yozadi.',
 'set_price(0) не проходит проверку и вызывает ValueError, а цена остаётся 10000. __init__ тоже вызывает set_price, поэтому плохую цену нельзя задать и при создании. Запомните: меняем цену только через set_price, а не через p.price = ...',
 'set_price(0) tekshiruvdan o‘tmaydi va ValueError chiqaradi, narx esa 10000 bo‘lib qoladi. __init__ ham set_price ni chaqiradi, shuning uchun yomon narxni yaratishda ham berib bo‘lmaydi. Eslab qoling: narx faqat set_price orqali o‘zgartiriladi, p.price = ... orqali emas.',
 '''class Product:
    def __init__(self, price):
        self.set_price(price)

    def set_price(self, price):
        if price <= 0:
            raise ValueError("Price must be positive")
        self.price = price

p = Product(10000)
try:
    p.set_price(0)
except ValueError:
    print("ValueError")
print(p.price)''','ValueError\n10000\n',L43)
entry('inheritance-parent','class Dog(Animal)',
 'Наследование (class Dog(Animal)): Dog получает всё, что есть в Animal. Собака является животным.',
 'Vorislik (class Dog(Animal)): Dog Animal dagi hamma narsani oladi. It — hayvon.',
 'В Dog только pass, но rex.sleep() работает: Python не нашёл sleep в Dog и взял его из Animal. isinstance(rex, Animal) даёт True. Запомните: общее пишем в родителе один раз.',
 'Dog da faqat pass, lekin rex.sleep() ishlaydi: Python sleep ni Dog da topmadi va Animal dan oldi. isinstance(rex, Animal) True beradi. Eslab qoling: umumiy narsa otada bir marta yoziladi.',
 '''class Animal:
    def __init__(self, name):
        self.name = name

    def sleep(self):
        return f"{self.name} sleeps"


class Dog(Animal):
    pass

rex = Dog("Rex")
print(rex.sleep())
print(isinstance(rex, Animal))''','Rex sleeps\nTrue\n',L44)
entry('inheritance-super','super().__init__(...)',
 'super().__init__(name) (вызвать __init__ родителя) — родитель записывает name, наследник добавляет своё.',
 'super().__init__(name) (otaning __init__ ini chaqirish) — ota name ni yozadi, voris o‘zinikini qo‘shadi.',
 'Dog("Rex", "shepherd"): сначала Animal записывает self.name, потом Dog записывает self.breed. Всё хранится в одном объекте. Запомните: self в super().__init__(...) не передаём.',
 'Dog("Rex", "shepherd"): avval Animal self.name ni yozadi, keyin Dog self.breed ni yozadi. Hammasi bitta obyektda saqlanadi. Eslab qoling: super().__init__(...) ga self berilmaydi.',
 '''class Animal:
    def __init__(self, name):
        self.name = name


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

rex = Dog("Rex", "shepherd")
print(rex.name, rex.breed)''','Rex shepherd\n',L44)
entry('inheritance-override','override · super().info()',
 'Переопределение (свой метод с тем же именем) заменяет метод родителя. super().info() позволяет взять ответ родителя и дополнить его.',
 'Qayta yozish (xuddi shu nomli o‘z metodi) ota metodini almashtiradi. super().info() ota javobini olib, uni to‘ldirish imkonini beradi.',
 'Dog().info() берёт "Animal" у родителя и добавляет ": dog". Animal().info() по-прежнему даёт "Animal". Запомните: изменение в наследнике не трогает родителя.',
 'Dog().info() otadan "Animal" ni olib, ": dog" qo‘shadi. Animal().info() avvalgidek "Animal" beradi. Eslab qoling: vorisdagi o‘zgarish otaga tegmaydi.',
 '''class Animal:
    def info(self):
        return "Animal"


class Dog(Animal):
    def info(self):
        return super().info() + ": dog"

print(Animal().info())
print(Dog().info())''','Animal\nAnimal: dog\n',L44)
entry('inheritance-polymorphism','item.delivery_cost()',
 'Полиморфизм (один вызов — разный результат): разные объекты отвечают на delivery_cost() по-своему.',
 'Polimorfizm (bitta chaqiruv — har xil natija): har xil obyektlar delivery_cost() ga o‘zicha javob beradi.',
 'Цикл просто вызывает product.delivery_cost(): обычный товар даёт 5000, цифровой берёт метод родителя и даёт 0. Запомните: if для каждого типа не нужен — каждый класс знает свою цену доставки.',
 'Sikl shunchaki product.delivery_cost() ni chaqiradi: oddiy mahsulot 5000 beradi, raqamlisi ota metodini olib 0 beradi. Eslab qoling: har bir tur uchun if kerak emas — har bir klass o‘z yetkazish narxini biladi.',
 '''class Product:
    def delivery_cost(self):
        return 0


class PhysicalProduct(Product):
    def delivery_cost(self):
        return 5000


class DigitalProduct(Product):
    pass

for product in [PhysicalProduct(), DigitalProduct()]:
    print(product.delivery_cost())''','5000\n0\n',L44)
entry('shop-total','Cart.total()',
 'Cart.total() (сумма корзины) складывает по каждой строке: цена × количество + доставка.',
 'Cart.total() (savat summasi) har bir qator bo‘yicha qo‘shadi: narx × miqdor + yetkazish.',
 'Строка 1: 10000 × 2 + 5000 = 25000. Строка 2: 30000 × 1 + 0 = 30000. Всего 55000. Пустая корзина даёт 0. Запомните: total только считает, список товаров не меняет.',
 '1-qator: 10000 × 2 + 5000 = 25000. 2-qator: 30000 × 1 + 0 = 30000. Jami 55000. Bo‘sh savat 0 beradi. Eslab qoling: total faqat hisoblaydi, mahsulotlar ro‘yxatini o‘zgartirmaydi.',
 '''class Product:
    def __init__(self, price, delivery):
        self.price = price
        self.delivery = delivery

    def delivery_cost(self):
        return self.delivery


class Cart:
    def __init__(self):
        self.items = []

    def add(self, product, quantity=1):
        if quantity < 1:
            raise ValueError("Bad count")
        self.items.append((product, quantity))

    def total(self):
        result = 0
        for product, quantity in self.items:
            result += product.price * quantity
            result += product.delivery_cost()
        return result

cart = Cart()
cart.add(Product(10000, 5000), 2)
cart.add(Product(30000, 0))
print(cart.total())
print(Cart().total())''','55000\n0\n',L45)
entry('errors-attribute','AttributeError',
 'AttributeError (нет такого атрибута) — просим у объекта то, чего в нём нет.',
 'AttributeError (bunday atribut yo‘q) — obyektdan unda yo‘q narsani so‘raymiz.',
 'У s есть только name, а мы читаем s.age. Что проверить: опечатку в имени, есть ли self. при записи в __init__, вызван ли super().__init__ в наследнике.',
 's da faqat name bor, biz esa s.age ni o‘qiyapmiz. Nimani tekshirish kerak: nomdagi xatoni, __init__ da yozishda self. bormi, vorisda super().__init__ chaqirilganmi.',
 '''class Student:
    def __init__(self, name):
        self.name = name

s = Student("Madina")
try:
    print(s.age)
except AttributeError:
    print("AttributeError")''','AttributeError\n',L41)
entry('errors-self','TypeError · self',
 'TypeError из-за self: метод написан без self, а Python всё равно передаёт ему объект.',
 'self tufayli TypeError: metod self siz yozilgan, Python esa baribir unga obyektni beradi.',
 'Rectangle().area() передаёт объект, но def area() не принимает ни одного параметра — ошибка. Запомните: исправляем на def area(self), а при вызове self не пишем.',
 'Rectangle().area() obyektni beradi, lekin def area() birorta ham parametr qabul qilmaydi — xato. Eslab qoling: def area(self) deb tuzatamiz, chaqirishda esa self yozmaymiz.',
 '''class Rectangle:
    def area():
        return 12

try:
    print(Rectangle().area())
except TypeError:
    print("TypeError")''','TypeError\n',L42)
entry('errors-shared','grades = []',
 'Ошибка: список grades = [] в теле класса — один общий список для всех студентов.',
 'Xato: klass tanasidagi grades = [] — barcha talabalar uchun bitta umumiy ro‘yxat.',
 'Добавили 5 студенту a, а print(b.grades) тоже показывает [5]. Запомните: личный список пишем в __init__ как self.grades = [].',
 'a talabaga 5 qo‘shdik, print(b.grades) ham [5] ko‘rsatadi. Eslab qoling: shaxsiy ro‘yxat __init__ da self.grades = [] deb yoziladi.',
 '''class Student:
    grades = []

a = Student()
b = Student()
a.grades.append(5)
print(b.grades)''','[5]\n',L42)

# Owner 2026-12-05: the reference shows a TERM, and on click — the example with the call
# and the method it goes to highlighted step by step. Quality over quantity: entries that
# repeat another one by meaning are removed (cart = playlist idea, counter = method + self).
DROPPED={'methods-call','attributes-count','errors-shared','composition-pair','shop-total'}
def s(call,target,ru,uz):
    return dict(call=call,target=target,ru=ru,uz=uz)
TERMS={
 'basics-class':('Класс и объект','Klass va obyekt','class Dog · Dog()',[
   s([],[1,2],'class Dog — чертёж. Сам по себе он объект не создаёт.','class Dog — chizma. O‘zi obyekt yaratmaydi.'),
   s([4],[1],'Dog() — вызов класса: по чертежу создаётся объект rex.','Dog() — klassni chaqirish: chizma bo‘yicha rex obyekti yaratiladi.'),
   s([5],[1],'Ещё один вызов — ещё один новый объект spot.','Yana bir chaqiruv — yana bitta yangi obyekt spot.'),
   s([6],[],'rex и spot — разные объекты, поэтому False.','rex va spot — har xil obyektlar, shuning uchun False.')]),
 'basics-init':('Метод __init__','__init__ metodi','__init__',[
   s([6],[2],'Student("Madina", 20): Python создаёт пустой объект и сам вызывает __init__ с name = "Madina", age = 20.','Student("Madina", 20): Python bo‘sh obyekt yaratadi va o‘zi __init__ ni name = "Madina", age = 20 bilan chaqiradi.'),
   s([],[3,4],'__init__ записывает значения в объект через self.','__init__ qiymatlarni self orqali obyektga yozadi.'),
   s([7],[],'Теперь у s есть name и age: Madina 20.','Endi s da name va age bor: Madina 20.')]),
 'basics-self':('Метод и self','Metod va self','def rename(self, name)',[
   s([8,9],[2,3],'Создаём два объекта: a.name = "Ali", b.name = "Timur".','Ikki obyekt yaratamiz: a.name = "Ali", b.name = "Timur".'),
   s([10],[5],'a.rename("Aziz"): Python идёт в метод rename и сам подставляет self = a, name = "Aziz".','a.rename("Aziz"): Python rename metodiga o‘tadi va o‘zi self = a, name = "Aziz" qo‘yadi.'),
   s([],[6],'self.name = name меняет a.name, потому что self сейчас — это a.','self.name = name a.name ni o‘zgartiradi, chunki self hozir — bu a.'),
   s([11,12],[],'a.name — Aziz, а b.name остался Timur: у b метод не вызывали.','a.name — Aziz, b.name esa Timur bo‘lib qoldi: b da metod chaqirilmadi.')]),
 'basics-default':('Значение по умолчанию','Standart qiymat','battery=100',[
   s([7],[2],'Phone("Samsung"): battery не передали — берётся 100.','Phone("Samsung"): battery berilmadi — 100 olinadi.'),
   s([8],[2],'Phone("Xiaomi", 40): передали 40, значение по умолчанию не нужно.','Phone("Xiaomi", 40): 40 berildi, standart qiymat kerak emas.'),
   s([9],[5],'is_on — не параметр: каждый новый телефон сначала False.','is_on — parametr emas: har bir yangi telefon avval False.')]),
 'basics-reference':('Два имени — один объект','Ikki nom — bitta obyekt','b = a · is',[
   s([5],[2,3],'Box(10) создаёт объект, имя a указывает на него.','Box(10) obyekt yaratadi, a nomi uni ko‘rsatadi.'),
   s([6],[],'b = a: новый объект не создаётся, у того же объекта появилось второе имя.','b = a: yangi obyekt yaratilmaydi, o‘sha obyektga ikkinchi nom berildi.'),
   s([7,8],[],'Меняем через b — видим через a: 20.','b orqali o‘zgartiramiz — a orqali ko‘ramiz: 20.'),
   s([9],[],'a is b — True: это один и тот же объект.','a is b — True: bu bitta obyekt.')]),
 'attributes-instance':('Атрибут объекта','Obyekt atributi','self.grades',[
   s([6,7],[4],'Каждый Student(...) выполняет __init__, и у каждого студента появляется свой пустой список.','Har bir Student(...) __init__ ni bajaradi va har bir talabada o‘z bo‘sh ro‘yxati paydo bo‘ladi.'),
   s([8],[],'Оценка попадает только в список a.','Baho faqat a ning ro‘yxatiga tushadi.'),
   s([9,10],[],'a.grades — [5], b.grades — []: списки разные.','a.grades — [5], b.grades — []: ro‘yxatlar har xil.')]),
 'attributes-class':('Атрибут класса','Klass atributi','Student.school',[
   s([],[2],'school записан в теле класса, а не в __init__: одно значение на всех.','school __init__ da emas, klass tanasida yozilgan: hammaga bitta qiymat.'),
   s([9],[2],'Меняем через имя класса — меняется общее значение.','Klass nomi orqali o‘zgartiramiz — umumiy qiymat o‘zgaradi.'),
   s([10,11],[2],'У a и b своего school нет, Python берёт его из класса: оба печатают Python School.','a va b da o‘z school i yo‘q, Python uni klassdan oladi: ikkalasi Python School chiqaradi.')]),
 'attributes-shadow':('Свой атрибут закрывает общий','Shaxsiy atribut umumiysini yopadi','a.school = ...',[
   s([],[2],'Общий school в классе.','Klassdagi umumiy school.'),
   s([6],[],'a.school = ... создаёт свой school только у a.','a.school = ... faqat a da o‘z school ini yaratadi.'),
   s([7,8,9],[2],'a видит свой New School, а b и Student — общий IT Academy.','a o‘zining New School ini ko‘radi, b va Student esa umumiy IT Academy ni.')]),
 'methods-return':('return и print','return va print','return',[
   s([10],[6],'r.area(): Python идёт в метод area, self = r.','r.area(): Python area metodiga o‘tadi, self = r.'),
   s([10],[7],'return отдаёт 3 × 4 = 12 туда, где вызвали: result = 12.','return 3 × 4 = 12 ni chaqirilgan joyga qaytaradi: result = 12.'),
   s([11,12],[],'С result можно работать дальше: 12 и 17.','result bilan keyin ham ishlash mumkin: 12 va 17.')]),
 'methods-str':('Метод __str__','__str__ metodi','__str__',[
   s([10],[6,7],'print(b) сам вызывает __str__ и печатает строку, которую тот вернул.','print(b) o‘zi __str__ ni chaqiradi va u qaytargan satrni chiqaradi.'),
   s([11],[6,7],'f-строка с {b} тоже вызывает __str__.','{b} bor f-satr ham __str__ ni chaqiradi.')]),
 'composition-list':('Объект внутри объекта','Obyekt ichida obyekt','self.songs = [] · add(song)',[
   s([19],[7,8],'p = Playlist(): создаём плейлист, внутри пока пустой список.','p = Playlist(): pleylist yaratamiz, ichida hozircha bo‘sh ro‘yxat.'),
   s([20],[2,3],'Song(60): Python сначала выполняет то, что в скобках, — песня создаётся сама по себе.','Song(60): Python avval qavs ichini bajaradi — qo‘shiq o‘zi alohida yaratiladi.'),
   s([20],[10,11],'p.add(...): готовая песня попадает внутрь плейлиста, в self.songs.','p.add(...): tayyor qo‘shiq pleylist ichiga, self.songs ga tushadi.'),
   s([21],[2,3,10,11],'То же со второй песней: в плейлисте уже 2 песни.','Ikkinchi qo‘shiq bilan ham shunday: pleylistda endi 2 ta qo‘shiq.'),
   s([22],[13,14,15,16,17],'total_seconds обходит свои песни и складывает: 60 + 90 = 150.','total_seconds o‘z qo‘shiqlarini aylanib qo‘shadi: 60 + 90 = 150.')]),
 'rules-price':('Проверка перед записью','Yozishdan oldin tekshirish','set_price(price)',[
   s([10],[3],'Product(10000): __init__ сам вызывает set_price.','Product(10000): __init__ o‘zi set_price ni chaqiradi.'),
   s([3],[6,8],'10000 больше 0 — проверка пройдена, цена записана.','10000 0 dan katta — tekshiruv o‘tdi, narx yozildi.'),
   s([12],[6,7],'set_price(0): проверка не пройдена, raise ValueError — строка 8 не выполняется.','set_price(0): tekshiruv o‘tmadi, raise ValueError — 8-qator bajarilmaydi.'),
   s([13,14,15],[],'except ловит ошибку, цена осталась 10000.','except xatoni ushlaydi, narx 10000 bo‘lib qoldi.')]),
 'inheritance-parent':('Наследование','Vorislik','class Dog(Animal)',[
   s([],[9,10],'Dog(Animal): в Dog ничего нет, но он получает всё из Animal.','Dog(Animal): Dog da hech narsa yo‘q, lekin u Animal dagi hamma narsani oladi.'),
   s([12],[2,3],'Dog("Rex"): у Dog нет __init__ — Python берёт его у Animal.','Dog("Rex"): Dog da __init__ yo‘q — Python uni Animal dan oladi.'),
   s([13],[5,6],'rex.sleep(): в Dog метода нет — Python ищет в родителе.','rex.sleep(): Dog da metod yo‘q — Python ota klassdan qidiradi.'),
   s([14],[],'rex — тоже Animal: True.','rex — ham Animal: True.')]),
 'inheritance-super':('super().__init__','super().__init__','super().__init__(name)',[
   s([11],[7],'Dog("Rex", "shepherd") запускает __init__ у Dog.','Dog("Rex", "shepherd") Dog dagi __init__ ni ishga tushiradi.'),
   s([8],[2,3],'super().__init__(name) вызывает __init__ родителя: Animal записывает self.name.','super().__init__(name) ota klass __init__ ini chaqiradi: Animal self.name ni yozadi.'),
   s([],[9],'Возвращаемся в Dog: он добавляет self.breed.','Dog ga qaytamiz: u self.breed ni qo‘shadi.'),
   s([12],[],'В одном объекте есть и name, и breed.','Bitta obyektda ham name, ham breed bor.')]),
 'inheritance-override':('Переопределение метода','Metodni qayta yozish','super().info()',[
   s([10],[2,3],'Animal().info() — метод родителя: "Animal".','Animal().info() — ota klass metodi: "Animal".'),
   s([11],[7],'Dog().info(): у Dog свой info — Python берёт его, а не родительский.','Dog().info(): Dog da o‘z info si bor — Python ota klassnikini emas, shuni oladi.'),
   s([8],[2,3],'super().info() всё же зовёт метод родителя, и Dog дописывает ": dog".','super().info() baribir ota klass metodini chaqiradi, Dog esa ": dog" ni qo‘shadi.')]),
 'inheritance-polymorphism':('Полиморфизм','Polimorfizm','product.delivery_cost()',[
   s([15],[7,8],'Первый объект — PhysicalProduct: у него свой метод, 5000.','Birinchi obyekt — PhysicalProduct: unda o‘z metodi bor, 5000.'),
   s([15],[2,3],'Второй — DigitalProduct: своего метода нет, берётся у Product: 0.','Ikkinchisi — DigitalProduct: o‘z metodi yo‘q, Product dan olinadi: 0.'),
   s([14,15],[],'Вызов один и тот же, а ответ разный — это и есть полиморфизм.','Chaqiruv bir xil, javob esa har xil — polimorfizm shu.')]),
 'errors-attribute':('AttributeError: нет атрибута','AttributeError: atribut yo‘q','AttributeError',[
   s([],[3],'В __init__ записан только self.name.','__init__ da faqat self.name yozilgan.'),
   s([7],[],'s.age — такого атрибута нет: AttributeError.','s.age — bunday atribut yo‘q: AttributeError.')]),
 'errors-self':('Метод без self','self siz metod','TypeError',[
   s([6],[2],'Rectangle().area() передаёт объект в метод, а def area() его не принимает: TypeError.','Rectangle().area() metodga obyektni beradi, def area() esa uni qabul qilmaydi: TypeError.')]),
}
ENTRIES=[e for e in ENTRIES if e['key'] not in DROPPED]
for e in ENTRIES:
    ru,uz,tag,trace=TERMS[e['key']]
    e['ru']=ru+'\n'+e['ru'].split('\n',1)[1]
    e['uz']=uz+'\n'+e['uz'].split('\n',1)[1]
    e['config'].update(tag=tag,trace=trace)
