from .common import lesson,block,step,STOCK_PRODUCT

LESSON=lesson(42,'oop-methods-state','Методы и состояние товара','Metodlar va mahsulot holati',
 'Научимся продавать товар через метод, менять остаток безопасно и различать данные экземпляра и класса.',
 'Mahsulotni metod bilan sotish, qoldiqni tekshirib o‘zgartirish va nusxa maʼlumotini klass maʼlumotidan ajratishni o‘rganamiz.',
 'Занятие 41: Product, self, __init__, атрибуты и ссылки. Условия, исключения, return и списки.',
 '41-dars: Product, self, __init__, atributlar va havolalar. Shartlar, istisnolar, return va ro‘yxatlar.',
 'Написать sell(quantity); проверить количество до изменения остатка; использовать возвращаемую сумму; различать self.stock и Product.currency; избежать общего списка экземпляров; написать __str__.',
 'sell(quantity) yozish; qoldiqni o‘zgartirishdan oldin miqdorni tekshirish; qaytgan summadan foydalanish; self.stock va Product.currencyni ajratish; umumiy ro‘yxat xatosidan qochish; __str__ yozish.',[
 block('method','theory',
 'Метод — действие конкретного товара\n\nФункция sell внутри Product получает self и quantity. Вызов book.sell(2) автоматически передаёт book первым аргументом. Поэтому self.stock относится к остатку этой книги, а не всех товаров. Явно писать book.sell(book, 2) не нужно.\n\nСостояние объекта — его текущие данные. После продажи stock меняется; цена остаётся прежней. Метод должен сначала проверить возможность действия и только потом менять состояние.',
 'Metod — aniq mahsulot amali\n\nProduct ichidagi sell funksiyasi self va quantityni oladi. book.sell(2) chaqiruvi bookni birinchi argument sifatida avtomatik uzatadi. Demak self.stock barcha mahsulotlar emas, shu kitob qoldig‘idir. book.sell(book, 2) deb yozish kerak emas.\n\nObyekt holati — uning joriy maʼlumotlari. Sotilgach stock o‘zgaradi; narx o‘zgarmaydi. Metod avval amal mumkinligini tekshirib, keyin holatni o‘zgartirishi kerak.'),
 block('return','theory',
 'return возвращает, print показывает\n\nsell возвращает стоимость продажи: вызывающий код может записать её в переменную, сложить с доставкой или вывести. Если только print(sum) внутри метода, вызывающий код получит None. Для будущего Django-view обычно нужен результат, а решение, как его показать пользователю, принимает другой слой.\n\nНа входе принимаем положительное целое количество. Проверка type(quantity) is int в наших учебных примерах исключает также True/False: bool в Python связан с int, но логическое значение не является количеством товара.',
 'Return qaytaradi, print ko‘rsatadi\n\nSell sotuv qiymatini qaytaradi: chaqiruvchi kod uni o‘zgaruvchiga yozishi, yetkazish bilan qo‘shishi yoki chiqarishi mumkin. Metod ichida faqat print(sum) bo‘lsa, chaqiruvchi None oladi. Bo‘lajak Django-viewga odatda natija kerak; uni foydalanuvchiga qanday ko‘rsatishni boshqa qatlam hal qiladi.\n\nKirishda musbat butun miqdor olamiz. Namunalarimizdagi type(quantity) is int tekshiruvi True/Falseni ham chiqaradi: Pythonda bool int bilan bog‘liq, lekin mantiqiy qiymat mahsulot miqdori emas.'),
 block('shared','theory',
 'Что общее, а что своё\n\ncurrency = "UZS" у класса — общая настройка. self.stock в __init__ — собственное значение каждого товара. Число в одном экземпляре можно изменить независимо от другого. Но изменяемый список items = [] в теле класса становится общим для экземпляров, пока они используют этот список.\n\nНе говорите «любое присваивание через экземпляр меняет класс»: item.currency = ... обычно создаёт атрибут самого item. В начале курса общую настройку читаем через класс, а собственные списки создаём в __init__.',
 'Nima umumiy, nima alohida?\n\nKlassdagi currency = "UZS" — umumiy sozlama. __init__dagi self.stock — har mahsulotning o‘z qiymati. Bir nusxadagi sonni boshqasidan mustaqil o‘zgartirish mumkin. Lekin klass tanasidagi items = [] o‘zgaruvchan ro‘yxati shu ro‘yxatdan foydalanayotgan nusxalar uchun umumiy bo‘ladi.\n\n«Nusxa orqali har yozish klassni o‘zgartiradi» demang: item.currency = ... odatda itemning o‘z atributini yaratadi. Hozir umumiy sozlamani klass orqali o‘qiymiz, shaxsiy ro‘yxatlarni __init__da yaratamiz.'),
 block('str','theory',
 '__str__: объект можно показать человеку\n\nprint(book) по умолчанию даёт техническое представление. Метод __str__(self) возвращает понятную строку: название и цену. Он должен вернуть str, а не напечатать его. В Django похожий метод поможет подписывать товары в административной панели.\n\nСегодня не перегружаем арифметику и не изучаем весь список dunder-методов. Важнее уверенно понимать обычный метод, self и изменение состояния. Дальше разберём контролируемую запись цены.',
 '__str__: obyektni odamga ko‘rsatish\n\nprint(book) odatda texnik ko‘rinish beradi. __str__(self) tushunarli satr — nom va narxni qaytaradi. U strni chop etmay, qaytarishi kerak. Djangoda shunday metod admin panelda mahsulotlarni nomlashga yordam beradi.\n\nBugun arifmetikani qayta taʼriflamaymiz va barcha dunder metodlarni o‘rganmaymiz. Oddiy metod, self va holat o‘zgarishini tushunish muhimroq. Keyin narxni nazoratli yozishni ko‘ramiz.'),
 block('sale','code',
 'Успешная продажа\n\nВ примере sell проверяет количество и остаток, уменьшает stock и возвращает сумму. Цена — целое количество сумов; float для денег не используем. Сначала найдите строку проверки, затем строку изменения и return. Это разные действия.',
 'Muvaffaqiyatli sotuv\n\nSell miqdor va qoldiqni tekshiradi, stockni kamaytirib summani qaytaradi. Narx — butun so‘m; pul uchun float ishlatmaymiz. Avval tekshirish, keyin o‘zgartirish va return satrini toping. Bular boshqa-boshqa amallar.',
 STOCK_PRODUCT+'\n\nbook = Product("Notebook", 15000, 5)\namount = book.sell(2)\nprint(amount)\nprint(book.stock)',output='30000\n3\n'),
 block('reject','code',
 'Отказ не должен портить остаток\n\nПытаемся продать больше, чем есть. Исключение возникает до self.stock -= quantity, поэтому остаток сохраняется. Переместите строку уменьшения выше проверки в своей копии и объясните, почему такой вариант опасен; правильный вариант на сайте не меняйте.',
 'Rad etish qoldiqni buzmasin\n\nBoridan ko‘p sotishga urinamiz. Istisno self.stock -= quantitydan oldin keladi, shu sabab qoldiq saqlanadi. O‘z nusxangizda kamaytirish satrini tekshirishdan oldinga olib, nega xavfli ekanini tushuntiring; saytdagi to‘g‘ri variantni o‘zgartirmang.',
 STOCK_PRODUCT+'\n\npen = Product("Pen", 3000, 2)\ntry:\n    pen.sell(3)\nexcept ValueError as error:\n    print(error)\nprint(pen.stock)',output='Not enough stock\n2\n'),
 block('shared-list','code',
 'Общий список и отдельный список\n\nПервый класс намеренно показывает ловушку: добавление через a видно через b. Во втором self.items создаётся для каждой новой корзины, поэтому добавление в first не затрагивает second. Не пытайтесь исправлять это одинаковым items.clear(): тогда вы снова очищаете общий список.',
 'Umumiy va alohida ro‘yxat\n\nBirinchi klass ataylab xatoni ko‘rsatadi: a orqali qo‘shish b orqali ko‘rinadi. Ikkinchisida self.items har yangi savat uchun yaratiladi; firstga qo‘shish secondga taʼsir qilmaydi. Buni items.clear() bilan tuzatmang: yana umumiy ro‘yxatni tozalaysiz.',
 '''class SharedCart:
    items = []

a = SharedCart()
b = SharedCart()
a.items.append("Pen")
print(len(b.items))

class Cart:
    def __init__(self):
        self.items = []

first = Cart()
second = Cart()
first.items.append("Pen")
print(len(second.items))''',output='1\n0\n'),
 block('display','code',
 'Один класс — два понятных представления\n\nProduct.currency читается как общая настройка. print(book) вызывает __str__, а не sell: вывод информации не должен продавать товар. Остаток не меняется от просмотра страницы или печати описания.',
 'Bitta klass — ikkita tushunarli ko‘rinish\n\nProduct.currency umumiy sozlama sifatida o‘qiladi. print(book) sellni emas, __str__ni chaqiradi: maʼlumot ko‘rsatish mahsulotni sotmasligi kerak. Sahifani ko‘rish yoki tavsifni chiqarish qoldiqni o‘zgartirmaydi.',
 STOCK_PRODUCT+'\n\nbook = Product("Notebook", 15000, 5)\nprint(Product.currency)\nprint(book)\nprint(book.stock)',output='UZS\nNotebook: 15000 UZS\n5\n'),
 block('trace','visualization',
 'Состояние до продажи и после неё\n\nПроверка — отдельный шаг перед изменением. В последнем шаге неуспешная попытка не уменьшает остаток ещё раз. Проговорите, какой объект здесь self.',
 'Sotuvdan oldingi va keyingi holat\n\nTekshirish o‘zgartirishdan oldingi alohida bosqich. Oxirida muvaffaqiyatsiz urinish qoldiqni yana kamaytirmaydi. Bu yerda qaysi obyekt self ekanini ayting.',steps=[
 step('До book.sell(2)','book.sell(2)dan oldin','У товара пять штук по 15000.','Mahsulotdan beshta, har biri 15000.',[('book',{'price':'15000','stock':'5'})]),
 step('Проверяем 2 <= 5','2 <= 5ni tekshiramiz','Пока ничего не меняем.','Hozircha hech narsa o‘zgarmaydi.',[('book',{'stock':'5','quantity':'2'})]),
 step('Меняем состояние','Holatni o‘zgartiramiz','5 − 2 = 3. Возвращаем 15000 × 2.','5 − 2 = 3. 15000 × 2ni qaytaramiz.',[('book',{'stock':'3'}),('return',{'amount':'30000'})]),
 step('Нельзя продать ещё 4','Yana 4ta sotib bo‘lmaydi','Остаток остаётся 3; вызов заканчивается ValueError.','Qoldiq 3 bo‘lib qoladi; chaqiruv ValueError bilan tugaydi.',[('book',{'stock':'3','error':'ValueError'})])]),
 block('remaining','practice',
 'Остаток после двух вызовов\n\nСначала продали 2 штуки, затем 1. Какой остаток выведет программа? Введите число.',
 'Ikki chaqiruvdan keyingi qoldiq\n\nAvval 2ta, keyin 1ta sotildi. Dastur qanday qoldiq chiqaradi? Son kiriting.',
 STOCK_PRODUCT+'\n\nbook = Product("Book", 10000, 8)\nbook.sell(2)\nbook.sell(1)\nprint(book.stock)',answer='5',hint_ru='8 − 2 − 1.',hint_uz='8 − 2 − 1.'),
 block('failed','practice',
 'Ошибка и неизменность\n\nВ товаре осталось 3 штуки. Запрос sell(0) отклонён. Сколько штук осталось? Подумайте, прошла ли программа до строки изменения.',
 'Xato va o‘zgarmaslik\n\nMahsulotdan 3ta qoldi. sell(0) so‘rovi rad etildi. Nechta qoldi? Dastur o‘zgartirish satrigacha yetdimi?',answer='3',hint_ru='Количество должно быть больше нуля; изменение не выполнялось.',hint_uz='Miqdor noldan katta bo‘lishi kerak; o‘zgartirish bajarilmadi.'),
 block('workshop','practice',
 'Самостоятельно: пополнение склада\n\nЗа 30 минут добавьте restock(quantity): принимается только положительный int, после проверки stock увеличивается и метод возвращает новый остаток. Проверьте 2, 0, −1, True и слишком большой sell. У другого товара остаток не меняется. Допишите __str__ и объясните отличие return от print. Файл и проверки покажите преподавателю.\n\nЧисловая самопроверка: начальный остаток 3, restock(4), затем sell(2). Каков итоговый остаток? Сервер проверяет это число, не ваш код. Итог урока: назовите данные экземпляра, общую настройку класса и два метода, один из которых меняет состояние.',
 'Mustaqil: omborni to‘ldirish\n\n30 daqiqada restock(quantity) qo‘shing: faqat musbat int qabul qilinadi; tekshiruvdan keyin stock oshadi va metod yangi qoldiqni qaytaradi. 2, 0, −1, True va ortiqcha sellni tekshiring. Boshqa mahsulotning qoldig‘i o‘zgarmasin. __str__ yozib, return va print farqini tushuntiring. Fayl va tekshiruvlarni o‘qituvchiga ko‘rsating.\n\nSonli nazorat: dastlab 3, restock(4), keyin sell(2). Yakuniy qoldiq qancha? Server kodingizni emas, shu sonni tekshiradi. Yakun: nusxa maʼlumoti, klassning umumiy sozlamasi va holatni o‘zgartiradigan bitta hamda o‘zgartirmaydigan bitta metodni ayting.',answer='5',hint_ru='3 + 4 − 2.',hint_uz='3 + 4 − 2.')])
