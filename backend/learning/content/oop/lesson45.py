"""Simplified PDF chapter14: assemble only constructs already taught in41–44."""
from .common import lesson,block,step
from .pdf_support import section,practice
from .simple_shop import PRODUCT,TYPES,CART,SHOP_CLASSES,DEMO,DEMO_OUTPUT
BLOCKS=[]
def s(*args,**kwargs):return section(BLOCKS,*args,**kwargs)
s('requirements',
 'Проект: небольшой консольный магазин\n\nСегодня соединяем уже изученное. Это программа Python, а не сайт Django. Она создаёт товары, добавляет их в корзину и печатает сумму. Базы, входа, оплаты, склада и истории заказов здесь нет.\n\nВыбрали упрощение главы 14 документа: обычный Product вместо ABC, set_price вместо property, открытый список вместо __items, без __len__ и классов оплаты. Все нужные конструкции разобраны в 43–44.\n\nРезультат урока: собственный файл с Product, PhysicalProduct, DigitalProduct и Cart. Сначала прочитайте требования и попробуйте написать части сами; полный пример ниже нужен для разбора и сверки.\n\nПлан 120 мин:15 требования/ручной расчёт,30 сборка частей,15 разбор ссылок,40 самостоятельные задачи,20 проверка и объяснение.',
 'Loyiha: kichik konsol do‘koni\n\nBugun o‘rganilgan qismlarni birlashtiramiz. Bu Django sayti emas, Python dasturi. Mahsulot yaratadi, savatga qo‘shadi va summani chiqaradi. Baza, kirish, to‘lov, ombor va buyurtma tarixi yo‘q.\n\nHujjat14-bobi soddalashtirildi: ABC o‘rniga oddiy Product, property o‘rniga set_price, __items o‘rniga ochiq ro‘yxat, __len__ va to‘lov klasslari yo‘q. Kerakli usullar43–44da o‘tilgan.\n\nNatija: Product, PhysicalProduct, DigitalProduct va Cart yozilgan o‘z faylingiz. Avval talabni o‘qib qismlarni o‘zingiz yozing; to‘liq misol tahlil va solishtirish uchun.\n\n120daqiqa reja:15talab/qo‘lda hisob,30qismlar,15havola tahlili,40mustaqil masala,20tekshiruv va izoh.',page=73)
s('rules',
 'Сначала договоримся о правилах\n\nЦены вводим целым числом сумов больше 0. Количество — целое число от 1. Эти условия входных данных принимаем заранее: проект не проверяет все типы и не принимает данные веб-формы.\n\nФизический товар: доставка 5000 за одну строку корзины. Цифровой:0. Вес храним как характеристику, но тариф от него не зависит. Это наше упрощение документа.\n\nОдин add создаёт одну строку. Два одинаковых add не объединяются: две строки означают две доставки. Две единицы в одной строке означают одну доставку. Правило учебное, не универсальный тариф интернет-магазина.\n\nКорзины независимы. Пока товар в корзине, она читает его текущую цену. Заказ со снимком старой цены здесь не реализуем.',
 'Avval qoidalarni kelishamiz\n\nNarx noldan katta butun so‘m. Miqdor1dan boshlangan butun son. Bu kirish shartlari oldindan qabul qilinadi: loyiha barcha turlarni tekshirmaydi, veb-forma ma’lumotini olmaydi.\n\nJismoniy mahsulot: savatning bitta qatori uchun5000. Raqamli:0. Vazn tavsif sifatida saqlanadi, tarif unga bog‘liq emas. Bu hujjat soddalashtirilishi.\n\nHar add bitta qator yaratadi. Bir xil ikki add birlashmaydi: ikki qator ikki yetkazish. Bitta qatordagi ikki dona bir yetkazish. Bu o‘quv qoidasi, barcha do‘konlar tarifi emas.\n\nSavatlar mustaqil. Mahsulot savatda turganda uning joriy narxi o‘qiladi. Eski narx nusxasini saqlaydigan buyurtma qilmaymiz.',page=74)
s('responsibilities',
 'Четыре небольших класса\n\nProduct хранит name и price, проверяет цену через set_price и возвращает подпись через __str__.\n\nPhysicalProduct дополняет Product весом и возвращает доставку 5000. DigitalProduct использует общие поля, возвращает доставку 0. Это наследование и полиморфизм.\n\nCart хранит список пар (product, quantity), добавляет строку, считает total и показывает show. Это композиция: корзина имеет товары, но не является товаром.\n\nНе добавляем класс CartItem, Order или Payment: для текущего закрепления достаточно уже знакомого кортежа и четырёх классов.',
 'To‘rtta kichik klass\n\nProduct name va priceni saqlaydi, set_price bilan narxni tekshiradi, __str__ orqali matn qaytaradi.\n\nPhysicalProduct Productga vazn qo‘shib5000 yetkazish qaytaradi. DigitalProduct umumiy maydonlarni ishlatib0 qaytaradi. Bu vorislik va polimorfizm.\n\nCart (product, quantity) juftlari ro‘yxatini saqlaydi, qator qo‘shadi, total hisoblaydi va show bilan ko‘rsatadi. Bu kompozitsiya: savatda mahsulot bor, ammo savat mahsulot emas.\n\nCartItem, Order yoki Payment qo‘shmaymiz: tanish kortej va to‘rtta klass yetarli.',page=74)
s('product',
 'Шаг 1. Базовый товар\n\n1. Это тот же Product, который разобрали в 44. __init__ сохраняет имя и вызывает знакомый метод проверки цены.\n\n2. set_price отклоняет ноль и отрицательное значение до записи. Если цена корректна, сохраняет self.price.\n\n3. __str__ только возвращает строку. delivery_cost по умолчанию возвращает 0.\n\nНа этом шаге проверьте создание, подпись и изменение цены. Не пишите корзину, пока отдельный товар не работает.',
 '1-qadam. Asosiy mahsulot\n\n1. Bu44-darsdagi Product. __init__ nomni saqlab, tanish narx tekshiruvini chaqiradi.\n\n2. set_price nol va manfiy qiymatni yozishdan oldin rad etadi. To‘g‘ri narx self.pricega saqlanadi.\n\n3. __str__ faqat satr qaytaradi. delivery_cost odatda0 qaytaradi.\n\nAvval yaratish, matn va narx o‘zgarishini tekshiring. Alohida mahsulot ishlamaguncha savat yozmang.',
 PRODUCT+'\n\np = Product("Pen", 3000)\nprint(p)\np.set_price(4000)\nprint(p)\nprint(p.delivery_cost())','Pen — 3000 UZS\nPen — 4000 UZS\n0\n',page=73)
s('types',
 'Шаг 2. Наследники\n\n1. PhysicalProduct использует super().__init__, затем сохраняет weight_kg. Все данные находятся в одном объекте.\n\n2. delivery_cost переопределён в обоих классах. Cart позже вызовет один метод и получит нужную стоимость.\n\n3. DigitalProduct не пишет __init__, поэтому использует родительский. Ему достаточно имени и цены, вес не передаём.\n\nПроверьте оба объекта отдельно. Повторно копировать проверку цены и __str__ в наследников не нужно.',
 '2-qadam. Vorislar\n\n1. PhysicalProduct super().__init__ni chaqirib, weight_kgni saqlaydi. Barcha ma’lumot bitta obyektda.\n\n2. delivery_cost ikkala klassda qayta yozilgan. Cart keyin bitta metodni chaqirib kerakli narxni oladi.\n\n3. DigitalProduct __init__ yozmagan, otanikini ishlatadi. Unga nom va narx yetarli, vazn uzatilmaydi.\n\nIkkala obyektni alohida tekshiring. Narx tekshiruvi va __str__ni vorislarga ko‘chirish shart emas.',
 PRODUCT+'\n\n'+TYPES+'\n\nbook = PhysicalProduct("Book", 10000, 0.5)\ncourse = DigitalProduct("Python Course", 30000)\nprint(book)\nprint(book.delivery_cost())\nprint(course)\nprint(course.delivery_cost())','Book — 10000 UZS\n5000\nPython Course — 30000 UZS\n0\n',page=74)
s('cart-add',
 'Шаг 3. Свой список и добавление пары\n\n1. self.items = [] записан в __init__, поэтому новая корзина начинается отдельно.\n\n2. add получает товар и quantity=1. Это уже знакомое значение параметра по умолчанию.\n\n3. Проверка quantity < 1 идёт до append. При ошибке список не меняется. Затем сохраняем пару (product, quantity), разобранную в 43.\n\n4. Список хранит ссылку на товар. Этот шаг ещё не считает итог — сначала проверяем структуру данных.',
 '3-qadam. Shaxsiy ro‘yxat va juft qo‘shish\n\n1. self.items = [] __init__da, shu sabab yangi savat alohida boshlanadi.\n\n2. add mahsulot va quantity=1 oladi. Bu tanish standart parametr.\n\n3. quantity < 1 appenddan oldin tekshiriladi. Xatoda ro‘yxat o‘zgarmaydi. Keyin43-darsdagi (product, quantity) juftini saqlaymiz.\n\n4. Ro‘yxat mahsulotga havola saqlaydi. Bu qadamda hali summa hisoblanmaydi, avval tuzilmani tekshiramiz.',
 PRODUCT+'''

class Cart:
    def __init__(self):
        self.items = []

    def add(self, product, quantity=1):
        if quantity < 1:
            raise ValueError("Count must be at least 1")
        self.items.append((product, quantity))

book = Product("Book", 10000)
cart = Cart()
cart.add(book, 2)
product, quantity = cart.items[0]
print(product.name, quantity)
print(len(cart.items))''','Book 2\n1\n',page=74)
s('total',
 'Шаг 4. Итог без проверки типа товара\n\n1. total начинает с result = 0, затем распаковывает каждую пару.\n\n2. К сумме прибавляется product.price * quantity. Доставка product.delivery_cost() прибавляется отдельно, один раз за строку.\n\n3. Здесь нет if PhysicalProduct или if DigitalProduct. Нужную реализацию выбирает сам объект.\n\n4. return отдаёт число. show займётся печатью позже. Пустой список даёт 0 — цикл не выполняется. Ни один вызов total не изменяет корзину.',
 '4-qadam. Mahsulot turini tekshirmasdan summa\n\n1. total result = 0dan boshlanib har juftni ajratadi.\n\n2. product.price * quantity summaga qo‘shiladi. product.delivery_cost() alohida, qator uchun bir marta qo‘shiladi.\n\n3. Bu yerda if PhysicalProduct yoki if DigitalProduct yo‘q. Mos metodni obyekt tanlaydi.\n\n4. return son qaytaradi, show keyin chiqaradi. Bo‘sh ro‘yxat0 beradi, sikl ishlamaydi. total savatni o‘zgartirmaydi.',
 SHOP_CLASSES+'\n\n'+DEMO.replace('cart.show()','print(cart.total())\nprint(cart.total())\nprint(Cart().total())'),'55000\n55000\n0\n',page=74)
s('manual-total',
 'Посчитаем до запуска\n\nКнига:10000 × 2 =20000. Одна физическая строка: доставка 5000. Получаем 25000.\n\nКурс:30000 × 1 =30000. Цифровая доставка 0.\n\nВместе 25000 +30000 =55000. Здесь две строки и три единицы товара — это разные количества.\n\nЕсли получилось 60000, проверьте, не умножили ли доставку книги на 2. Если 50000 — не забыли ли доставку вообще? В документе другая формула, поэтому его 693400 к нашей упрощённой корзине не относится.',
 'Ishga tushirishdan oldin hisoblaymiz\n\nKitob:10000 × 2 =20000. Bitta jismoniy qator uchun5000 yetkazish. Total25000.\n\nKurs:30000 × 1 =30000. Raqamli yetkazish0.\n\nTotal25000 +30000 =55000. Ikki qator va uch dona mahsulot — boshqa miqdorlar.\n\n60000 chiqsa, yetkazishni2ga ko‘paytirmadingizmi?50000 chiqsa, yetkazish esdan chiqdimi? Hujjat formulasi boshqa, uning693400 natijasi bizning sodda savatga tegishli emas.',page=76)
s('show',
 'Шаг 5. Показываем содержимое\n\n1. if not self.items проверяет пустой список. Сообщение и ранний return заканчивают show. Это обычный метод, без __len__.\n\n2. В цикле f-строка {product} использует уже написанный __str__. Корзина не собирает подпись товара вручную.\n\n3. Последняя строка вызывает self.total(), то есть другой метод того же объекта — как Rectangle.describe в 42.\n\nshow ничего не оплачивает и не удаляет. Его можно вызвать повторно, содержимое остаётся тем же.',
 '5-qadam. Tarkibni ko‘rsatamiz\n\n1. if not self.items bo‘sh ro‘yxatni tekshiradi. Xabar va erta return showni tugatadi. Bu __len__siz oddiy metod.\n\n2. Sikldagi {product} f-satri yozilgan __str__dan foydalanadi. Savat mahsulot matnini qo‘lda yig‘maydi.\n\n3. Oxirgi satr self.total() — shu obyektning boshqa metodini chaqiradi,42dagi Rectangle.describe kabi.\n\nshow to‘lov qilmaydi va hech narsani o‘chirmaydi. Takror chaqirilsa ham tarkib o‘sha.',
 SHOP_CLASSES+'\n\n'+DEMO,DEMO_OUTPUT,page=74)
s('full-program',
 'Полная программа для сверки\n\nВсе четыре класса собраны в одном файле. Сначала определения Product и наследников, затем Cart, затем создание объектов и вызовы. Нового синтаксиса нет.\n\nИспользуйте этот блок для разбора связей после собственной попытки. Чтобы запускать в задачах, скопируйте код целиком; вызовы без определений классов дадут NameError.\n\nНайдите в коде: один общий __str__, два метода доставки, один список на корзину, проверку до append, return числа и отдельную печать. Объясните каждое место своими словами.',
 'Solishtirish uchun to‘liq dastur\n\nTo‘rtta klass bitta faylda. Avval Product va vorislar, keyin Cart, so‘ng obyekt va chaqiruvlar. Yangi sintaksis yo‘q.\n\nMustaqil urinishdan keyin aloqalarni tahlil qiling. Masalada bajarish uchun kodni to‘liq ko‘chiring; klasssiz chaqiruv NameError beradi.\n\nBitta umumiy __str__, ikkita yetkazish metodi, har savatga bitta ro‘yxat, appenddan oldin tekshiruv, son qaytarish va alohida chop etishni toping. Har birini o‘z so‘zingiz bilan tushuntiring.',
 SHOP_CLASSES+'\n\n'+DEMO,DEMO_OUTPUT,page=75)
s('validation',
 'Отказ не должен менять данные\n\n1. set_price(0) отклоняется: у book остаётся 10000.\n\n2. cart.add(book, 0) отклоняется до добавления пары: корзина остаётся пустой.\n\n3. Цена и количество проверяются в разных классах по их обязанностям. Product не должен знать, сколько единиц лежит в Cart.\n\nВ этой учебной версии прямое book.price = ... обходит set_price, а items можно изменить снаружи. Мы это не называем полной защитой. Пользуемся согласованными методами, не добавляем скрытые поля и property в проект.',
 'Rad etish ma’lumotni buzmasin\n\n1. set_price(0) rad etiladi, bookda10000 qoladi.\n\n2. cart.add(book, 0) juft qo‘shilishidan oldin rad etiladi, savat bo‘sh qoladi.\n\n3. Narx va miqdor o‘z vazifasiga ko‘ra boshqa klasslarda tekshiriladi. Product Cartdagi dona sonini bilishi shart emas.\n\nBu o‘quv variantida book.price = ... set_priceni chetlab o‘tadi, itemsni tashqaridan o‘zgartirish mumkin. Buni to‘liq himoya demaymiz. Kelishilgan metoddan foydalanamiz, loyihaga yashirin maydon yoki property qo‘shmaymiz.',
 SHOP_CLASSES+'''

book = PhysicalProduct("Book", 10000, 0.5)
cart = Cart()
try:
    book.set_price(0)
except ValueError:
    print("Bad price")
try:
    cart.add(book, 0)
except ValueError:
    print("Bad count")
print(book.price)
print(len(cart.items))''','Bad price\nBad count\n10000\n0\n',page=76)
s('independence',
 'Две корзины независимы\n\n1. first и second созданы разными вызовами Cart(), поэтому у них разные списки.\n\n2. Добавление в first не затрагивает second. Но first хранит ссылку на book, не копию цены.\n\n3. После book.set_price(12000) новый total пересчитывает 2 ×12000 +5000 =29000. Это ожидаемо для живой корзины.\n\nМы не создаём заказ и не обещаем сохранение исторической цены. Такой механизм будет отдельной темой проекта Django, а не незаметным усложнением этого урока.',
 'Ikki savat mustaqil\n\n1. first va second alohida Cart() chaqiruvlaridan, ro‘yxatlari ham alohida.\n\n2. firstga qo‘shish secondga ta’sir qilmaydi. Ammo first narx nusxasini emas, book havolasini saqlaydi.\n\n3. book.set_price(12000)dan keyin total2 ×12000 +5000 =29000ni hisoblaydi. Bu joriy savat uchun kutilgan holat.\n\nBuyurtma yaratmaymiz, tarixiy narxni saqlashni va’da qilmaymiz. Bu keyingi Django loyihasining alohida mavzusi bo‘ladi.',
 SHOP_CLASSES+'\n\nbook = PhysicalProduct("Book", 10000, 0.5)\nfirst = Cart()\nsecond = Cart()\nfirst.add(book, 2)\nprint(first.total())\nprint(second.total())\nbook.set_price(12000)\nprint(first.total())','25000\n0\n29000\n',page=74)
BLOCKS.append(block('trace','visualization',
 'Корзина по шагам\n\nСхема повторяет правила кода: доставка за строку, отдельная вторая корзина, текущая цена по ссылке.',
 'Savat qadamma-qadam\n\nSxema kod qoidalarini takrorlaydi: qator uchun yetkazish, alohida ikkinchi savat, havola orqali joriy narx.',steps=[
 step('Две пустые корзины','Ikki bo‘sh savat','У каждой свой список.','Har birida o‘z ro‘yxati.',[('first',{'items':'[]','total()':'0'}),('second',{'items':'[]','total()':'0'})]),
 step('Добавили две книги','Ikki kitob qo‘shildi','Одна строка:10000×2+5000.','Bitta qator:10000×2+5000.',[('first',{'items':'[(book, 2)]','total()':'25000'}),('second',{'items':'[]','total()':'0'})]),
 step('Цена стала12000','Narx12000 bo‘ldi','Корзина читает ту же ссылку на book.','Savat o‘sha book havolasini o‘qiydi.',[('first',{'items':'[(book, 2)]','total()':'29000'}),('second',{'items':'[]','total()':'0'})]),
]))
s('repeat-row',
 'Количество и повторная строка\n\nОдин add(book, 2) создаёт одну строку, две книги и одну доставку:25000.\n\nДва add(book) создают две строки по 15000:30000. Мы не объединяем одинаковые товары автоматически.\n\nЭто решение заранее описано в требованиях. Не меняйте формулу только ради совпадения с другим магазином. В самостоятельной работе объясните, почему результаты различаются.',
 'Miqdor va takroriy qator\n\nBitta add(book, 2) bitta qator, ikkita kitob va bir yetkazish yaratadi:25000.\n\nIkkita add(book) har biri15000lik ikki qator yaratadi:30000. Bir xil mahsulotlar avtomatik birlashmaydi.\n\nBu qaror talablarda oldindan berilgan. Boshqa do‘konga o‘xshatish uchun formulani almashtirmang. Mustaqil ishda natijalar nega farqlanishini tushuntiring.',
 SHOP_CLASSES+'\n\nbook = PhysicalProduct("Book", 10000, 0.5)\na = Cart()\na.add(book, 2)\nb = Cart()\nb.add(book)\nb.add(book)\nprint(a.total())\nprint(b.total())','25000\n30000\n',page=74)
s('acceptance',
 'Самопроверка готовой программы\n\nПроверьте: оба вида товара показываются через __str__; пустая корзина даёт 0; количество 0 отклоняется; две корзины не смешиваются; повторный total не изменяет items; цифровая доставка равна 0.\n\nЗатем измените цену методом и предскажите новый итог. Создайте новый цифровой товар — логика Cart не должна меняться.\n\nОтдельные задачи ниже идут по этапам одного проекта. Только первый этап содержит каркас. В остальных начните с пустого редактора; готовые фрагменты «Проверь себя» помогают проверить свой класс, а не угадать вызовы.',
 'Tayyor dasturni tekshirish\n\nTekshiring: ikki mahsulot __str__ bilan ko‘rinadi; bo‘sh savat0 beradi; miqdor0 rad etiladi; ikki savat aralashmaydi; takroriy total itemsni o‘zgartirmaydi; raqamli yetkazish0.\n\nKeyin narxni metod bilan o‘zgartirib yangi summani taxmin qiling. Yangi raqamli mahsulot yarating, Cart mantig‘i o‘zgarmasin.\n\nPastdagi masalalar bitta loyihaning bosqichlari. Faqat birinchida karkas bor. Qolganini bo‘sh muharrirdan boshlang; «O‘zingizni tekshiring» chaqiruvlarni taxmin qilish uchun emas, klassni tekshirish uchun berilgan.',task_slug='oop-lesson-45-tasks')
s('django-bridge',
 'Дальше — Django, но это другая работа\n\nВ консольном проекте мы научились организовывать данные и действия. В Django к этому добавятся страницы, запросы, модели базы, формы и админ-панель. Сейчас ничего из этого не реализовано и не требуется.\n\nПолезная связь: Product научил нас понимать class, атрибуты, методы, наследование и __str__. Cart — связи объектов и ответственность методов. Эти знания помогут читать классы Django.\n\nФайл консольного магазина не переносится в Django целиком: там будут другие обязанности и хранение данных. На этом заканчиваем пять занятий ООП, без добавления оплаты и сложных заказов.',
 'Keyin Django, ammo bu boshqa ish\n\nKonsol loyihada ma’lumot va amallarni tartiblashni o‘rgandik. Djangoda sahifa, so‘rov, baza modeli, forma va admin qo‘shiladi. Hozir bular yozilmagan va talab qilinmaydi.\n\nFoydali aloqa: Product class, atribut, metod, vorislik va __str__ni tushunishga yordam berdi. Cart obyekt aloqalari va metod vazifasini ko‘rsatdi. Bu bilim Django klasslarini o‘qishga yordam beradi.\n\nKonsol do‘kon fayli Djangoga to‘liq ko‘chirilmaydi: u yerda vazifa va ma’lumot saqlash boshqacha. To‘lov va murakkab buyurtmasiz beshta OOP darsini yakunlaymiz.')
for args in [
 ('check-total','Книга и курс\n\nВведите итог корзины.','Kitob va kurs\n\nSavat summasini kiriting.',SHOP_CLASSES+'\n\n'+DEMO.replace('cart.show()','print(cart.total())'),55000,'20000+5000+30000.','20000+5000+30000.'),
 ('check-empty','Пустая корзина\n\nЧто вернёт total?','Bo‘sh savat\n\nTotal nima qaytaradi?',SHOP_CLASSES+'\n\nprint(Cart().total())',0,'result начинается с0, список пуст.','result0dan boshlanadi, ro‘yxat bo‘sh.'),
 ('check-digital','Три цифровых товара\n\nВведите сумму.','Uchta raqamli mahsulot\n\nSummani kiriting.',SHOP_CLASSES+'\n\ncart = Cart()\ncart.add(DigitalProduct("Course", 30000), 3)\nprint(cart.total())',90000,'Доставка цифрового товара0.','Raqamli mahsulot yetkazishi0.'),
 ('check-rows','Сколько строк?\n\nВведите len(cart.items), а не число единиц товара.','Nechta qator?\n\nDona soni emas, len(cart.items)ni kiriting.',SHOP_CLASSES+'\n\nbook = PhysicalProduct("Book", 10000, 0.5)\ncart = Cart()\ncart.add(book, 2)\ncart.add(book)\nprint(len(cart.items))',2,'Каждый add добавляет одну пару.','Har add bitta juft qo‘shadi.'),
 ('check-price','Цена по ссылке\n\nКаков новый итог?','Havola orqali narx\n\nYangi summa qancha?',SHOP_CLASSES+'\n\nbook = PhysicalProduct("Book", 10000, 0.5)\ncart = Cart()\ncart.add(book, 2)\nbook.set_price(12000)\nprint(cart.total())',29000,'12000×2+5000, доставка одна.','12000×2+5000, yetkazish bir marta.'),
]:practice(BLOCKS,*args)
LESSON=lesson(45,'oop-shop-project','Практикум: простой консольный магазин','Amaliy loyiha: sodda konsol do‘koni',
 'Собираем изученные классы в одну программу. Адаптация главы14 PDF без ABC, оплаты и сложных заказов.',
 'O‘tilgan klasslarni bir dasturga yig‘amiz. PDF14-bobi asosida, ABC, to‘lov va murakkab buyurtmasiz.',
 'Уроки41–44: __str__, обычная проверка цены, композиция, кортежи, наследование, super и полиморфизм.',
 '41–44-darslar: __str__, oddiy narx tekshiruvi, kompozitsiya, kortej, vorislik, super va polimorfizm.',
 'Самостоятельно написать4класса; проверить корзины и сумму; объяснить доставку за строку, ссылки и ограничения проекта.',
 '4klassni mustaqil yozish; savat va summani tekshirish; qator uchun yetkazish, havola va loyiha chegarasini tushuntirish.',BLOCKS)
