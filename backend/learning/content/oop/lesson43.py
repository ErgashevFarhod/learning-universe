"""PDF chapters6(__str__),8 and10 basics. Selected, simplified scope approved by owner."""
from .common import lesson,block,step
from .pdf_support import section,practice
BLOCKS=[]
def s(*args,**kwargs):return section(BLOCKS,*args,**kwargs)
BOOK='''class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"«{self.title}», {self.author}"'''
SONG='''class Song:
    def __init__(self, title, artist, seconds):
        self.title = title
        self.artist = artist
        self.seconds = seconds

    def __str__(self):
        minutes = self.seconds // 60
        sec = self.seconds % 60
        return f"{self.artist} — {self.title} ({minutes}:{sec:02d})"'''
PLAYLIST='''class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def total_seconds(self):
        total = 0
        for song in self.songs:
            total += song.seconds
        return total

    def show(self):
        print(f"Playlist: {self.name}:")
        for i, song in enumerate(self.songs, start=1):
            print(f"  {i}. {song}")
        print(f"Total: {self.total_seconds() // 60} min")'''
PRICE='''class Product:
    def __init__(self, name, price):
        self.name = name
        self.set_price(price)

    def set_price(self, price):
        if price <= 0:
            raise ValueError("Price must be positive")
        self.price = price

    def __str__(self):
        return f"{self.name} — {self.price} UZS"'''
s('intro',
 'От отдельных объектов к совместной работе\n\nВ уроках 41–42 мы научились создавать объект и вызывать методы. Теперь сделаем понятную подпись объекта, положим объекты в список другого объекта и добавим правила изменения данных.\n\nБерём только нужные части документа: __str__ из главы 6, композицию из главы 8 и простую инкапсуляцию из главы 10. __repr__, __eq__, classmethod, staticmethod и сложное скрытие имён сейчас не требуются.\n\nПлан занятия: подпись объекта → плейлист → ссылки и обязанности → проверки цены → короткое знакомство с property. Будущий магазин использует обычный метод set_price, поэтому property в проекте не понадобится.',
 'Alohida obyektlardan hamkorlikka\n\n41–42-darslarda obyekt yaratish va metod chaqirishni o‘rgandik. Endi obyektga tushunarli matn beramiz, boshqa obyekt ichidagi ro‘yxatga joylaymiz va ma’lumotni o‘zgartirish qoidasini qo‘shamiz.\n\nHujjatdan kerakli qismlar: 6-bobdan __str__, 8-bobdan kompozitsiya, 10-bobdan sodda inkapsulyatsiya. __repr__, __eq__, classmethod, staticmethod va murakkab nom berkitish hozir kerak emas.\n\nReja: obyekt matni → pleylist → havolalar va vazifalar → narx tekshiruvi → property bilan qisqa tanishuv. Do‘konda oddiy set_price ishlatiladi, property talab qilinmaydi.',page=27)
s('str-problem',
 'Почему print(book) пока неудобен\n\nОбычный объект без __str__ получает техническое представление. Оно часто содержит имя класса и адрес; адрес меняется между запусками и не является названием книги.\n\nВ примере проверяем только начало этого текста: не пытаемся запоминать адрес. Пользователю нужна понятная подпись, которую мы зададим сами.',
 'Nega print(book) hali noqulay\n\n__str__siz oddiy obyekt texnik ko‘rinish oladi. Unda ko‘pincha klass nomi va manzil bo‘ladi; manzil har ishga tushganda o‘zgaradi va kitob nomi emas.\n\nMisolda faqat matn boshini tekshiramiz, manzilni yodlamaymiz. Foydalanuvchiga o‘zimiz belgilaydigan tushunarli matn kerak.',
 '''class Book:
    def __init__(self, title):
        self.title = title

book = Book("Small Book")
print(str(book).startswith("<__main__.Book object at "))''','True\n',page=27)
s('str',
 '__str__ возвращает строку\n\n1. __str__ — специальный метод с двумя подчёркиваниями с каждой стороны. Мы описываем его в классе, Python использует его при str(book), print(book) и подстановке в f-строку.\n\n2. return возвращает текст. Сам метод ничего не печатает: печать делает внешний print.\n\n3. Значения title и author берутся у текущего объекта через self. Один метод подходит всем книгам.\n\nЕсли книга лежит внутри списка, print списка использует другое представление. Пока выводите книги циклом по одной, а __repr__ оставим за рамками занятия.',
 '__str__ satr qaytaradi\n\n1. __str__ — ikki tomonida ikkitadan pastki chiziqli maxsus metod. Uni klassda yozamiz; Python str(book), print(book) va f-satrga qo‘yishda ishlatadi.\n\n2. return matn qaytaradi. Metodning o‘zi chop etmaydi, tashqi print chiqaradi.\n\n3. title va author joriy obyektdan self orqali olinadi. Bitta metod barcha kitoblarga mos.\n\nKitob ro‘yxat ichida bo‘lsa, ro‘yxat boshqa tasvirlash usulini ishlatadi. Hozir kitoblarni siklda bittadan chiqaring; __repr__ni bu darsga qo‘shmaymiz.',
 BOOK+'\n\nb = Book("Big Book", "Ben")\nprint(b)\nprint(str(b))\nprint(f"Read: {b}")','«Big Book», Ben\n«Big Book», Ben\nRead: «Big Book», Ben\n',page=28)
s('str-error',
 'Ошибка: print вместо return\n\n1. print внутри __str__ успевает вывести название. Но после завершения метод неявно возвращает None.\n\n2. Python ждёт строку, получает None и вызывает TypeError. Наличие текста на экране ещё не означает, что метод написан правильно.\n\n3. Исправление: return self.title. Здесь исключение поймано только для краткого показа типа ошибки.',
 'Xato: return o‘rniga print\n\n1. __str__ ichidagi print nomni chiqaradi. Ammo metod oxirida yashirin None qaytadi.\n\n2. Python satr kutadi, None olib TypeError chiqaradi. Ekranda matn ko‘ringani metod to‘g‘ri degani emas.\n\n3. Tuzatish: return self.title. Misolda uzun traceback o‘rniga istisno turi ko‘rsatilgan.',
 '''class Book:
    def __init__(self, title):
        self.title = title

    def __str__(self):
        print(self.title)

try:
    print(Book("Small Book"))
except TypeError:
    print("TypeError")''','Small Book\nTypeError\n',page=28)
s('composition',
 'Глава 8. Объект имеет другие объекты\n\nКомпозиция — строим программу из взаимодействующих объектов. Машина имеет двигатель; плейлист содержит песни; корзина содержит товары.\n\nЗдесь используем слово «композиция» в учебном смысле документа: один объект хранит ссылки на другие. Песня при этом может существовать отдельно или входить в несколько плейлистов.\n\nКаждый класс получает понятную работу: Song знает песню и её длительность, Playlist управляет списком. Не нужно переносить все поля песни в сам Playlist.',
 '8-bob. Obyekt boshqa obyektlarni saqlaydi\n\nKompozitsiya — hamkor obyektlardan dastur tuzish. Mashinada dvigatel, pleylistda qo‘shiqlar, savatda mahsulotlar bor.\n\nHujjatdagi o‘quv ma’nosini ishlatamiz: bir obyekt boshqalarga havola saqlaydi. Qo‘shiq alohida yashashi yoki bir nechta pleylistga kirishi mumkin.\n\nHar klassning aniq vazifasi bor: Song qo‘shiq va davomiyligini biladi, Playlist ro‘yxatni boshqaradi. Qo‘shiqning barcha maydonini Playlistga ko‘chirish shart emas.',page=36)
s('song',
 'Сначала отдельная песня\n\n1. Song сохраняет три обычных атрибута. seconds — число секунд, а не готовый текст времени.\n\n2. // делит нацело, % даёт остаток: 215 секунд — 3 минуты и 35 секунд.\n\n3. :02d в f-строке дополняет целое число нулём до двух цифр: 8 превращается в 08. Это только оформление строки, исходное seconds не меняется.\n\n4. Плейлисту позже достаточно print(song). Он не должен заново вычислять красивую подпись.',
 'Avval alohida qo‘shiq\n\n1. Song uchta oddiy atributni saqlaydi. seconds tayyor vaqt matni emas, soniyalardir.\n\n2. // butun bo‘linma, % qoldiqni beradi: 215 soniya — 3 daqiqa 35 soniya.\n\n3. f-satrdagi :02d butun sonni ikki xonaga nol bilan to‘ldiradi: 8 → 08. Bu matn ko‘rinishi, seconds o‘zgarmaydi.\n\n4. Keyin pleylist uchun print(song) yetarli. U chiroyli matnni yana hisoblamaydi.',
 SONG+'\n\nprint(Song("Morning", "Band A", 215))\nprint(Song("Quiet", "Band C", 548))','Band A — Morning (3:35)\nBand C — Quiet (9:08)\n',page=36)
s('playlist',
 'Плейлист хранит объекты Song\n\n1. self.songs = [] создаётся внутри __init__: у каждого плейлиста свой список.\n\n2. add(song) сохраняет объект, а не только song.title. Поэтому позже доступны и seconds, и artist, и __str__.\n\n3. total_seconds() проходит по объектам и складывает song.seconds. Начальный total = 0 делает пустой плейлист корректным.\n\n4. show() использует enumerate(..., start=1): знакомый цикл с порядковыми номерами. Формат каждой песни поручен её __str__.\n\nРезультат 17 минут — целые минуты из 1075 секунд. Остаток секунд в итоговой строке документа намеренно не показывается.',
 'Pleylist Song obyektlarini saqlaydi\n\n1. self.songs = [] __init__ ichida yaratiladi: har pleylistning o‘z ro‘yxati bor.\n\n2. add(song) faqat song.titleni emas, obyektni saqlaydi. Shu sabab seconds, artist va __str__ ham mavjud.\n\n3. total_seconds() obyektlarni aylanib song.secondsni qo‘shadi. total = 0 bo‘sh pleylist uchun ham ishlaydi.\n\n4. show() enumerate(..., start=1) bilan tartib raqamini oladi. Har qo‘shiq matnini uning __str__i beradi.\n\n17 daqiqa — 1075 soniyaning butun daqiqalari. Hujjatdagi yakuniy satrda qolgan soniyalar ko‘rsatilmaydi.',
 SONG+'\n\n'+PLAYLIST+'\n\np = Playlist("Study")\np.add(Song("Morning", "Band A", 215))\np.add(Song("Rain", "Band B", 312))\np.add(Song("Quiet", "Band C", 548))\np.show()',
 'Playlist: Study:\n  1. Band A — Morning (3:35)\n  2. Band B — Rain (5:12)\n  3. Band C — Quiet (9:08)\nTotal: 17 min\n',page=37)
s('shared-reference',
 'Одна песня в двух плейлистах\n\n1. study и sport — разные объекты с отдельными списками.\n\n2. В оба списка добавлена одна переменная song. Сохраняется ссылка на один Song, копии песни не создаются.\n\n3. Изменение song.title видно в обоих плейлистах. Это ожидаемое поведение ссылок.\n\n4. Пустой плейлист empty остаётся пустым: общая песня и общий список — разные ситуации. Вопрос: сколько объектов Song создано в примере?',
 'Bitta qo‘shiq ikki pleylistda\n\n1. study va sport — alohida ro‘yxatli turli obyektlar.\n\n2. Ikkalasiga bitta song qo‘shildi. Bitta Songga havola saqlanadi, yangi qo‘shiq nusxalari yaratilmaydi.\n\n3. song.title o‘zgarsa ikkala pleylistda ko‘rinadi. Bu havolalarning kutilgan xatti-harakati.\n\n4. empty bo‘sh qoladi: umumiy qo‘shiq bilan umumiy ro‘yxat boshqa holatlar. Savol: misolda nechta Song yaratildi?',
 SONG+'\n\n'+PLAYLIST+'\n\nsong = Song("Morning", "Band A", 215)\nstudy = Playlist("Study")\nsport = Playlist("Sport")\nempty = Playlist("Empty")\nstudy.add(song)\nsport.add(song)\nsong.title = "Good morning"\nprint(study.songs[0].title)\nprint(sport.songs[0].title)\nprint(len(empty.songs))', 'Good morning\nGood morning\n0\n',page=37)
BLOCKS.append(block('trace','visualization',
 'Схема ссылок\n\nСледите за именем одного объекта song. Плейлисты содержат ссылку на него, а не копию. Смена подписи не меняет количество песен.',
 'Havolalar sxemasi\n\nBitta song nomini kuzating. Pleylistlar nusxa emas, unga havola saqlaydi. Nom o‘zgarsa qo‘shiqlar soni o‘zgarmaydi.',steps=[
 step('Создали песню','Qo‘shiq yaratildi','Один Song и два пустых списка.','Bitta Song va ikkita bo‘sh ro‘yxat.',[('song',{'title':'Morning'}),('study',{'songs':'[]'}),('sport',{'songs':'[]'})]),
 step('Добавили в оба','Ikkalasiga qo‘shildi','Две ссылки на один song.','Bitta songga ikkita havola.',[('song',{'title':'Morning'}),('study',{'songs':'[song]'}),('sport',{'songs':'[song]'})]),
 step('Поменяли название','Nomi o‘zgardi','Оба плейлиста читают новое название.','Ikkala pleylist yangi nomni o‘qiydi.',[('song',{'title':'Good morning'}),('study',{'songs':'[song]'}),('sport',{'songs':'[song]'})]),
]))
s('has-is',
 '«Имеет» — не то же, что «является»\n\nПлейлист имеет песню, но не является песней. Поэтому Playlist хранит Song внутри списка, а не наследуется от Song.\n\nСобака является животным: это пример для следующего урока о наследовании. Пока выбирайте связь по смыслу, а не ради короткой записи.\n\nВ будущем магазине Cart имеет товары. Она не является Product. Для каждой части будет свой небольшой класс.',
 '«Ega» va «hisoblanadi» boshqa-boshqa\n\nPleylistda qo‘shiq bor, ammo pleylist qo‘shiq emas. Shu sabab Playlist Songdan meros olmaydi, Songni ro‘yxatda saqlaydi.\n\nIt hayvon hisoblanadi: bu keyingi darsdagi vorislik misoli. Aloqani qisqa kod uchun emas, ma’nosiga qarab tanlang.\n\nDo‘konda Cart mahsulotlarni saqlaydi. Uning o‘zi Product emas. Har qismga kichik klass ajratamiz.',page=38)
s('rows',
 'Товар и количество в одной строке\n\n1. Кортеж (book, 2) объединяет ссылку на товар и количество. Это обычный кортеж из Python, не новый вид класса.\n\n2. for product, quantity in items распаковывает каждую пару в две переменные.\n\n3. product.price * quantity — стоимость строки. Корзина сложит такие строки знакомым циклом.\n\nВ документе такой способ хранения используется в магазине. Сейчас разбираем его отдельно, чтобы в пятом уроке не было нового синтаксиса. Каждый add в нашем проекте будет добавлять отдельную строку.',
 'Mahsulot va miqdor bitta qatorda\n\n1. (book, 2) korteji mahsulot havolasi va miqdorni birlashtiradi. Bu Pythondagi oddiy kortej, yangi klass turi emas.\n\n2. for product, quantity in items har juftni ikki o‘zgaruvchiga ajratadi.\n\n3. product.price * quantity — qator qiymati. Savat bunday qatorlarni tanish sikl bilan jamlaydi.\n\nHujjat do‘konida shu saqlash usuli bor. Beshinchi darsda yangi sintaksis bo‘lmasligi uchun hozir alohida ko‘ramiz. Loyihada har add alohida qator qo‘shadi.',
 '''class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price'''+ '\n\nbook = Product("Book", 10000)\npen = Product("Pen", 3000)\nitems = [(book, 2), (pen, 3)]\nresult = 0\nfor product, quantity in items:\n    print(product.name, quantity)\n    result += product.price * quantity\nprint(result)', 'Book 2\nPen 3\n29000\n',page=74)
s('encapsulation',
 'Глава 10. Данные и правила рядом\n\nИнкапсуляция — объединяем данные с методами и даём понятные способы работы с ними. Аналогия из документа: у банкомата есть кнопки пополнения и снятия, каждая проверяет действие.\n\nСамо слово class ничего не защищает. В простом классе можно записать отрицательную цену напрямую. Для учебного проекта договоримся менять её методом set_price с проверкой.\n\nИмена с одним подчёркиванием обозначают внутреннюю деталь по соглашению. Это не пароль и не запрет Python. Двойные подчёркивания и name mangling сейчас не изучаем.',
 '10-bob. Ma’lumot va qoida yonma-yon\n\nInkapsulyatsiya — ma’lumot va metodlarni birlashtirib, ular bilan ishlashning tushunarli yo‘lini berish. Hujjatdagi o‘xshatish: bankomatning pul qo‘shish va yechish tugmalari amalni tekshiradi.\n\nclass so‘zining o‘zi himoya qilmaydi. Oddiy klassda narxga manfiy sonni bevosita yozish mumkin. O‘quv loyihasida uni tekshiruvchi set_price orqali o‘zgartirishga kelishamiz.\n\nBitta pastki chiziq ichki detalni kelishuv bilan belgilaydi. Bu parol yoki Python taqiqi emas. Ikkita chiziq va name manglingni hozir o‘tmaymiz.',page=42)
s('set-price',
 'Обычный метод с проверкой цены\n\n1. __init__ вызывает self.set_price(price). И начальная цена, и последующие изменения проходят одну проверку.\n\n2. Если price <= 0, ValueError возникает до присваивания. Прежняя цена сохраняется.\n\n3. После успешной проверки self.price получает новое значение. В учебных примерах цены — целые сумы; проверку всех возможных типов не усложняем.\n\nВажно: product.price = -5 всё ещё обойдёт этот метод. Это простой согласованный интерфейс, а не полная защита от прямой записи. В проекте используем set_price.',
 'Narxni tekshiruvchi oddiy metod\n\n1. __init__ self.set_price(price)ni chaqiradi. Boshlang‘ich va keyingi narx bitta tekshiruvdan o‘tadi.\n\n2. price <= 0 bo‘lsa, yozishdan oldin ValueError yuz beradi. Oldingi narx saqlanadi.\n\n3. Tekshiruvdan keyin self.price yangi qiymat oladi. Misollarda narx butun so‘m; barcha turlarni tekshirib murakkablashtirmaymiz.\n\nMuhim: product.price = -5 bu metodni chetlab o‘tadi. Bu to‘liq himoya emas, kelishilgan sodda interfeys. Loyihada set_price ishlatamiz.',
 PRICE+'\n\np = Product("Book", 10000)\np.set_price(12000)\nprint(p)\ntry:\n    p.set_price(-5)\nexcept ValueError:\n    print("ValueError")\nprint(p.price)', 'Book — 12000 UZS\nValueError\n12000\n',page=44)
s('property',
 'Дополнительно: property без углубления\n\n1. @property позволяет читать price как атрибут, хотя внутри вызывается метод чтения. _price — внутреннее место хранения по соглашению.\n\n2. @price.setter связывает запись p.price = 12000 с проверяющим методом. В этой версии и __init__ использует ту же запись.\n\n3. return в чтении возвращает _price, setter проверяет и записывает _price. Нельзя внутри setter писать self.price = value: это снова вызовет setter.\n\nЭто короткое знакомство со способом из документа. Реализовывать декораторы и учить их внутреннее устройство не нужно. В итоговом магазине оставим обычный set_price из предыдущего блока.',
 'Qo‘shimcha: property bilan qisqa tanishuv\n\n1. @property price atribut kabi o‘qilishini beradi, ichkarida o‘qish metodi ishlaydi. _price — kelishuv bo‘yicha ichki saqlash joyi.\n\n2. @price.setter p.price = 12000 yozuvini tekshiruvchi metod bilan bog‘laydi. Bu variantning __init__i ham shu yozuvni ishlatadi.\n\n3. O‘qish metodi _priceni qaytaradi, setter uni tekshirib yozadi. Setter ichida self.price = value yozmang: setter yana chaqiriladi.\n\nBu hujjatdagi usul bilan qisqa tanishuv. Dekorator ichki tuzilishini o‘rganish shart emas. Yakuniy do‘konda oldingi oddiy set_price qoladi.',
 '''class PriceProduct:
    def __init__(self, price):
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Price must be positive")
        self._price = value

p = PriceProduct(10000)
p.price = 12000
print(p.price)
try:
    p.price = -5
except ValueError:
    print("ValueError")
print(p.price)''','12000\nValueError\n12000\n',page=46)
s('summary',
 'Что теперь умеем\n\n__str__ даёт подпись, композиция связывает объекты, методы держат правила рядом с данными. Теперь корзина может хранить товары, не превращаясь в товар.\n\nПроверьте пять коротких примеров во вкладке «Практика». В задачах: подпись книги, школьный класс и небольшой каталог с проверкой цены. Первая задача содержит каркас, остальные редакторы пустые.\n\nЗадачи книги и школьного класса упрощены по документу: без __repr__/__eq__, без поиска лучшего ученика через новые приёмы. Следующий урок — наследование и один метод у разных объектов.',
 'Endi nimalarni bilamiz\n\n__str__ obyekt matnini beradi, kompozitsiya obyektlarni bog‘laydi, metodlar qoidani ma’lumot yonida saqlaydi. Savat mahsulot bo‘lmasdan mahsulotlarni saqlay oladi.\n\n«Mashq»dagi beshta qisqa misolni tekshiring. Masalalar: kitob matni, maktab sinfi va narxi tekshiriladigan kichik katalog. Birinchi masalada karkas, qolgan muharrirlar bo‘sh.\n\nKitob va sinf masalalari hujjatdan soddalashtirildi: __repr__/__eq__ hamda yangi usul bilan eng yaxshi o‘quvchini izlash yo‘q. Keyingi dars — vorislik va turli obyektlarda bir xil metod.',task_slug='oop-lesson-43-tasks')
for args in [
 ('check-str','Длина подписи\n\nСколько символов вернёт len(str(b))?','Matn uzunligi\n\nlen(str(b)) nechta belgi beradi?', '''class Book:
    def __str__(self):
        return "Book"

b = Book()
print(len(str(b)))''',4,'Сначала str(b) возвращает строку Book.','Avval str(b) Book satrini qaytaradi.'),
 ('check-composition','Объект в списке\n\nКакое число напечатает код?','Ro‘yxatdagi obyekt\n\nKod qaysi sonni chiqaradi?', '''class Song:
    def __init__(self, seconds):
        self.seconds = seconds

songs = [Song(60), Song(90)]
total = 0
for song in songs:
    total += song.seconds
print(total)''',150,'Сложите секунды двух песен.','Ikki qo‘shiq soniyalarini qo‘shing.'),
 ('check-reference','Ссылка, не копия\n\nВведите результат print.','Nusxa emas, havola\n\nprint natijasini kiriting.', '''class Product:
    def __init__(self, price):
        self.price = price

p = Product(10)
items = [p]
p.price = 20
print(items[0].price)''',20,'В items находится тот же p.','items ichida o‘sha p turibdi.'),
 ('check-quantity','Стоимость строки\n\nКакова сумма?','Qator qiymati\n\nSumma qancha?', '''class Product:
    def __init__(self, price):
        self.price = price

items = [(Product(100), 2), (Product(50), 3)]
total = 0
for product, quantity in items:
    total += product.price * quantity
print(total)''',350,'100 × 2 плюс 50 × 3.','100 × 2 va 50 × 3ni qo‘shing.'),
 ('check-validation','Проверка до записи\n\nКакая цена останется?','Yozishdan oldin tekshirish\n\nQaysi narx qoladi?',PRICE+'\n\np = Product("Pen", 3000)\ntry:\n    p.set_price(0)\nexcept ValueError:\n    pass\nprint(p.price)',3000,'Исключение возникает до self.price = price.','Istisno self.price = pricedan oldin yuz beradi.'),
]:practice(BLOCKS,*args)
LESSON=lesson(43,'oop-encapsulation-composition','Объекты вместе: подписи, композиция и правила','Obyektlar birga: matn, kompozitsiya va qoidalar',
 'Выбранные части глав 6,8,10 PDF: __str__, список объектов, ссылки и простая проверка цены.',
 'PDFning 6,8,10-boblaridan: __str__, obyektlar ro‘yxati, havolalar va sodda narx tekshiruvi.',
 'Уроки41–42: атрибуты, методы, self, return. Списки, кортежи, циклы и исключения.',
 '41–42-darslar: atribut, metod, self, return. Ro‘yxat, kortej, sikl va istisnolar.',
 'Писать __str__; хранить объекты в другом объекте; понимать ссылки; проверять цену методом; узнавать property без обязательного использования.',
 '__str__ yozish; obyektlarni boshqa obyektda saqlash; havolani tushunish; narxni metod bilan tekshirish; propertyni tanish, ammo majburiy ishlatmaslik.',BLOCKS)
