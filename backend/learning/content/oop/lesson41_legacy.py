from .common import lesson,block,step,PRODUCT

LESSON=lesson(41,'oop-class-instance','Класс, экземпляр и self','Klass, nusxa va self',
 'Создадим два товара и проследим, как __init__ записывает данные именно в нужный объект.',
 'Ikkita mahsulot yaratib, __init__ maʼlumotni aynan kerakli obyektga qanday yozishini kuzatamiz.',
 'Переменные, функции с аргументами и return, словари, обращение через точку. Дополнительные занятия 37–40 уже должны быть пройдены: модули, файлы и исключения.',
 'O‘zgaruvchilar, argumentli funksiyalar va return, lug‘atlar, nuqta orqali murojaat. 37–40-qo‘shimcha darslar — modullar, fayllar va istisnolar — oldin o‘tilgan bo‘lishi kerak.',
 'Объяснить разницу класса и экземпляра; создать Product; прочитать и изменить атрибут; пояснить self и __init__; отличить два объекта от двух ссылок на один объект.',
 'Klass va nusxa farqini tushuntirish; Product yaratish; atributni o‘qish va o‘zgartirish; self va __init__ni izohlash; ikkita obyektni bitta obyektga ikkita havoladan ajratish.',[
 block('why','theory',
 'Зачем товару класс\n\nВ магазине у каждого товара есть название и цена. Словарь уже умеет хранить эти данные, и для маленькой задачи его достаточно. Класс полезен, когда одинаковые данные и действия повторяются: создать товар, показать его описание, проверить цену. Мы объединяем их под понятным именем Product.\n\nКласс не делает данные правильными сам по себе: проверки мы будем писать явно. Сегодня пока учимся связывать данные с объектом.',
 'Mahsulotga klass nega kerak?\n\nDo‘kondagi har mahsulotning nomi va narxi bor. Lug‘at bularni saqlay oladi va kichik vazifaga yetadi. Bir xil maʼlumot va amallar takrorlanganda klass foydali: mahsulot yaratish, tavsifini ko‘rsatish, narxini tekshirish. Ularni tushunarli Product nomi ostida birlashtiramiz.\n\nKlass maʼlumotni o‘z-o‘zidan to‘g‘ri qilib qo‘ymaydi: tekshiruvlarni o‘zimiz yozamiz. Bugun maʼlumotni obyekt bilan bog‘lashni o‘rganamiz.'),
 block('vocabulary','theory',
 'Четыре слова на одном примере\n\nКласс Product — описание того, какие данные и действия бывают у товара. Экземпляр book — один конкретный товар, созданный вызовом Product(...). Атрибут book.price — сохранённая цена. Метод — функция класса, работающая с объектом; знакомый list.append() тоже метод.\n\nИмя переменной book не является именем класса и не передаётся в self как строка. Self — ссылка на конкретный объект, с которым сейчас работает метод.',
 'Bitta misolda to‘rtta so‘z\n\nProduct klassi mahsulotda qanday maʼlumot va amallar bo‘lishini tasvirlaydi. book nusxasi — Product(...) bilan yaratilgan bitta aniq mahsulot. book.price atributi — saqlangan narx. Metod — obyekt bilan ishlaydigan klass funksiyasi; tanish list.append() ham metod.\n\nbook o‘zgaruvchisining nomi klass nomi emas va selfga satr sifatida berilmaydi. Self — metod hozir ishlayotgan aniq obyektga havola.'),
 block('init','theory',
 '__init__: первая настройка\n\nПри Product("Notebook", 15000) Python создаёт экземпляр и вызывает его __init__. В self приходит этот экземпляр, в name — строка Notebook, в price — число 15000. self.name = name сохраняет значение в объекте.\n\n__init__ — инициализатор, а не весь механизм создания объекта; __new__ сейчас не изучаем. __init__ не возвращает товар через return. Два подчёркивания с каждой стороны и отступы важны. После первого параметра self идут обычные аргументы.',
 '__init__: dastlabki sozlash\n\nProduct("Notebook", 15000) chaqirilganda Python nusxa yaratib, uning __init__ini chaqiradi. Selfga shu nusxa, namega Notebook satri, pricega 15000 soni keladi. self.name = name qiymatni obyektga saqlaydi.\n\n__init__ — boshlang‘ich sozlovchi, obyekt yaratishning butun mexanizmi emas; __new__ni hozir o‘rganmaymiz. __init__ return bilan mahsulot qaytarmaydi. Ikki tomondagi ikkitadan pastki chiziq va chekinishlar muhim. Selfdan keyin oddiy argumentlar yoziladi.'),
 block('names','theory',
 'name и self.name — разные места\n\nname внутри __init__ — локальный параметр вызова. self.name — атрибут, который остаётся у экземпляра после завершения метода. Если написать только name = name, у объекта не появится атрибут name.\n\nПрактика за компьютером: создайте oop_41.py. Наберите первый пример, запустите python3 oop_41.py, затем поменяйте названия и цены. Сначала предскажите вывод, потом запускайте. Код на сайте не исполняет Python; результат ниже заранее проверен.',
 'name va self.name boshqa joylardir\n\n__init__ ichidagi name — chaqiruvning mahalliy parametri. self.name — metod tugagach ham nusxada qoladigan atribut. Faqat name = name yozilsa, obyektning name atributi yaratilmaydi.\n\nKompyuterdagi mashq: oop_41.py yarating. Birinchi namunani terib, python3 oop_41.py bilan ishga tushiring; keyin nom va narxlarni almashtiring. Avval natijani taxmin qiling, keyin tekshiring. Sayt Pythonni bajarmaydi; quyidagi natija oldindan tekshirilgan.'),
 block('first','code',
 'Создаём первый товар\n\nКод целиком помещается в один файл. Сначала выполняется определение класса, затем вызов Product создаёт экземпляр. Точка после book читает атрибут. Цена пока не проверяется: отрицательное число этот первый вариант примет, и это исправим на занятии 43.',
 'Birinchi mahsulotni yaratamiz\n\nKodning hammasi bitta faylga sig‘adi. Avval klass aniqlanadi, keyin Product chaqiruvi nusxa yaratadi. Bookdan keyingi nuqta atributni o‘qiydi. Narx hozircha tekshirilmaydi: bu birinchi variant manfiy sonni qabul qiladi, buni 43-darsda tuzatamiz.',
 PRODUCT+'\n\nbook = Product("Notebook", 15000)\nprint(book.name)\nprint(book.price)',output='Notebook\n15000\n'),
 block('two','code',
 'Два вызова — два экземпляра\n\nУ book и pen свои значения price. Присваивание book.price не меняет pen.price. Найдите в программе оба места, где вызывается __init__, хотя его имя мы не пишем при создании товара.',
 'Ikki chaqiruv — ikkita nusxa\n\nBook va penning price qiymatlari alohida. book.pricega yozish pen.priceni o‘zgartirmaydi. __init__ nomini yozmasak ham, dasturda u chaqiriladigan ikkala joyni toping.',
 PRODUCT+'\n\nbook = Product("Notebook", 15000)\npen = Product("Pen", 3000)\nbook.price = 17000\nprint(book.price, pen.price)',output='17000 3000\n'),
 block('alias','code',
 'Два имени могут вести к одному объекту\n\nselected = book не создаёт товар заново. Теперь selected и book указывают на один экземпляр. Поэтому изменение через selected видно и через book. is проверяет, один ли это объект; это не сравнение цен. В корзине мы ещё встретим такие ссылки.',
 'Ikkita nom bitta obyektga olib borishi mumkin\n\nselected = book mahsulotni qaytadan yaratmaydi. Selected va book bitta nusxaga ishora qiladi. Shu sabab selected orqali o‘zgarish book orqali ham ko‘rinadi. is bitta obyekt ekanini tekshiradi; bu narxlarni solishtirish emas. Savatda bunday havolalarni yana uchratamiz.',
 PRODUCT+'\n\nbook = Product("Notebook", 15000)\nselected = book\nselected.price = 18000\nprint(book.price)\nprint(selected is book)',output='18000\nTrue\n'),
 block('missing-self','code',
 'Ошибка: значение не записали в экземпляр\n\nЭтот пример намеренно неправильный. Локальное присваивание не создаёт item.name. try/except здесь показывает название ожидаемой ошибки, чтобы можно было запустить весь пример. Исправление — self.name = name, а не обработка ошибки после каждого чтения.',
 'Xato: qiymat nusxaga yozilmadi\n\nBu namuna ataylab noto‘g‘ri. Mahalliy yozish item.nameni yaratmaydi. Try/except kutilgan xato nomini ko‘rsatadi, shuning uchun butun namunani ishga tushirish mumkin. Tuzatish — har o‘qishda xatoni ushlash emas, self.name = name yozish.',
 '''class Product:
    def __init__(self, name):
        name = name

item = Product("Pen")
try:
    print(item.name)
except AttributeError:
    print("AttributeError")''',output='AttributeError\n'),
 block('trace','visualization',
 'Проследите создание двух товаров\n\nПереключайте шаги: сначала появляется экземпляр, затем заполняются его атрибуты. В последнем шаге self указывает на pen, а данные book сохраняются. Карточки — учебная схема, а не выполнение произвольного Python.',
 'Ikki mahsulot yaratilishini kuzating\n\nBosqichlarni almashtiring: avval nusxa paydo bo‘ladi, keyin atributlari to‘ladi. Oxirgi bosqichda self penga ishora qiladi, book maʼlumoti esa saqlanadi. Kartalar — o‘quv sxemasi, ixtiyoriy Pythonni bajarish emas.',steps=[
 step('Описание Product','Product tavsifi','Класс определён; экземпляров ещё нет.','Klass aniqlandi; nusxalar hali yo‘q.',[('Product',{'kind':'class','fields':'name, price'})]),
 step('Вызов Product("Notebook", 15000)','Product("Notebook", 15000) chaqiruvi','Создан первый экземпляр; self сейчас ссылается на него.','Birinchi nusxa yaratildi; self hozir unga ishora qiladi.',[('book / self',{'name':'—','price':'—'})]),
 step('Запись self.name и self.price','self.name va self.price yoziladi','Атрибуты остались в book после __init__.','__init__dan keyin atributlar bookda qoldi.',[('book',{'name':'Notebook','price':'15000'})]),
 step('Создаём pen','Penni yaratamiz','Новый self относится к другому экземпляру.','Yangi self boshqa nusxaga tegishli.',[('book',{'name':'Notebook','price':'15000'}),('pen / self',{'name':'Pen','price':'3000'})])]),
 block('count','practice',
 'Сколько экземпляров?\n\nСколько объектов Product создаст этот код? Введите число. Присваивание в selected само по себе не вызывает класс.',
 'Nechta nusxa?\n\nBu kod nechta Product obyekti yaratadi? Son kiriting. Selectedga yozishning o‘zi klassni chaqirmaydi.',
 PRODUCT+'\n\nbook = Product("Book", 25000)\npen = Product("Pen", 3000)\nselected = book',answer='2',hint_ru='Считайте вызовы Product(...), а не количество переменных.',hint_uz='O‘zgaruvchilarni emas, Product(...) chaqiruvlarini sanang.'),
 block('predict','practice',
 'Какую цену прочитает book?\n\nПредскажите число после изменения через alias. Проверяется только числовой ответ, код ученика не запускается на сервере.',
 'Book qanday narxni o‘qiydi?\n\nAlias orqali o‘zgartirilgach sonni taxmin qiling. Faqat sonli javob tekshiriladi; o‘quvchi kodi serverda bajarilmaydi.',
 PRODUCT+'\n\nbook = Product("Book", 25000)\nalias = book\nalias.price = 27000\nprint(book.price)',answer='27000',hint_ru='Alias и book ссылаются на один экземпляр.',hint_uz='Alias va book bitta nusxaga ishora qiladi.'),
 block('workshop','practice',
 'Самостоятельная работа: три товара\n\nЗа 25–30 минут создайте Product(name, price), три товара и измените цену только второго. Выведите имя и цену каждого; затем сделайте ещё одну ссылку на первый товар. Критерии: __init__ с self, атрибуты записаны через self, три отдельных вызова класса, изменение второго не меняет третий. Покажите файл преподавателю.\n\nКонтрольный вопрос: сколько разных экземпляров должно быть после создания трёх товаров и alias первого? Введите число. Проверка числа не означает проверку вашего файла. В конце объясните словами, почему self не равен строке с именем переменной.',
 'Mustaqil ish: uchta mahsulot\n\n25–30 daqiqada Product(name, price), uchta mahsulot yarating va faqat ikkinchisining narxini o‘zgartiring. Har birining nomi va narxini chiqaring; keyin birinchi mahsulotga yana havola yarating. Mezonlar: selfli __init__, atributlar self orqali yozilgan, klass uch marta alohida chaqirilgan, ikkinchi o‘zgarishi uchinchiga taʼsir qilmaydi. Faylni o‘qituvchiga ko‘rsating.\n\nNazorat: uchta mahsulot va birinchisining aliasi yaratilgach nechta turli nusxa bo‘lishi kerak? Son kiriting. Son tekshiruvi faylingiz tekshirilganini anglatmaydi. Oxirida self nega o‘zgaruvchi nomli satr emasligini tushuntiring.',answer='3',hint_ru='Новая ссылка не равна новому объекту.',hint_uz='Yangi havola yangi obyekt degani emas.')])
