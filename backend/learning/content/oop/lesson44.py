"""PDF chapters11–12 selected foundations; no ABC or operator overloads."""
from .common import lesson,block,step
from .pdf_support import section,practice
from .simple_shop import PRODUCT,TYPES
BLOCKS=[]
def s(*args,**kwargs):return section(BLOCKS,*args,**kwargs)
ANIMAL='''class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sleep(self):
        return f"{self.name} sleeps"'''
VOICE='''class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


class Dog(Animal):
    def speak(self):
        return "Woof!"


class Cat(Animal):
    def speak(self):
        return "Meow!"


class Fish(Animal):
    pass'''
s('intro',
 'Один общий родитель\n\nВ прошлом уроке Playlist имел Song — это композиция. Сегодня другая связь: Dog является Animal. Общие данные и действия опишем один раз, отличия — в наследниках.\n\nВыбираем из глав 11–12 документа: простое наследование, super(), переопределение и полиморфизм. Не изучаем множественное наследование, устройство MRO, перегрузку операторов и ABC.\n\nВ конце перенесём те же приёмы на два вида товаров. Формулы доставки разберём здесь, до итогового проекта.',
 'Bitta umumiy ota klass\n\nO‘tgan darsda Playlist Songni saqlagan — bu kompozitsiya. Bugun boshqa aloqa: Dog Animal hisoblanadi. Umumiy ma’lumot va amallarni bir marta, farqlarni vorislarda yozamiz.\n\nHujjatning 11–12-boblaridan: sodda vorislik, super(), metodni qayta yozish va polimorfizm. Ko‘p ota klass, MRO ichki tuzilishi, operatorlar va ABCni o‘tmaymiz.\n\nOxirida shu usullarni ikki mahsulot turiga qo‘llaymiz. Yetkazish qoidasini yakuniy loyihadan oldin shu yerda o‘rganamiz.',page=49)
s('duplication',
 'Зачем нужен общий класс\n\nУ собаки и кошки есть имя, возраст и сон. Если скопировать __init__ и sleep в каждый класс, исправления придётся повторять.\n\nAnimal хранит общее. Он не обязан знать все особенности собаки и кошки. В наследнике мы добавим только различия.\n\nНаследование — связь «является разновидностью». Не используем его только ради доступа к одному удобному методу.',
 'Umumiy klass nega kerak\n\nIt va mushukda ism, yosh va uxlash bor. __init__ hamda sleepni har klassga ko‘chirsak, tuzatishni takrorlaymiz.\n\nAnimal umumiy qismini saqlaydi. U it va mushukning barcha farqini bilishi shart emas. Vorisda faqat farqni qo‘shamiz.\n\nVorislik — «bir turi hisoblanadi» aloqasi. Uni faqat qulay metod olish uchun ishlatmaymiz.',
 ANIMAL+'\n\na = Animal("Animal", 2)\nprint(a.name)\nprint(a.sleep())','Animal\nAnimal sleeps\n',page=49)
s('inherit',
 'Dog(Animal): используем общее\n\n1. В скобках после Dog указано Animal — родитель. Dog получает его обычные методы.\n\n2. Dog не описывает __init__, поэтому используется Animal.__init__. Он записывает name и age в сам объект rex. Второго объекта Animal внутри rex не создаётся.\n\n3. У Dog есть свой bark. У Cat есть meow. Кошка не получает методы собаки: они наследуются от одного родителя, а не друг от друга.\n\n4. rex.sleep() находит общее поведение Animal, а rex.bark() — особенность Dog.',
 'Dog(Animal): umumiy qismdan foydalanamiz\n\n1. Dogdan keyingi qavsda Animal ota klassi yozilgan. Dog uning oddiy metodlarini oladi.\n\n2. Dog __init__ yozmagan, shu sabab Animal.__init__ ishlaydi. name va age rexning o‘ziga yoziladi. rex ichida ikkinchi Animal yaratilmaydi.\n\n3. Dogda bark, Catda meow bor. Mushuk it metodini olmaydi: ular bitta otadan meros oladi, bir-biridan emas.\n\n4. rex.sleep() Animaldagi umumiy, rex.bark() Dogdagi o‘ziga xos amalni topadi.',
 ANIMAL+'''

class Dog(Animal):
    def bark(self):
        return "Woof!"


class Cat(Animal):
    def meow(self):
        return "Meow!"

rex = Dog("Rex", 3)
murka = Cat("Mia", 2)
print(rex.name, rex.age)
print(rex.sleep())
print(rex.bark())
print(murka.meow())''','Rex 3\nRex sleeps\nWoof!\nMeow!\n',page=50)
s('sibling-error',
 'Наследники не обмениваются методами\n\n1. Cat получает sleep от Animal. Это работает.\n\n2. bark описан только в Dog. Поиск у Cat и Animal его не находит, возникает AttributeError.\n\n3. Ошибка не означает, что наследование сломалось. Мы попросили кошку выполнить действие, которого в её классе и родителе нет.',
 'Vorislar bir-birining metodini olmaydi\n\n1. Cat Animaldan sleepni oladi, u ishlaydi.\n\n2. bark faqat Dogda yozilgan. Cat va Animaldan topilmaydi, AttributeError yuz beradi.\n\n3. Vorislik buzilgani yo‘q. Mushuk va uning ota klassida yo‘q amalni so‘radik.',
 ANIMAL+'''

class Dog(Animal):
    def bark(self):
        return "Woof!"


class Cat(Animal):
    pass

murka = Cat("Mia", 2)
print(murka.sleep())
try:
    murka.bark()
except AttributeError:
    print("AttributeError")''','Mia sleeps\nAttributeError\n',page=50)
s('override',
 'Переопределение: своё поведение под тем же именем\n\n1. Dog описывает sleep ещё раз, со своим текстом. Для rex Python использует эту версию.\n\n2. Cat не переопределяет sleep и сохраняет поведение Animal.\n\n3. Имя вызова одно и то же: .sleep(). Выбор реализации зависит от объекта. Это начало полиморфизма.\n\nПереопределение не стирает метод у родителя и не меняет других наследников.',
 'Qayta yozish: bir nom ostida o‘z xatti-harakati\n\n1. Dog sleepni o‘z matni bilan qayta yozadi. rex uchun shu variant ishlatiladi.\n\n2. Cat sleepni qayta yozmagan, Animal xatti-harakati qoladi.\n\n3. Chaqiruv nomi bir xil: .sleep(). Qaysi metod ishlashi obyektga bog‘liq. Bu polimorfizmning boshlanishi.\n\nQayta yozish ota metodini o‘chirmaydi, boshqa vorislarni o‘zgartirmaydi.',
 ANIMAL+'''

class Dog(Animal):
    def sleep(self):
        return f"{self.name} sleeps in a dog house"


class Cat(Animal):
    pass

print(Dog("Rex", 3).sleep())
print(Cat("Mia", 2).sleep())''','Rex sleeps in a dog house\nMia sleeps\n',page=51)
s('init-error',
 'Свой __init__ не запускает родительский автоматически\n\n1. Dog.__init__ записывает только breed. Его наличие заменяет обычный выбор Animal.__init__ при создании Dog.\n\n2. Имя и возраст передали в параметры, но никто не сохранил их в self.\n\n3. d.breed есть, d.name нет. Нужно явно вызвать инициализацию родителя через super(), а затем добавить breed.',
 'O‘z __init__i ota __init__ini avtomatik ishga tushirmaydi\n\n1. Dog.__init__ faqat breedni yozadi. U mavjud bo‘lgani uchun Dog yaratishda Animal.__init__ o‘zi tanlanmaydi.\n\n2. Ism va yosh parametrlarga keldi, ammo hech kim selfga saqlamadi.\n\n3. d.breed bor, d.name yo‘q. super() orqali ota sozlashini chaqirib, keyin breedni qo‘shamiz.',
 ANIMAL+'''

class Dog(Animal):
    def __init__(self, name, age, breed):
        self.breed = breed

d = Dog("Rex", 3, "shepherd")
print(d.breed)
try:
    print(d.name)
except AttributeError:
    print("AttributeError")''','shepherd\nAttributeError\n',page=51)
s('super-init',
 'super().__init__: дополняем инициализацию\n\n1. Новый Dog получает name, age и breed. self — этот один объект.\n\n2. super().__init__(name, age) вызывает подходящую родительскую реализацию. В нашей простой цепочке это Animal.__init__. Дополнительно передавать self в скобках не нужно.\n\n3. Родитель записывает name и age. Затем выполнение возвращается в Dog, где записывается breed.\n\n4. super() не создаёт ещё одно животное. Он помогает использовать поведение в иерархии для того же объекта.',
 'super().__init__: boshlang‘ich sozlashni to‘ldiramiz\n\n1. Yangi Dog name, age va breed oladi. self — shu bitta obyekt.\n\n2. super().__init__(name, age) mos ota metodini chaqiradi. Sodda zanjirimizda bu Animal.__init__. Qavsga yana self yozilmaydi.\n\n3. Ota name va ageni yozadi. Keyin boshqaruv Dogga qaytib, breed yoziladi.\n\n4. super() yana bir hayvon yaratmaydi. U o‘sha obyekt uchun ierarxiyadagi xatti-harakatdan foydalanadi.',
 ANIMAL+'''

class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

d = Dog("Rex", 3, "shepherd")
print(d.name, d.age, d.breed)
print(d.sleep())''','Rex 3 shepherd\nRex sleeps\n',page=52)
s('super-method',
 'super() в обычном методе\n\n1. Animal.info() формирует общую подпись.\n\n2. Dog.info() вызывает super().info(), получает готовую строку и добавляет породу.\n\n3. Мы не копируем общее форматирование. Если изменить родительскую подпись, Dog использует обновлённую версию.\n\nСравните: переопределение может полностью заменить действие или дополнить его через super(). Выбираем по задаче.',
 'Oddiy metodda super()\n\n1. Animal.info() umumiy matnni tuzadi.\n\n2. Dog.info() super().info()ni chaqirib, tayyor satrga zotni qo‘shadi.\n\n3. Umumiy formatni ko‘chirmaymiz. Ota matni o‘zgarsa, Dog yangi variantdan foydalanadi.\n\nQayta yozish amalni to‘liq almashtirishi yoki super() bilan to‘ldirishi mumkin. Vazifaga qarab tanlang.',
 '''class Animal:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Name: {self.name}"


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def info(self):
        return super().info() + f", breed: {self.breed}"

print(Dog("Rex", "shepherd").info())''','Name: Rex, breed: shepherd\n',page=52)
s('isinstance',
 'Проверяем связь классов\n\n1. isinstance(rex, Dog) — объект относится к Dog. isinstance(rex, Animal) тоже True: собака является животным.\n\n2. issubclass(Dog, Animal) проверяет связь классов, а не экземпляров. Направление важно: Animal не обязательно Dog.\n\n3. Эти функции полезны для проверки понимания. В следующем цикле не будем писать длинную цепочку if по каждому типу: объекты сами выберут свой метод.',
 'Klasslar aloqasini tekshiramiz\n\n1. isinstance(rex, Dog) obyekt Dogga tegishliligini tekshiradi. isinstance(rex, Animal) ham True: it hayvon.\n\n2. issubclass(Dog, Animal) nusxalarni emas, klasslar aloqasini tekshiradi. Yo‘nalish muhim: Animal doim Dog emas.\n\n3. Bu funksiyalar tushunganingizni tekshirishga qulay. Keyingi siklda har turga if yozmaymiz: obyekt o‘z metodini tanlaydi.',
 ANIMAL+'''

class Dog(Animal):
    pass

rex = Dog("Rex", 3)
print(isinstance(rex, Dog))
print(isinstance(rex, Animal))
print(issubclass(Dog, Animal))
print(issubclass(Animal, Dog))''','True\nTrue\nTrue\nFalse\n',page=52)
s('polymorphism',
 'Глава 12. Одна команда — разное действие\n\nАналогия документа: кнопка Play запускает музыку, фильм или игру. Команда знакомая, действие зависит от устройства.\n\nПолиморфизм — вызывающий код пользуется общим методом, а разные объекты выполняют его по-своему. Нам не требуется проверять каждую разновидность вручную.\n\nСейчас достаточно обычного переопределения методов. Операторы, __len__, утиная типизация и абстрактные классы не нужны для нашего проекта.',
 '12-bob. Bir buyruq — turli amal\n\nHujjat o‘xshatishi: Play tugmasi musiqa, film yoki o‘yinni boshlaydi. Buyruq tanish, amal qurilmaga bog‘liq.\n\nPolimorfizm — chaqiruvchi kod umumiy metoddan foydalanadi, turli obyektlar uni o‘zicha bajaradi. Har turni qo‘lda tekshirish shart emas.\n\nHozir oddiy metod qayta yozish yetarli. Operatorlar, __len__, duck typing va abstrakt klasslar loyihaga kerak emas.',page=57)
s('voices',
 'Цикл не спрашивает: собака или кошка?\n\n1. В списке animals находятся разные объекты. У каждого есть name и метод speak().\n\n2. Dog и Cat переопределяют speak. Fish не переопределяет — получает "..." от Animal.\n\n3. Внутри цикла один вызов animal.speak(). Нет цепочки if/elif по типам.\n\n4. Новая разновидность с методом speak сможет работать в том же цикле. Общий код отвечает за обход, класс — за конкретный звук.',
 'Sikl «itmi yoki mushukmi?» deb so‘ramaydi\n\n1. animals ichida turli obyektlar bor. Har birida name va speak() mavjud.\n\n2. Dog va Cat speakni qayta yozadi. Fish yozmagan — Animaldan "..." oladi.\n\n3. Siklda bitta animal.speak() bor. Turlar bo‘yicha if/elif zanjiri yo‘q.\n\n4. speakli yangi tur ham shu siklda ishlaydi. Umumiy kod aylanishga, klass aniq ovozga javob beradi.',
 VOICE+'\n\nanimals = [Dog("Bob"), Cat("Mia"), Fish("Nemo")]\nfor animal in animals:\n    print(animal.name, animal.speak())','Bob Woof!\nMia Meow!\nNemo ...\n',page=58)
s('extend',
 'Добавили корову — цикл прежний\n\n1. Cow наследуется от Animal и возвращает новый звук.\n\n2. Добавляем Cow в список, а код обхода остаётся таким же.\n\n3. Это удобство полиморфизма: новое поведение находится в новом классе, не разбросано по проверкам во всей программе.',
 'Sigir qo‘shildi — sikl o‘sha\n\n1. Cow Animaldan meros olib, yangi ovoz qaytaradi.\n\n2. Cow ro‘yxatga qo‘shiladi, aylanish kodi o‘zgarmaydi.\n\n3. Polimorfizm qulayligi: yangi xatti-harakat butun dasturdagi tekshiruvlarda emas, yangi klassda turadi.',
 VOICE+'''

class Cow(Animal):
    def speak(self):
        return "Moo!"

animals = [Dog("Bob"), Cat("Mia"), Cow("Daisy")]
for animal in animals:
    print(animal.speak())''','Woof!\nMeow!\nMoo!\n',page=59)
s('product-parent',
 'Те же приёмы для товаров\n\n1. Product содержит уже знакомые name, set_price и __str__. Положительная цена проверяется обычным методом из урока 43.\n\n2. Добавляем обычный delivery_cost(), возвращающий 0. Это простое поведение по умолчанию, не абстрактный метод.\n\n3. Product разрешено создавать напрямую. Мы намеренно не копируем ABC из документа. Следующий блок покажет два наследника.\n\nПравило нашего проекта: цены — целые сумы больше нуля. Это учебные входные данные, не полноценная проверка произвольного пользовательского ввода.',
 'Shu usullar mahsulotlar uchun\n\n1. Productda tanish name, set_price va __str__ bor. Musbat narx 43-darsdagi oddiy metod bilan tekshiriladi.\n\n2. 0 qaytaradigan oddiy delivery_cost() qo‘shamiz. Bu abstrakt metod emas, standart xatti-harakat.\n\n3. Productni bevosita yaratish mumkin. Hujjatdagi ABCni atay ko‘chirmaymiz. Keyingi blokda ikkita voris bo‘ladi.\n\nLoyiha qoidasi: narx noldan katta butun so‘m. Bu o‘quv kirish ma’lumoti, ixtiyoriy foydalanuvchi kiritishini to‘liq tekshirish emas.',
 PRODUCT+'\n\np = Product("Item", 10000)\nprint(p)\nprint(p.delivery_cost())','Item — 10000 UZS\n0\n',page=73)
s('product-types',
 'Два вида товара: доставка разная\n\n1. PhysicalProduct получает name, price и weight_kg. super().__init__ сохраняет общие данные и проверяет цену; затем сохраняем вес.\n\n2. Его delivery_cost() возвращает фиксированные 5000. Вес пока только характеристика, он не участвует в тарифе. DigitalProduct возвращает 0.\n\n3. Цикл одинаково вызывает delivery_cost у обоих товаров. Это та же идея, что со звуками животных.\n\nУпрощение документа: вместо формулы по весу фиксированный тариф. В магазине доставка берётся один раз за строку корзины, независимо от quantity. Повторный add создаёт новую строку с новой доставкой.',
 'Ikki mahsulot turi: yetkazish boshqa\n\n1. PhysicalProduct name, price va weight_kg oladi. super().__init__ umumiy ma’lumotni saqlab narxni tekshiradi, keyin vazn yoziladi.\n\n2. delivery_cost() doim 5000 qaytaradi. Vazn hozir tavsif, tarif hisobida qatnashmaydi. DigitalProduct 0 qaytaradi.\n\n3. Sikl ikkala mahsulotda ham bir xil delivery_costni chaqiradi. Bu hayvon ovozlari bilan bir xil g‘oya.\n\nHujjat soddalashtirildi: vaznli formula o‘rniga qat’iy tarif. Do‘konda yetkazish quantitydan qat’i nazar savatning har qatori uchun bir marta olinadi. Takroriy add yangi qator va yangi yetkazish qo‘shadi.',
 PRODUCT+'\n\n'+TYPES+'\n\nbook = PhysicalProduct("Book", 10000, 0.5)\ncourse = DigitalProduct("Course", 30000)\nprint(book.weight_kg)\nfor product in [book, course]:\n    print(product.name, product.delivery_cost())','0.5\nBook 5000\nCourse 0\n',page=74)
BLOCKS.append(block('trace','visualization',
 'Один вызов, две реализации\n\nСхема показывает выбор метода доставки. Оба объекта используют Product для имени и цены, но возвращают разную доставку.',
 'Bitta chaqiruv, ikki bajarilish\n\nSxema yetkazish metodini tanlashni ko‘rsatadi. Ikkala obyekt nom va narx uchun Productdan foydalanadi, yetkazish qiymati boshqa.',steps=[
 step('Созданы товары','Mahsulotlar yaratildi','Оба наследуют общую структуру.','Ikkalasi umumiy tuzilmani oladi.',[('book',{'class':'PhysicalProduct','price':'10000'}),('course',{'class':'DigitalProduct','price':'30000'})]),
 step('book.delivery_cost()','book.delivery_cost()','Выбрана реализация PhysicalProduct.','PhysicalProduct metodi tanlandi.',[('book',{'delivery_cost()':'5000'}),('course',{'delivery_cost()':'—'})]),
 step('course.delivery_cost()','course.delivery_cost()','Выбрана реализация DigitalProduct. Цикл не менялся.','DigitalProduct metodi tanlandi. Sikl o‘zgarmadi.',[('book',{'delivery_cost()':'5000'}),('course',{'delivery_cost()':'0'})]),
]))
s('abstraction',
 'Абстракция без нового синтаксиса\n\nКорзина будет знать только нужные возможности товара: price и delivery_cost(). Ей не нужно знать, как рассчитывается доставка внутри каждого класса. Это простая идея абстракции — работаем через важные возможности, скрывая детали.\n\nABC и abstractmethod — отдельный механизм Python. Мы его не используем и не требуем реализовать все четыре принципа отдельными декораторами.\n\nНаследование и композиция работают вместе: физический товар является Product; Cart имеет товары. Перед проектом проверьте эту разницу.',
 'Yangi sintaksissiz abstraksiya\n\nSavat mahsulotning kerakli imkoniyatlarini biladi: price va delivery_cost(). Har klass yetkazishni ichkarida qanday hisoblashini bilishi shart emas. Bu abstraksiya g‘oyasi — kerakli imkoniyat orqali ishlash, ichki detalni yashirish.\n\nABC va abstractmethod — alohida Python mexanizmi. Uni ishlatmaymiz, to‘rtta tamoyil uchun alohida dekorator talab qilmaymiz.\n\nVorislik va kompozitsiya birga ishlaydi: jismoniy mahsulot Product hisoblanadi; Cart mahsulotlarga ega. Loyiha oldidan farqni tekshiring.')
s('summary',
 'Готовы собрать магазин\n\nТеперь знакомы все приёмы проекта: Product, два наследника, super, __str__, список пар и вызов delivery_cost без проверки типа. В следующем уроке только соединяем эти части.\n\nВ задачах сначала Animal/Dog с super, затем одинаковый area у разных фигур, затем два вида товара. Задача о фигурах адаптирована из документа: Shape.area возвращает 0, без ABC и обязательного NotImplementedError.\n\nСначала пять коротких проверок, затем самостоятельный код. Новых углублений в пятом уроке не будет.',
 'Do‘konni yig‘ishga tayyormiz\n\nLoyiha usullari tanish: Product, ikki voris, super, __str__, juftlar ro‘yxati va tur tekshirmasdan delivery_cost chaqirish. Keyingi darsda shu qismlarni birlashtiramiz.\n\nMasalalarda avval Animal/Dog va super, keyin turli shakllarda bir xil area, so‘ng ikki mahsulot turi. Shakllar masalasi hujjatdan moslashtirildi: Shape.area 0 qaytaradi, ABC va majburiy NotImplementedError yo‘q.\n\nAvval beshta qisqa tekshiruv, keyin mustaqil kod. Beshinchi darsda yangi chuqur mavzu bo‘lmaydi.',task_slug='oop-lesson-44-tasks')
for args in [
 ('check-inherit','Метод родителя\n\nКакое число вернётся?','Ota metodi\n\nQaysi son qaytadi?', '''class Parent:
    def value(self):
        return 7

class Child(Parent):
    pass

print(Child().value())''',7,'Child использует Parent.value.','Child Parent.valuedan foydalanadi.'),
 ('check-override','Своя версия\n\nВведите результат.','O‘z varianti\n\nNatijani kiriting.', '''class Parent:
    def value(self):
        return 7

class Child(Parent):
    def value(self):
        return 9

print(Child().value())''',9,'Сначала находится метод Child.','Avval Child metodi topiladi.'),
 ('check-super','Дополняем результат\n\nКакое число выведется?','Natijani to‘ldiramiz\n\nQaysi son chiqadi?', '''class Parent:
    def value(self):
        return 7

class Child(Parent):
    def value(self):
        return super().value() + 2

print(Child().value())''',9,'Родитель возвращает7, наследник добавляет2.','Ota7 qaytaradi, voris2 qo‘shadi.'),
 ('check-poly','Один цикл\n\nВведите сумму.','Bitta sikl\n\nYig‘indini kiriting.', '''class A:
    def cost(self):
        return 5

class B(A):
    def cost(self):
        return 0

total = 0
for item in [A(), B(), A()]:
    total += item.cost()
print(total)''',10,'Каждый объект выбирает свой cost.','Har obyekt o‘z costini tanlaydi.'),
 ('check-init','Общее плюс своё\n\nКаков результат?','Umumiy va o‘ziga xos\n\nNatija qancha?', '''class Parent:
    def __init__(self, value):
        self.value = value

class Child(Parent):
    def __init__(self, value, extra):
        super().__init__(value)
        self.extra = extra

c = Child(10, 3)
print(c.value + c.extra)''',13,'Оба поля записаны в один c.','Ikkala maydon bitta cga yozilgan.'),
]:practice(BLOCKS,*args)
LESSON=lesson(44,'oop-inheritance','Наследование и полиморфизм','Vorislik va polimorfizm',
 'Главы11–12 PDF: общий родитель, super и разное поведение под одним именем; подготовка товаров для проекта.',
 'PDF11–12-boblari: umumiy ota, super va bir nom ostida turli amal; loyiha mahsulotlariga tayyorgarlik.',
 'Уроки41–43: методы, __str__, композиция, проверка цены. Условия и циклы.',
 '41–43-darslar: metod, __str__, kompozitsiya, narx tekshiruvi. Shart va sikllar.',
 'Создать наследника; дополнить __init__ через super; переопределить метод; обработать разные объекты одним циклом.',
 'Voris yaratish; __init__ni super bilan to‘ldirish; metodni qayta yozish; turli obyektlarni bitta siklda ishlatish.',BLOCKS)
