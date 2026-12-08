"""Tasks for43–45: selected/adapted PDF exercises and staged simplified shop.
Solutions are repository-only test fixtures. task_blocks never serializes them.
"""
from .lesson43 import PRICE
from .simple_shop import PRODUCT,TYPES,CART,SHOP_CLASSES
from .pdf_support import task_blocks

BOOK='''class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"«{self.title}», {self.author} ({self.year})"'''
CLASSROOM='''class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def __str__(self):
        return f"{self.name}: {self.score}"


class Classroom:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add(self, student):
        self.students.append(student)

    def average(self):
        if not self.students:
            return 0
        total = 0
        for student in self.students:
            total += student.score
        return total / len(self.students)

    def names(self):
        result = []
        for student in self.students:
            result.append(student.name)
        return result'''
CATALOG=PRICE+'''


class Catalog:
    def __init__(self):
        self.products = []

    def add(self, product):
        self.products.append(product)

    def total_price(self):
        total = 0
        for product in self.products:
            total += product.price
        return total'''
DOG='''class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        return f"{self.name}, {self.age}"


class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def info(self):
        return super().info() + f", {self.breed}"'''
SHAPES='''class Shape:
    def area(self):
        return 0


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)'''
TASKS={
43:[
 dict(key='book',title_ru='1. Подпись книги',title_uz='1. Kitob matni',
 ru='Адаптация задачи 6.1 PDF, стр.30–31: только __str__, без __repr__ и __eq__. Создайте Book(title, author, year). Сохраните три атрибута.\n\n__str__ должен возвращать строку «Название», Автор (Год), как в проверке. Не печатайте внутри __str__. Создайте две книги и выведите их по одной. Дополнительные методы сравнения не нужны.',
 uz='PDF30–31-betlardagi6.1-masala moslashtirildi: faqat __str__, __repr__ va __eq__siz. Book(title, author, year) yarating, uch atributni saqlang.\n\n__str__ tekshiruvdagidek «Nom», Muallif (Yil) satrini qaytarsin. __str__ ichida chop etmang. Ikki kitobni bittadan chiqaring. Taqqoslash metodlari kerak emas.',
 hint_ru='Структура: __init__ сохраняет данные, __str__(self) возвращает f-строку. Кавычки «» — часть требуемого текста.',
 hint_uz='Tuzilma: __init__ ma’lumot saqlaydi, __str__(self) f-satr qaytaradi. «» qavslari talab qilingan matnning qismi.',
 starter='''class Book:
    def __init__(self, title, author, year):
        pass

    def __str__(self):
        pass''',solution=BOOK,
 check='''b1 = Book("Small Book", "Sam", 1842)
b2 = Book("Short Book", "Sam", 1836)
print(b1)    # «Small Book», Sam (1842)
print(b2)    # «Short Book», Sam (1836)''',output='«Small Book», Sam (1842)\n«Short Book», Sam (1836)\n'),
 dict(key='classroom',title_ru='2. Школьный класс',title_uz='2. Maktab sinfi',
 ru='Упрощённая задача 8.1 PDF, стр.38. Создайте Student(name, score): имя и целый балл от 0 до 100 передаются корректными. __str__ возвращает Имя: Балл.\n\nClassroom(name) при создании имеет отдельный пустой список students. add(student) добавляет объект. average() возвращает средний балл, для пустого списка 0. names() возвращает новый список имён в порядке добавления.\n\nМетод best из исходной задачи сейчас не требуется. Используйте обычные циклы, не добавляйте новые конструкции. Проверьте, что другой Classroom остаётся пустым.',
 uz='PDF38-betdagi8.1-masala soddalashtirildi. Student(name, score) yarating: ism va0–100 oralig‘idagi to‘g‘ri butun ball beriladi. __str__ Ism: Ball qaytaradi.\n\nClassroom(name) yaratilganda o‘z bo‘sh students ro‘yxatiga ega. add(student) obyekt qo‘shadi. average() o‘rtacha ball, bo‘sh bo‘lsa0 qaytaradi. names() qo‘shish tartibida yangi ismlar ro‘yxatini qaytaradi.\n\nAsl masaladagi best hozir kerak emas. Oddiy sikl ishlating, yangi usul qo‘shmang. Boshqa Classroom bo‘sh qolishini tekshiring.',solution=CLASSROOM,
 check='''c = Classroom("10-A")
print(c.average())           # 0
c.add(Student("Madina", 92))
c.add(Student("Timur", 78))
c.add(Student("Ali", 85))
print(c.names())             # ['Madina', 'Timur', 'Ali']
print(c.average())           # 85.0
print(c.students[0])         # Madina: 92
print(Classroom("10-B").names())  # []''',output="0\n['Madina', 'Timur', 'Ali']\n85.0\nMadina: 92\n[]\n"),
 dict(key='catalog',title_ru='3. Товары в каталоге',title_uz='3. Katalogdagi mahsulotlar',
 ru='Подготовительное задание по выбранным идеям глав 8 и 10. Напишите Product(name, price) с обычным set_price(price). Цена — целый положительный сум. При нуле или отрицательном значении выбрасывайте ValueError до изменения self.price. __init__ тоже должен использовать set_price. __str__ возвращает Название — Цена сум.\n\nCatalog хранит свой список products. add(product) добавляет объект, total_price() возвращает сумму текущих цен, без количества и доставки. Для пустого каталога верните 0.\n\nБез property: меняйте цену через set_price. Изменение товара должно быть видно при следующем подсчёте каталога, потому что в нём ссылка, а не копия.',
 uz='8 va10-bob g‘oyalari asosidagi tayyorlov masalasi. Oddiy set_price(price)li Product(name, price) yozing. Narx musbat butun so‘m. Nol yoki manfiy qiymatda self.priceni o‘zgartirishdan oldin ValueError chiqaring. __init__ ham set_pricedan foydalansin. __str__ Nom — Narx сум qaytarsin.\n\nCatalog o‘z products ro‘yxatini saqlaydi. add(product) obyekt qo‘shadi, total_price() miqdor va yetkazishsiz joriy narxlar summasini qaytaradi. Bo‘sh katalog0 bersin.\n\nPropertysiz: narxni set_price orqali o‘zgartiring. Katalog havola saqlagani uchun keyingi hisobda mahsulot narxi o‘zgarishi ko‘rinsin.',solution=CATALOG,
 check='''book = Product("Book", 10000)
pen = Product("Pen", 3000)
c = Catalog()
print(c.total_price())     # 0
c.add(book)
c.add(pen)
print(c.total_price())     # 13000
book.set_price(12000)
print(c.total_price())     # 15000
try:
    book.set_price(0)
except ValueError:
    print("ValueError")
print(book.price)          # 12000''',output='0\n13000\n15000\nValueError\n12000\n'),
],
44:[
 dict(key='dog',title_ru='1. Собака дополняет животное',title_uz='1. It hayvonni to‘ldiradi',
 ru='По примеру PDF, стр.50–52. Создайте Animal(name, age), который хранит name и age. info() возвращает Имя, Возраст.\n\nDog наследуется от Animal и принимает name, age, breed. В __init__ используйте super().__init__, затем сохраните breed. Переопределите info: возьмите строку super().info() и добавьте , Порода.\n\nНе копируйте сохранение имени и возраста в Dog. Оба поля и порода должны принадлежать одному объекту собаки.',
 uz='PDF50–52-betlar misoli bo‘yicha. Animal(name, age) name va ageni saqlasin. info() Ism, Yosh qaytarsin.\n\nDog Animaldan meros olib name, age, breed qabul qiladi. __init__da super().__init__ chaqirib, keyin breedni saqlang. info qayta yozilsin: super().info() satriga , Zot qo‘shing.\n\nIsm va yosh saqlashni Dogga ko‘chirmang. Ikkala maydon va zot bitta it obyektiga tegishli bo‘lsin.',
 hint_ru='Сначала реализуйте Animal. В Dog вызов super().__init__(name, age) не требует self в скобках. В info нужен return.',
 hint_uz='Avval Animalni yozing. Dogdagi super().__init__(name, age) qavsiga self yozilmaydi. infoda return kerak.',
 starter='''class Animal:
    def __init__(self, name, age):
        pass

    def info(self):
        pass


class Dog(Animal):
    def __init__(self, name, age, breed):
        pass

    def info(self):
        pass''',solution=DOG,
 check='''a = Animal("Animal", 2)
d = Dog("Rex", 3, "shepherd")
print(a.info())                # Animal, 2
print(d.info())                # Rex, 3, shepherd
print(d.name, d.age, d.breed)   # Rex 3 shepherd
print(isinstance(d, Animal))   # True''',output='Animal, 2\nRex, 3, shepherd\nRex 3 shepherd\nTrue\n'),
 dict(key='shapes',title_ru='2. Площади фигур одним вызовом',title_uz='2. Shakl yuzalari bitta chaqiruvda',
 ru='Адаптация задачи 12.1 PDF, стр.62–63. Shape.area() в нашей версии возвращает 0. Rectangle(Shape) принимает width и height, его area() возвращает произведение. Square(Rectangle) принимает side и вызывает super().__init__(side, side).\n\nСоздайте список фигур и посчитайте сумму циклом, вызывая figure.area(). Не проверяйте тип каждой фигуры через if.\n\nТолько неотрицательные стороны. Круг, math, ABC и NotImplementedError в эту упрощённую задачу не входят.',
 uz='PDF62–63-betlardagi12.1-masala moslashtirildi. Bizda Shape.area()0 qaytaradi. Rectangle(Shape) width va height oladi, area() ularning ko‘paytmasini qaytaradi. Square(Rectangle) side olib, super().__init__(side, side) chaqiradi.\n\nFiguralar ro‘yxatini yaratib, figure.area() bilan siklda yig‘indini hisoblang. Har turga if yozmang.\n\nTomonlar manfiy emas. Doira, math, ABC va NotImplementedError bu sodda masalaga kirmaydi.',solution=SHAPES,
 check='''figures = [Rectangle(3, 4), Square(5), Shape()]
total = 0
for figure in figures:
    total += figure.area()
print(total)                     # 37
print(Square(5).area())           # 25
print(isinstance(Square(2), Rectangle))  # True''',output='37\n25\nTrue\n'),
 dict(key='delivery',title_ru='3. Два вида товара',title_uz='3. Ikki mahsulot turi',
 ru='Подготовка упрощённого магазина по главе 14. Напишите Product(name, price): обычная проверка положительной цены в set_price, подпись Название — Цена сум в __str__, delivery_cost() возвращает 0.\n\nPhysicalProduct(Product) принимает ещё weight_kg, использует super и хранит вес. delivery_cost() возвращает фиксированные 5000. DigitalProduct(Product) принимает имя и цену, доставка 0.\n\nЦиклом выведите подпись и доставку каждого товара. Вес не влияет на тариф; ABC и property не нужны. Цены — корректные целые сумы.',
 uz='14-bob asosidagi sodda do‘konga tayyorgarlik. Product(name, price) yozing: set_priceda musbat narx tekshiruvi, __str__da Nom — Narx сум matni, delivery_cost()0 qaytaradi.\n\nPhysicalProduct(Product) yana weight_kg oladi, super ishlatadi va vaznni saqlaydi. delivery_cost() doim5000 qaytaradi. DigitalProduct(Product) nom va narx oladi, yetkazish0.\n\nHar mahsulot matni va yetkazishini siklda chiqaring. Vazn tarifga ta’sir qilmaydi; ABC va property kerak emas. Narx to‘g‘ri butun so‘m.',solution=PRODUCT+'\n\n'+TYPES,
 check='''book = PhysicalProduct("Book", 10000, 0.5)
course = DigitalProduct("Course", 30000)
for product in [book, course]:
    print(product, product.delivery_cost())
# Book — 10000 UZS 5000
# Course — 30000 UZS 0
print(book.weight_kg)  # 0.5''',output='Book — 10000 UZS 5000\nCourse — 30000 UZS 0\n0.5\n'),
],
45:[
 dict(key='products',title_ru='Этап1. Собственные товары',title_uz='1-bosqich. O‘z mahsulotlaringiz',
 ru='Соберите Product, PhysicalProduct и DigitalProduct по требованиям урока 44. Product хранит name, проверяет положительную price методом set_price и имеет __str__. Общий delivery_cost возвращает 0.\n\nPhysicalProduct получает weight_kg и использует super, доставка 5000. DigitalProduct использует общую инициализацию и даёт доставку 0.\n\nЭто начало одного проекта. Сначала проверьте товары отдельно, до написания Cart. Не добавляйте оплату, property, ABC, __len__ или __items.',
 uz='44-dars talablari bilan Product, PhysicalProduct va DigitalProductni yig‘ing. Product nameni saqlaydi, set_price bilan musbat priceni tekshiradi va __str__ga ega. Umumiy delivery_cost0 qaytaradi.\n\nPhysicalProduct weight_kg olib super ishlatadi, yetkazish5000. DigitalProduct umumiy sozlashdan foydalanadi, yetkazish0.\n\nBu bitta loyihaning boshlanishi. Cartdan oldin mahsulotlarni alohida tekshiring. To‘lov, property, ABC, __len__ yoki __items qo‘shmang.',
 hint_ru='Вспомните порядок: Product с обычными методами → PhysicalProduct(Product) с super → DigitalProduct(Product). Цена проверяется до записи.',
 hint_uz='Tartibni eslang: oddiy metodli Product → superli PhysicalProduct(Product) → DigitalProduct(Product). Narx yozishdan oldin tekshiriladi.',
 starter='''class Product:
    def __init__(self, name, price):
        pass

    def set_price(self, price):
        pass

    def __str__(self):
        pass

    def delivery_cost(self):
        pass''',solution=PRODUCT+'\n\n'+TYPES,
 check='''book = PhysicalProduct("Book", 10000, 0.5)
course = DigitalProduct("Python Course", 30000)
print(book)                   # Book — 10000 UZS
print(book.delivery_cost())   # 5000
print(course.delivery_cost()) # 0
try:
    book.set_price(-1)
except ValueError:
    print("ValueError")
print(book.price)             # 10000''',output='Book — 10000 UZS\n5000\n0\nValueError\n10000\n'),
 dict(key='cart',title_ru='Этап2. Корзина считает сумму',title_uz='2-bosqich. Savat summani hisoblaydi',
 ru='В пустом редакторе сначала запишите проверенные классы товара из этапа 1, затем добавьте Cart. У каждого Cart свой items = [] в __init__.\n\nadd(product, quantity=1) проверяет целое quantity от 1 и сохраняет пару (product, quantity). Мы заранее передаём целые количества: проверять все типы не требуется. При количестве 0 или отрицательном — ValueError до append.\n\ntotal() возвращает сумму price × quantity плюс delivery_cost() один раз за строку. Пустая корзина возвращает 0. Два add создают две строки; объединять товары не нужно. Пока show не требуется.',
 uz='Bo‘sh muharrirga avval1-bosqichdagi tekshirilgan mahsulot klasslarini, keyin Cartni yozing. Har Cart __init__da o‘z items = []iga ega.\n\nadd(product, quantity=1)1dan boshlangan butun quantityni tekshirib (product, quantity) juftini saqlaydi. Oldindan butun miqdor uzatamiz, barcha tur tekshiruvi shart emas. Nol yoki manfiy miqdorda appenddan oldin ValueError.\n\ntotal() price × quantity va har qatorga bir marta delivery_cost()ni qo‘shib qaytaradi. Bo‘sh savat0. Ikki add ikki qator, mahsulotni birlashtirish kerak emas. Hozir show talab qilinmaydi.',solution=PRODUCT+'\n\n'+TYPES+'\n\n'+CART.split('    def show',1)[0],
 check='''cart = Cart()
print(cart.total())  # 0
cart.add(PhysicalProduct("Book", 10000, 0.5), 2)
cart.add(DigitalProduct("Course", 30000))
print(cart.total())  # 55000
print(cart.total())  # 55000: the next total is the same
print(len(cart.items))  # 2
try:
    cart.add(DigitalProduct("PDF", 1000), 0)
except ValueError:
    print("ValueError")
print(len(cart.items))  # 2''',output='0\n55000\n55000\n2\nValueError\n2\n'),
 dict(key='shop',title_ru='Этап3. Полный консольный магазин',title_uz='3-bosqich. To‘liq konsol do‘koni',
 ru='Соберите четыре класса и добавьте Cart.show(). Для пустой корзины он печатает «Cart is empty» и заканчивает работу через return.\n\nДля каждой строки выводите: подпись товара через __str__, x Количество, доставка: Стоимость сум. В конце «Total: Сумма UZS». Формат виден в проверке. show вызывает self.total(), не дублируйте формулу.\n\nПроверьте независимость двух корзин и изменение цены по ссылке. Это консольная модель без базы, оплаты и истории заказов. Условие адаптировано из главы 14 PDF; тариф и упрощения описаны в уроке.',
 uz='To‘rtta klassni yig‘ib, Cart.show() qo‘shing. Bo‘sh savat «Cart is empty» chiqarib return bilan tugasin.\n\nHar qatorda __str__ orqali mahsulot matni, x Miqdor, доставка: Qiymat сум chiqaring. Oxirida «Total: Summa UZS». Format tekshiruvda bor. show self.total()ni chaqirsin, formulani takrorlamang.\n\nIkki savat mustaqilligi va havola orqali narx o‘zgarishini tekshiring. Bu baza, to‘lov va buyurtma tarixisiz konsol modeli. Shart PDF14-bobidan moslashtirilgan, tarif va soddalashtirishlar darsda berilgan.',solution=SHOP_CLASSES,
 check='''book = PhysicalProduct("Book", 10000, 0.5)
course = DigitalProduct("Python Course", 30000)
cart = Cart()
other = Cart()
cart.add(book, 2)
cart.add(course)
cart.show()
# Book — 10000 UZS x 2, delivery: 5000 UZS
# Python Course — 30000 UZS x 1, delivery: 0 UZS
# Total: 55000 UZS
other.show()            # Cart is empty
book.set_price(12000)
print(cart.total())     # 59000
print(other.total())    # 0''',output='Book — 10000 UZS x 2, delivery: 5000 UZS\nPython Course — 30000 UZS x 1, delivery: 0 UZS\nTotal: 55000 UZS\nCart is empty\n59000\n0\n'),
]
}

def grouped_task_blocks(number):return task_blocks(TASKS[number])
