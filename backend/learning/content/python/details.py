"""Additive classroom clarifications. Existing blocks/keys are never rewritten."""
from copy import deepcopy
from .common import section

ADDITIONS = {}
def add(number, after, key, ru, uz, code, output='', **config):
    ADDITIONS.setdefault(number, []).append((after, section('detail-'+key, ru, uz, code, output, **config)))

add(3, 'comparison', 'string-condition',
 'Условие работает и со строками\n\ninput() возвращает str. Чтобы проверить слово, int не нужен: answer == "thanks" сравнивает два текста. При точном совпадении выполняется первая ветка, иначе — else.\n\nРегистр и пробелы имеют значение: "Thanks" и "thanks" различаются. Пока вводим слово точно; очистку пробелов и изменение регистра отдельно изучим в методах строк. Текст сравниваем в кавычках, имя переменной — без них.',
 'Shart satrlar bilan ham ishlaydi\n\ninput() str qaytaradi. So‘zni tekshirish uchun int kerak emas: answer == "thanks" ikki matnni solishtiradi. Aynan mos bo‘lsa birinchi shox, aks holda else bajariladi.\n\nKatta-kichik harf va bo‘sh joy muhim: "Thanks" va "thanks" boshqa. Hozir so‘zni aniq kiriting; chetlarni tozalash va registrni keyin satr metodlarida o‘rganamiz. Matn qo‘shtirnoqda, o‘zgaruvchi nomi esa qo‘shtirnoqsiz yoziladi.',
 '''answer = input()
if answer == "thanks":
    print("You are welcome")
else:
    print("Bye")''', 'You are welcome\n', stdin='thanks\n')
add(3, 'if-else', 'nested-dialogue',
 'Вложенный if: второй вопрос только после допуска\n\nСначала проверяется возраст. Только при age >= 18 программа приветствует человека, читает ответ и проверяет строку. Если возраст меньше 18, второй input() вообще не выполняется.\n\nОтступ показывает принадлежность: внутренний if и его else стоят на одном уровне внутри первой ветки. Последний else выровнен с внешним if и относится к возрасту. Внутри вложенной ветки восемь пробелов: два уровня по четыре.\n\nПроверьте три пути: 18 и thanks → приветствие и You are welcome; 18 и другое слово → приветствие и Bye; 15 → только Too young, без второго вопроса.',
 'Ichki if: ikkinchi savol faqat ruxsatdan keyin\n\nAvval yosh tekshiriladi. Faqat age >= 18 bo‘lsa dastur salomlashadi, javobni o‘qiydi va satrni tekshiradi. Yosh 18dan kichik bo‘lsa ikkinchi input() umuman bajarilmaydi.\n\nChekinish tegishlilikni ko‘rsatadi: ichki if va uning else qismi birinchi shox ichida bir darajada turadi. Oxirgi else tashqi if bilan teng va yoshga tegishli. Ichki shoxda sakkiz bo‘sh joy: to‘rttadan ikki daraja.\n\nUch yo‘lni sinang: 18 va thanks → salom hamda You are welcome; 18 va boshqa so‘z → salom hamda Bye; 15 → faqat Too young, ikkinchi savolsiz.',
 '''age = int(input())
if age >= 18:
    print("Hello")
    answer = input()
    if answer == "thanks":
        print("You are welcome")
    else:
        print("Bye")
else:
    print("Too young")''', 'Hello\nYou are welcome\n', stdin='18\nthanks\n')
add(3, 'separate-if', 'if-versus-elif',
 'Один вход, две разные программы\n\nДля числа 6 верны оба свойства: оно положительное и чётное. Два if проверяют свойства независимо, поэтому получаем Positive и Even.\n\nВ if/elif после истинного первого условия вся цепочка заканчивается: проверка чётности пропускается. Здесь будет только Positive. elif не означает «проверить ещё и это».\n\nПопробуйте также -2 и 3: иногда вывод совпадёт, но это не делает программы одинаковыми. Для 0 оба варианта напечатают Even: ноль чётный, хотя не положительный.',
 'Bitta kirish, ikki xil dastur\n\n6 sonida ikkala xususiyat rost: musbat va juft. Ikki if xususiyatlarni mustaqil tekshiradi, shuning uchun Positive va Even chiqadi.\n\nif/elifda birinchi shart rost bo‘lgach butun zanjir tugaydi: juftlik tekshirilmaydi. Faqat Positive chiqadi. elif «buni ham tekshir» degani emas.\n\n-2 va 3ni ham sinang: ba’zan natija mos keladi, ammo dasturlar bir xil emas. 0 uchun ikkala variant Even chiqaradi: nol musbat emas, lekin juft.',
 '''number = 6
print("Two if:")
if number > 0:
    print("Positive")
if number % 2 == 0:
    print("Even")

print("if/elif:")
if number > 0:
    print("Positive")
elif number % 2 == 0:
    print("Even")''', 'Two if:\nPositive\nEven\nif/elif:\nPositive\n')
add(4, 'or', 'or-repeat-comparison',
 'Ловушка or: сравнение нужно с обеих сторон\n\nrole == "admin" or "teacher" не проверяет две роли: вторая часть — просто непустая строка, которая в условии истинна. Даже guest пройдёт такую проверку.\n\nПравильно: role == "admin" or role == "teacher". Проверяем каждый допустимый вариант явно. Не путайте эту ошибку с коротким замыканием: оно не добавляет пропущенное сравнение за нас.',
 'or tuzog‘i: ikki tomonda ham solishtirish kerak\n\nrole == "admin" or "teacher" ikki rolni tekshirmaydi: ikkinchi qism shunchaki bo‘sh bo‘lmagan satr, shartda u rost. Hatto guest ham bunday tekshiruvdan o‘tadi.\n\nTo‘g‘risi: role == "admin" or role == "teacher". Har ruxsatli variantni aniq solishtiring. Qisqa tutashuv tushirib qoldirilgan solishtirishni biz uchun qo‘shmaydi.',
 '''role = "guest"
if role == "admin" or "teacher":
    print("Wrong: allowed")
if role == "admin" or role == "teacher":
    print("Allowed")
else:
    print("Correct: denied")''', 'Wrong: allowed\nCorrect: denied\n')
add(6, 'average', 'selected-average',
 'Среднее выбранных: сумма и количество одной группы\n\nЧитаем четыре числа, но учитываем только положительные. total и count обновляются внутри одного if. Отрицательное число не входит ни в числитель, ни в знаменатель.\n\nДля 5, -2, 7, 0 делим 12 на 2, а не на 4. Если подходящих чисел нет, count остаётся нулём: сначала проверяем его, потом делим. Это тот же накопитель, но с точным правилом отбора.',
 'Tanlanganlarning o‘rtachasi: yig‘indi va son bir guruhdan\n\nTo‘rtta son o‘qiymiz, ammo faqat musbatlarini hisoblaymiz. total va count bitta if ichida yangilanadi. Manfiy son suratga ham, maxrajga ham kirmaydi.\n\n5, -2, 7, 0 uchun 12ni 4ga emas, 2ga bo‘lamiz. Mos son bo‘lmasa count nol qoladi: avval tekshiramiz, keyin bo‘lamiz. Bu o‘sha jamg‘arish, faqat tanlash qoidasi aniq.',
 '''total = 0
count = 0
for index in range(4):
    number = int(input())
    if number > 0:
        total += number
        count += 1
if count > 0:
    print(total / count)
else:
    print("No data")''', '6.0\n', stdin='5\n-2\n7\n0\n')
add(7, 'sentinel', 'text-sentinel',
 'Сигналом может быть слово\n\nДля команд оставляем input() строкой: слово stop нельзя преобразовывать в int. Сначала читаем команду, затем while сравнивает её с сигналом.\n\nПосле обработки обязательно читаем следующую команду. Сам stop не печатается. Если stop введён первым, тело не выполнится ни разу. Регистр здесь точный: Stop — другое слово.',
 'Signal so‘z ham bo‘lishi mumkin\n\nBuyruq uchun input()ni satr holida qoldiramiz: stop so‘zini intga aylantirib bo‘lmaydi. Avval buyruqni o‘qiymiz, keyin while signal bilan solishtiradi.\n\nQayta ishlagach keyingi buyruqni albatta o‘qiymiz. stopning o‘zi chiqarilmaydi. Birinchi javob stop bo‘lsa tana bir marta ham bajarilmaydi. Registr aniq: Stop boshqa so‘z.',
 '''command = input()
while command != "stop":
    print("Command:", command)
    command = input()
print("Done")''', 'Command: help\nCommand: info\nDone\n', stdin='help\ninfo\nstop\n')
add(9, 'slice-boundaries', 'empty-text',
 'Пустая строка: срез безопасен, индекс требует символа\n\nУ пустой строки длина 0. Срез text[:1] возвращает пустую строку, а text[0] без проверки вызвал бы IndexError. Поэтому перед первым символом проверяем len(text) > 0.\n\nНе подменяйте отсутствие ввода пробелом: строка " " содержит один символ. Эта проверка защищает от пустого текста; очистку пробелов изучим отдельно.',
 'Bo‘sh satr: kesma xavfsiz, indeksga belgi kerak\n\nBo‘sh satr uzunligi 0. text[:1] bo‘sh satr qaytaradi, tekshiruvsiz text[0] esa IndexError beradi. Birinchi belgidan oldin len(text) > 0ni tekshiramiz.\n\nBo‘sh kirishni bo‘sh joy bilan aralashtirmang: " " satrida bitta belgi bor. Bu tekshiruv bo‘sh matndan himoya qiladi; bo‘sh joylarni tozalashni keyin o‘rganamiz.',
 '''text = ""
print(len(text))
print(text[:1] == "")
if len(text) > 0:
    print(text[0])
else:
    print("Empty")''', '0\nTrue\nEmpty\n')
add(10, 'find-count', 'find-zero',
 'Почему if text.find(...) — плохая проверка наличия\n\nfind возвращает позицию: совпадение в начале — 0, отсутствие — -1. В условии 0 ложно, а -1 истинно. Простая проверка результата перепутает оба случая.\n\nНужен только ответ «есть ли» — используйте in. Нужна позиция — сохраните find и сравните с -1. Не передавайте индекс в if как готовый логический ответ.',
 'Nega if text.find(...) mavjudlikni noto‘g‘ri tekshiradi\n\nfind joyni qaytaradi: boshida topilsa 0, topilmasa -1. Shartda 0 yolg‘on, -1 esa rost. Natijani bevosita shart qilish ikkala holatni adashtiradi.\n\nFaqat «bormi» javobi kerak bo‘lsa in ishlating. Joy kerak bo‘lsa findni saqlab -1 bilan solishtiring. Indeksni tayyor mantiqiy javob deb ifga bermang.',
 '''text = "Python"
print(text.find("Py"))
print(text.find("Java"))
print("Py" in text)
position = text.find("Java")
if position == -1:
    print("Not found")''', '0\n-1\nTrue\nNot found\n')
add(12, 'copy', 'remove-during-loop',
 'Удаление сдвигает элементы во время обхода\n\nВ первом цикле удаление 2 сдвигает 4 на его место. Обход уже переходит дальше, поэтому 4 остаётся: программа не проверила каждый исходный элемент.\n\nДля простого удаления можно обходить копию numbers.copy(), а менять исходный список. Во втором цикле все исходные значения будут посещены. Не нужно заучивать случайный результат ошибки: главное — не менять структуру той последовательности, которую сейчас обходим.',
 'O‘chirish aylanib chiqishda elementlarni suradi\n\nBirinchi siklda 2 o‘chsa 4 uning joyiga suriladi. Aylanish esa keyingi joyga o‘tadi, 4 qoladi: har boshlang‘ich element tekshirilmadi.\n\nOddiy o‘chirish uchun numbers.copy() nusxasini aylanib, asl ro‘yxatni o‘zgartirish mumkin. Ikkinchi siklda barcha boshlang‘ich qiymat ko‘riladi. Xatoning tasodifiy natijasini yodlamang: hozir aylanayotgan ketma-ketlik tuzilishini o‘zgartirmaslik muhim.',
 '''numbers = [2, 4, 5]
for number in numbers:
    if number % 2 == 0:
        numbers.remove(number)
print(numbers)

numbers = [2, 4, 5]
for number in numbers.copy():
    if number % 2 == 0:
        numbers.remove(number)
print(numbers)''', '[4, 5]\n[5]\n')
add(15, 'defaults', 'explicit-none',
 'Не передали аргумент и передали None — разные случаи\n\nУмолчание используется, только если аргумент пропущен. greet(None) явно передаёт None, поэтому значение Guest не подставится. Пустая строка тоже остаётся пустой строкой.\n\nЕсли по договору None должен означать «возьми стандарт», это нужно написать отдельным if внутри функции. Python не выбирает такое правило самостоятельно.',
 'Argumentni bermaslik va None berish boshqa holat\n\nStandart qiymat faqat argument tushirilganda olinadi. greet(None) aniq None beradi, Guest qo‘yilmaydi. Bo‘sh satr ham bo‘sh satrligicha qoladi.\n\nShart bo‘yicha None «standartni ol» degani bo‘lsa, funksiya ichida alohida if yozish kerak. Python bunday qoidani o‘zi tanlamaydi.',
 '''def greet(name="Guest"):
    print("Hello", name)

greet()
greet(None)
greet("")''', 'Hello Guest\nHello None\nHello \n')
add(17, 'get', 'get-zero',
 'Есть ноль — это не то же самое, что нет ключа\n\nВ карточке score существует и равен 0: get вернёт 0, а не стандарт 100. Стандарт срабатывает только при отсутствии ключа.\n\nПосле get("city", "Unknown") ключ city не появится в словаре. Проверка in по-прежнему False. Чтение со стандартом и добавление поля — разные действия.',
 'Nol borligi kalit yo‘qligi bilan bir xil emas\n\nKartada score bor va 0ga teng: get standart 100ni emas, 0ni qaytaradi. Standart faqat kalit bo‘lmaganda ishlaydi.\n\nget("city", "Unknown")dan keyin city kaliti lug‘atda paydo bo‘lmaydi. in tekshiruvi hanuz False. Standart bilan o‘qish va maydon qo‘shish boshqa amallar.',
 '''student = {"name": "Ali", "score": 0}
print(student.get("score", 100))
print(student.get("city", "Unknown"))
print("city" in student)''', '0\nUnknown\nFalse\n')
add(18, 'common', 'set-result',
 'Результат операции — отдельное множество\n\na | b создаёт результат объединения и сам по себе не меняет a. Сохраняем ответ в all_names, если он нужен дальше.\n\nНапротив, a.update(b) меняет a на месте и возвращает None. Это знакомое различие «получить новый результат / изменить исходный объект», как у sorted и sort. Для предсказуемого вывода показываем sorted, а не обещаем порядок set.',
 'Amal natijasi — alohida to‘plam\n\na | b birlashma natijasini yaratadi, o‘z-o‘zidan ani o‘zgartirmaydi. Natija keyin kerak bo‘lsa all_namesga saqlaymiz.\n\na.update(b) esa ani joyida o‘zgartiradi va None qaytaradi. Bu sorted va sortdagi kabi «yangi natija olish / asl obyektni o‘zgartirish» farqi. Natijani tartibli ko‘rsatish uchun sorted ishlatamiz, set tartibini va’da qilmaymiz.',
 '''a = {"Ali"}
b = {"Madina"}
all_names = a | b
print(sorted(a))
print(sorted(all_names))
result = a.update(b)
print(sorted(a))
print(result)''', "['Ali']\n['Ali', 'Madina']\n['Ali', 'Madina']\nNone\n")
add(19, 'mapping', 'duplicate-keyword',
 'Два значения одного аргумента — ошибка до входа в тело\n\nВ person уже есть name. Запись name="Malika", **person передаёт тот же параметр второй раз: Python выдаст TypeError ещё до print внутри greet.\n\nЭто не обновление словаря: при вызове функции повторные аргументы не заменяют друг друга. Если нужно заменить имя, сначала измените person["name"], затем вызывайте greet(**person). Пример ниже намеренно ошибочный; механизм обработки исключений изучим позже.',
 'Bitta argumentga ikki qiymat — tanaga kirishdan oldingi xato\n\npersonda name allaqachon bor. name="Malika", **person shu parametrni ikkinchi marta beradi: Python greet ichidagi printdan oldin TypeError chiqaradi.\n\nBu lug‘atni yangilash emas: funksiya chaqiruvida takroriy argumentlar bir-birini almashtirmaydi. Ismni almashtirish kerak bo‘lsa avval person["name"]ni o‘zgartiring, keyin greet(**person) chaqiring. Pastdagi misol ataylab xato; istisnoni tutishni keyin o‘rganamiz.',
 '''def greet(name):
    print("Hello", name)

person = {"name": "Ali"}
greet(name="Malika", **person)''', '', error='TypeError')
add(21, 'route', 'no-rollback',
 'except не отменяет уже выполненные действия\n\nПрибавление 5 произошло до ошибочного преобразования. except обработает ValueError, но total не вернётся автоматически к 0. Защищённый блок — не команда «отмени всё при ошибке».\n\nЕсли действие должно произойти только после проверки, сначала получите и проверьте данные, потом меняйте состояние. Это помогает не оставлять программу наполовину изменённой.',
 'except bajarilgan amallarni bekor qilmaydi\n\n5 qo‘shish xato aylantirishdan oldin bajarildi. except ValueErrorni tutadi, ammo total avtomatik 0ga qaytmaydi. Himoyalangan blok «xatoda hammasini bekor qil» buyrug‘i emas.\n\nAmal faqat tekshiruvdan keyin bajarilishi kerak bo‘lsa avval ma’lumotni oling va tekshiring, keyin holatni o‘zgartiring. Bu dasturni yarim o‘zgargan holda qoldirmaslikka yordam beradi.',
 '''total = 0
try:
    total += 5
    number = int("bad")
except ValueError:
    print("Invalid")
print(total)''', 'Invalid\n5\n')
add(22, 'cleanup-exit', 'finally-propagates',
 'finally выполняется, но не ловит ошибку\n\nВнутренний try завершается ValueError. Затем выполняется Cleanup из finally. Ошибка остаётся и доходит до внешнего except, который печатает Caught outside.\n\nУ конструкции try/finally может не быть своего except. Она гарантирует завершающее действие при обычном выходе, а не успешность вычисления. Вложенность здесь нужна только для того, чтобы увидеть путь ошибки без аварийного конца примера.',
 'finally bajariladi, ammo xatoni tutmaydi\n\nIchki try ValueError bilan tugaydi. Keyin finallydagi Cleanup bajariladi. Xato qoladi va tashqi exceptga yetadi, u Caught outside chiqaradi.\n\ntry/finallyning o‘z excepti bo‘lmasligi mumkin. U odatiy chiqishda yakuniy amalni kafolatlaydi, hisoblash muvaffaqiyatini emas. Bu yerda ichma-ichlik xato yo‘lini misolni to‘xtatmasdan ko‘rsatish uchungina kerak.',
 '''try:
    try:
        number = int("bad")
    finally:
        print("Cleanup")
except ValueError:
    print("Caught outside")''', 'Cleanup\nCaught outside\n')
add(23, 'json-write', 'json-text-file',
 'JSON в строке и JSON в файле\n\njson.dumps(data) возвращает текст JSON, json.loads(text) читает JSON из строки. json.dump(data, file) и json.load(file) работают с открытым файлом. Буква s помогает вспомнить string.\n\nВ примере encoded — str, restored — dict. Сериализация не превращает все вложенные числа в строки: score снова читается как int. Эта пара пригодится при передаче данных, даже когда файл вообще не нужен.',
 'Satrdagi JSON va fayldagi JSON\n\njson.dumps(data) JSON matnini qaytaradi, json.loads(text) JSONni satrdan o‘qiydi. json.dump(data, file) va json.load(file) ochiq fayl bilan ishlaydi. s harfi stringni eslatadi.\n\nMisolda encoded — str, restored — dict. Saqlash ichki sonlarning hammasini satr qilmaydi: score yana int bo‘lib o‘qiladi. Ma’lumot uzatishda, fayl kerak bo‘lmaganda ham, bu juftlik asqatadi.',
 '''import json

data = {"name": "Ali", "score": 0}
encoded = json.dumps(data)
print(type(encoded))
restored = json.loads(encoded)
print(type(restored))
print(restored["score"])
print(type(restored["score"]))''', "<class 'str'>\n<class 'dict'>\n0\n<class 'int'>\n")

def apply_details(lessons):
    for lesson in lessons:
        for after, block in ADDITIONS.get(lesson['number'], []):
            if any(b['key'] == block['key'] for b in lesson['blocks']):
                continue
            index = next(i for i,b in enumerate(lesson['blocks']) if b['key'] == after)
            lesson['blocks'].insert(index + 1, deepcopy(block))

# 2026-11-14 owner-approved gap fill (teacher slides 2–7).
from . import gaps  # noqa: E402,F401
