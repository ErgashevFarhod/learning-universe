"""2026-11-14 owner-approved gap fill from the teacher's Python slides 2–7.

for over a string, built-in number functions, string + and *, f-strings,
is/is not with None, pass, list slices, tuple operations, list comprehensions.
Additive only (via details.add): existing sections are untouched. Each section
has two «Закрепить» exercises. Outputs are verified by running the code.
"""
from importlib import import_module

from .common import exercise
from .details import add as _add


def add(number, after, key, ru, uz, code, output='', **config):
    # Register inline-practice solutions with the lesson module like authored exercises.
    solutions = import_module(f'learning.content.python.lesson{number:02}').SOLUTIONS
    for data, solution in config.get('tasks', ()):
        solutions[data['id']] = solution
    _add(number, after, key, ru, uz, code, output, **config)

# Lesson 2 · input, numbers -------------------------------------------------
add(2, 'quotient-remainder', 'builtins',
 'Готовые функции для чисел: round, abs, min, max, pow\n\n'
 '1. **round** (округлить): `round(3.756, 1)` даёт `3.8` — второе число говорит, сколько знаков оставить после точки.\n\n'
 '2. **abs** (модуль, «без минуса»): `abs(-12)` даёт `12`. Удобно для разницы двух чисел.\n\n'
 '3. **min** и **max** (наименьшее и наибольшее) принимают сколько угодно чисел через запятую. **pow(2, 5)** — то же, что `2 ** 5`.\n\n'
 'Запомните: это встроенные функции — их не нужно импортировать, они есть в Python сразу.',
 'Sonlar uchun tayyor funksiyalar: round, abs, min, max, pow\n\n'
 '1. **round** (yaxlitlash): `round(3.756, 1)` `3.8` beradi — ikkinchi son nuqtadan keyin nechta raqam qoldirishni aytadi.\n\n'
 '2. **abs** (modul, «minussiz»): `abs(-12)` `12` beradi. Ikki son farqi uchun qulay.\n\n'
 '3. **min** va **max** (eng kichik va eng katta) vergul bilan istalgancha son qabul qiladi. **pow(2, 5)** — `2 ** 5` bilan bir xil.\n\n'
 'Eslab qoling: bular o‘rnatilgan funksiyalar — ularni import qilish shart emas, Python da darhol bor.',
 '''print(round(3.756, 1))
print(abs(-12))
print(min(4, 9, 2))
print(max(4, 9, 2))
print(pow(2, 5))''', '3.8\n12\n2\n9\n32\n',
 tasks=(
  exercise('round-two', 'Прочитайте дробное число и выведите его, округлив до 2 знаков после точки. Для примера ввод 3.14159.',
           'Kasr sonni o‘qing va nuqtadan keyin 2 raqamgacha yaxlitlab chiqaring. Namunada kiritish 3.14159.',
           'number = float(input())\nprint(round(number, 2))', '3.14\n', stdin='3.14159\n'),
  exercise('max-diff', 'Прочитайте два целых числа, каждое с новой строки. Выведите большее из них, а затем разницу без минуса.',
           'Ikki butun sonni har birini yangi qatordan o‘qing. Kattasini, keyin minussiz farqni chiqaring.',
           'a = int(input())\nb = int(input())\nprint(max(a, b))\nprint(abs(a - b))', '10\n6\n', stdin='4\n10\n'),
 ))

add(2, 'string-conversion', 'string-ops',
 'Сложение и умножение строк\n\n'
 '1. `+` между строками **склеивает** их: `"Hi" + " " + "Ali"` даёт `Hi Ali`. Пробел нужно добавить самим.\n\n'
 '2. Строку можно **умножить на число**: `"ha" * 3` даёт `hahaha`, а `"-" * 10` — линию из десяти чёрточек.\n\n'
 '3. Число и строку сложить нельзя: `"Age: " + 15` — ошибка. Сначала `str(15)`.\n\n'
 'Запомните: строка + строка = склейка, строка * число = повтор.',
 'Satrlarni qo‘shish va ko‘paytirish\n\n'
 '1. Satrlar orasidagi `+` ularni **yopishtiradi**: `"Hi" + " " + "Ali"` `Hi Ali` beradi. Bo‘sh joyni o‘zimiz qo‘shamiz.\n\n'
 '2. Satrni **songa ko‘paytirish** mumkin: `"ha" * 3` `hahaha` beradi, `"-" * 10` esa o‘nta chiziqchadan chiziq.\n\n'
 '3. Son va satrni qo‘shib bo‘lmaydi: `"Age: " + 15` — xato. Avval `str(15)`.\n\n'
 'Eslab qoling: satr + satr = yopishtirish, satr * son = takrorlash.',
 '''print("Hi" + " " + "Ali")
print("ha" * 3)
print("-" * 10)''', 'Hi Ali\nhahaha\n----------\n',
 tasks=(
  exercise('greet-plus', 'Прочитайте имя и выведите Hello, имя! через сложение строк. Для примера ввод Ali.',
           'Ismni o‘qing va satrlarni qo‘shish orqali Hello, ism! ni chiqaring. Namunada kiritish Ali.',
           'name = input()\nprint("Hello, " + name + "!")', 'Hello, Ali!\n', stdin='Ali\n'),
  exercise('stars', 'Прочитайте число n и выведите строку из n звёздочек * без цикла. Для примера n = 5.',
           'n sonini o‘qing va siklsiz n ta * yulduzchadan iborat satrni chiqaring. Namunada n = 5.',
           'n = int(input())\nprint("*" * n)', '*****\n', stdin='5\n'),
 ))

add(2, 'sep-end', 'f-string',
 'f-строки: подставить значения в текст\n\n'
 '1. **f-строка** (форматированная строка) начинается с буквы `f` перед кавычками. Внутри фигурных скобок `{}` пишем имя переменной — Python подставит её значение.\n\n'
 '2. В скобках можно считать: `{age + 1}`. А `{price:.2f}` показывает число с двумя знаками после точки.\n\n'
 '3. Это удобнее, чем склеивать строки через `+` и `str()`: не нужно думать о типах и пробелах.\n\n'
 'Запомните: f перед кавычками, переменные — в фигурных скобках.',
 'f-satrlar: matnga qiymatlarni qo‘yish\n\n'
 '1. **f-satr** (formatlangan satr) qo‘shtirnoqdan oldingi `f` harfi bilan boshlanadi. Jingalak qavslar `{}` ichiga o‘zgaruvchi nomini yozamiz — Python uning qiymatini qo‘yadi.\n\n'
 '2. Qavslar ichida hisoblash mumkin: `{age + 1}`. `{price:.2f}` esa sonni nuqtadan keyin ikki raqam bilan ko‘rsatadi.\n\n'
 '3. Bu satrlarni `+` va `str()` bilan yopishtirishdan qulayroq: turlar va bo‘sh joylar haqida o‘ylash shart emas.\n\n'
 'Eslab qoling: qo‘shtirnoqdan oldin f, o‘zgaruvchilar — jingalak qavslarda.',
 '''name = "Ali"
age = 15
price = 3.14159
print(f"{name} is {age} years old")
print(f"Next year: {age + 1}")
print(f"Price: {price:.2f}")''', 'Ali is 15 years old\nNext year: 16\nPrice: 3.14\n',
 tasks=(
  exercise('fstring-card', 'Прочитайте имя и возраст (каждое с новой строки). Выведите через f-строку: имя is возраст. Для примера Malika и 14.',
           'Ism va yoshni o‘qing (har biri yangi qatordan). f-satr orqali chiqaring: ism is yosh. Namunada Malika va 14.',
           'name = input()\nage = int(input())\nprint(f"{name} is {age}")', 'Malika is 14\n', stdin='Malika\n14\n'),
  exercise('fstring-sum', 'Прочитайте два целых числа a и b. Через одну f-строку выведите пример вида 3 + 4 = 7.',
           'a va b butun sonlarini o‘qing. Bitta f-satr orqali 3 + 4 = 7 ko‘rinishidagi misolni chiqaring.',
           'a = int(input())\nb = int(input())\nprint(f"{a} + {b} = {a + b}")', '3 + 4 = 7\n', stdin='3\n4\n'),
 ))

# Lesson 4 · and/or/not ---------------------------------------------------
add(4, 'not', 'is-none',
 'is и is not: проверка на None\n\n'
 '1. **None** означает «значения пока нет». Проверять его принято не через `==`, а через **is**: `result is None`.\n\n'
 '2. **is not** — «это не None»: `name is not None` даёт True, если значение уже есть.\n\n'
 '3. Для чисел и строк используйте `==`. `is` проверяет «тот же самый объект», и с числами может удивить.\n\n'
 'Запомните: `is` — только для None, всё остальное сравниваем через `==`.',
 'is va is not: None ni tekshirish\n\n'
 '1. **None** «hozircha qiymat yo‘q» degani. Uni `==` bilan emas, **is** bilan tekshirish qabul qilingan: `result is None`.\n\n'
 '2. **is not** — «bu None emas»: qiymat allaqachon bo‘lsa, `name is not None` True beradi.\n\n'
 '3. Sonlar va satrlar uchun `==` dan foydalaning. `is` «xuddi o‘sha obyekt» ekanini tekshiradi va sonlar bilan kutilmagan natija berishi mumkin.\n\n'
 'Eslab qoling: `is` — faqat None uchun, qolganini `==` bilan solishtiramiz.',
 '''result = None
name = "Ali"
print(result is None)
print(name is not None)
if result is None:
    print("No result yet")''', 'True\nTrue\nNo result yet\n',
 tasks=(
  exercise('none-check', 'Переменная data = None. Если data — это None, выведите No data.',
           'data = None o‘zgaruvchisi. Agar data None bo‘lsa, No data ni chiqaring.',
           'data = None\nif data is None:\n    print("No data")', 'No data\n'),
  exercise('not-none', 'Переменная scores = [5, 4]. Если scores не None, выведите количество оценок через len.',
           'scores = [5, 4] o‘zgaruvchisi. Agar scores None bo‘lmasa, len orqali baholar sonini chiqaring.',
           'scores = [5, 4]\nif scores is not None:\n    print(len(scores))', '2\n'),
 ))

# Lesson 5 · for and range ------------------------------------------------
add(5, 'loop-variable', 'string-loop',
 'for идёт не только по числам: буквы строки\n\n'
 '1. **for** перебирает любую последовательность. `range` даёт числа, а **строка** даёт свои **символы** по очереди.\n\n'
 '2. `for letter in "hello"` — на каждом шаге `letter` получает следующую букву: h, e, l, l, o. range здесь не нужен.\n\n'
 '3. Пробел и знаки препинания — тоже символы, цикл их не пропускает.\n\n'
 'Запомните: `for буква in строка` — пройти по тексту буква за буквой.',
 'for faqat sonlar bo‘yicha emas: satr harflari\n\n'
 '1. **for** har qanday ketma-ketlikni aylanib chiqadi. `range` sonlarni beradi, **satr** esa o‘z **belgilarini** navbat bilan beradi.\n\n'
 '2. `for letter in "hello"` — har qadamda `letter` keyingi harfni oladi: h, e, l, l, o. Bu yerda range kerak emas.\n\n'
 '3. Bo‘sh joy va tinish belgilari ham belgi, sikl ularni o‘tkazib yubormaydi.\n\n'
 'Eslab qoling: `for harf in satr` — matnni harfma-harf aylanib chiqish.',
 '''for letter in "hello":
    print(letter)''', 'h\ne\nl\nl\no\n',
 tasks=(
  exercise('letters-lines', 'Прочитайте слово и выведите каждую его букву с новой строки. Для примера cat.',
           'So‘zni o‘qing va har bir harfini yangi qatordan chiqaring. Namunada cat.',
           'word = input()\nfor letter in word:\n    print(letter)', 'c\na\nt\n', stdin='cat\n'),
  exercise('letters-dash', 'Прочитайте слово и выведите буквы в одну строку, после каждой — дефис. Подсказка: end. Для примера cat → c-a-t-.',
           'So‘zni o‘qing va harflarni bitta qatorda, har biridan keyin chiziqcha bilan chiqaring. Maslahat: end. Namunada cat → c-a-t-.',
           'word = input()\nfor letter in word:\n    print(letter, end="-")', 'c-a-t-', stdin='cat\n'),
 ))

# Lesson 6 · counters -----------------------------------------------------
add(6, 'count', 'count-letters',
 'Счётчик по буквам строки\n\n'
 '1. Счётчик работает и с текстом: идём по буквам через `for` и прибавляем 1, когда буква подходит.\n\n'
 '2. В примере считаем букву a в слове banana: `if letter == "a": count += 1`. Получаем 3.\n\n'
 '3. Так же считают пробелы (слова), цифры или нужный символ в строке, которую ввёл пользователь.\n\n'
 'Запомните схему: count = 0 → for по строке → if буква подходит → count += 1 → print после цикла.',
 'Satr harflari bo‘yicha hisoblagich\n\n'
 '1. Hisoblagich matn bilan ham ishlaydi: `for` orqali harflarni aylanamiz va harf mos kelsa 1 qo‘shamiz.\n\n'
 '2. Namunada banana so‘zidagi a harfini sanaymiz: `if letter == "a": count += 1`. 3 chiqadi.\n\n'
 '3. Shu tarzda foydalanuvchi kiritgan satrdagi bo‘sh joylar (so‘zlar), raqamlar yoki kerakli belgi sanaladi.\n\n'
 'Sxemani eslab qoling: count = 0 → satr bo‘yicha for → if harf mos → count += 1 → sikldan keyin print.',
 '''word = "banana"
count = 0
for letter in word:
    if letter == "a":
        count += 1
print(count)''', '3\n',
 tasks=(
  exercise('count-o', 'Прочитайте слово и посчитайте, сколько в нём букв o. Для примера football.',
           'So‘zni o‘qing va undagi o harflari sonini sanang. Namunada football.',
           'word = input()\ncount = 0\nfor letter in word:\n    if letter == "o":\n        count += 1\nprint(count)', '2\n', stdin='football\n'),
  exercise('count-spaces', 'Прочитайте строку и посчитайте в ней пробелы. Для примера I love Python.',
           'Satrni o‘qing va undagi bo‘sh joylarni sanang. Namunada I love Python.',
           'text = input()\ncount = 0\nfor letter in text:\n    if letter == " ":\n        count += 1\nprint(count)', '2\n', stdin='I love Python\n'),
 ))

# Lesson 7 · while, break, continue ---------------------------------------
add(7, 'for-or-while', 'pass',
 'pass: «пока ничего не делать»\n\n'
 '1. После `:` у `if`, `for`, `while` Python требует хотя бы одну команду с отступом. Пустой блок — ошибка.\n\n'
 '2. **pass** (пропустить) — команда, которая ничего не делает. Её ставят как **заглушку**, когда блок решили написать позже.\n\n'
 '3. В примере цикл трижды выполняет pass, потом печатается Done.\n\n'
 'Запомните: pass — пустое место, которое можно заполнить потом.',
 'pass: «hozircha hech narsa qilmaslik»\n\n'
 '1. `if`, `for`, `while` dagi `:` dan keyin Python chekinishli kamida bitta buyruq talab qiladi. Bo‘sh blok — xato.\n\n'
 '2. **pass** (o‘tkazib yuborish) — hech narsa qilmaydigan buyruq. Uni blok keyinroq yozilishi kerak bo‘lganda **vaqtinchalik** qo‘yiladi.\n\n'
 '3. Namunada sikl pass ni uch marta bajaradi, keyin Done chiqadi.\n\n'
 'Eslab qoling: pass — keyin to‘ldirish mumkin bo‘lgan bo‘sh joy.',
 '''for number in range(3):
    pass
print("Done")''', 'Done\n',
 tasks=(
  exercise('pass-loop', 'Напишите цикл на 5 повторений с pass внутри. После цикла выведите Loop finished.',
           'Ichida pass bo‘lgan 5 martalik sikl yozing. Sikldan keyin Loop finished ni chiqaring.',
           'for number in range(5):\n    pass\nprint("Loop finished")', 'Loop finished\n'),
  exercise('pass-if', 'score = 40. Если score >= 50 — пока ничего не делать (pass), иначе вывести Try again.',
           'score = 40. Agar score >= 50 bo‘lsa — hozircha hech narsa qilmang (pass), aks holda Try again ni chiqaring.',
           'score = 40\nif score >= 50:\n    pass\nelse:\n    print("Try again")', 'Try again\n'),
 ))

# Lesson 11 · lists -------------------------------------------------------
add(11, 'index', 'list-slice',
 'Срез списка: часть списка\n\n'
 '1. **Срез** работает у списка так же, как у строки: `numbers[1:3]` берёт элементы с индекса 1 **до** 3, не включая 3.\n\n'
 '2. `numbers[:2]` — первые два, `numbers[2:]` — всё с индекса 2 до конца, `numbers[-2:]` — два последних.\n\n'
 '3. Срез возвращает **новый список**, исходный не меняется.\n\n'
 'Запомните: [начало:конец] — конец не входит, пустое место означает «с самого начала» или «до самого конца».',
 'Ro‘yxat kesmasi: ro‘yxat qismi\n\n'
 '1. **Kesma** ro‘yxatda satrdagi kabi ishlaydi: `numbers[1:3]` 1-indeksdan 3 **gacha** elementlarni oladi, 3 kirmaydi.\n\n'
 '2. `numbers[:2]` — birinchi ikkitasi, `numbers[2:]` — 2-indeksdan oxirigacha hammasi, `numbers[-2:]` — oxirgi ikkitasi.\n\n'
 '3. Kesma **yangi ro‘yxat** qaytaradi, asl ro‘yxat o‘zgarmaydi.\n\n'
 'Eslab qoling: [boshi:oxiri] — oxiri kirmaydi, bo‘sh joy «eng boshidan» yoki «eng oxirigacha» degani.',
 '''numbers = [10, 20, 30, 40, 50]
print(numbers[1:3])
print(numbers[:2])
print(numbers[2:])
print(numbers[-2:])''', '[20, 30]\n[10, 20]\n[30, 40, 50]\n[40, 50]\n',
 tasks=(
  exercise('slice-first-three', 'Список colors = ["red", "green", "blue", "black"]. Выведите срезом первые три цвета.',
           'colors = ["red", "green", "blue", "black"] ro‘yxati. Kesma bilan birinchi uchta rangni chiqaring.',
           'colors = ["red", "green", "blue", "black"]\nprint(colors[:3])', "['red', 'green', 'blue']\n"),
  exercise('slice-last-two', 'Прочитайте строку чисел через пробел, сделайте список целых чисел и выведите два последних срезом. Для примера 1 2 3 4.',
           'Bo‘sh joy bilan ajratilgan sonlar satrini o‘qing, butun sonlar ro‘yxatini tuzing va kesma bilan oxirgi ikkitasini chiqaring. Namunada 1 2 3 4.',
           'numbers = []\nfor part in input().split():\n    numbers.append(int(part))\nprint(numbers[-2:])', '[3, 4]\n', stdin='1 2 3 4\n'),
 ))

# Lesson 12 · tuples and list comprehensions ------------------------------
add(12, 'tuple', 'tuple-ops',
 'Кортежи: сложение, повтор и срез\n\n'
 '1. Кортеж изменить нельзя, но из него можно получить **новый**: `+` склеивает два кортежа, `* 2` повторяет.\n\n'
 '2. Срез работает как у списка: `days[1:3]` — элементы с 1 до 3, не включая 3.\n\n'
 '3. Кортеж из одного элемента пишется с запятой: `("blue",)` — без запятой это просто строка в скобках.\n\n'
 'Запомните: кортеж — как список, только без изменения внутри.',
 'Kortejlar: qo‘shish, takrorlash va kesma\n\n'
 '1. Kortejni o‘zgartirib bo‘lmaydi, lekin undan **yangisini** olish mumkin: `+` ikki kortejni yopishtiradi, `* 2` takrorlaydi.\n\n'
 '2. Kesma ro‘yxatdagidek ishlaydi: `days[1:3]` — 1 dan 3 gacha elementlar, 3 kirmaydi.\n\n'
 '3. Bitta elementli kortej vergul bilan yoziladi: `("blue",)` — vergulsiz bu shunchaki qavsdagi satr.\n\n'
 'Eslab qoling: kortej — ro‘yxat kabi, faqat ichini o‘zgartirib bo‘lmaydi.',
 '''a = (1, 2)
b = (3, 4)
print(a + b)
print(a * 2)
days = ("Mon", "Tue", "Wed", "Thu")
print(days[1:3])''', "(1, 2, 3, 4)\n(1, 2, 1, 2)\n('Tue', 'Wed')\n",
 tasks=(
  exercise('tuple-join', 'Склейте кортеж ("red", "green") и кортеж из одного элемента "blue". Выведите результат.',
           '("red", "green") korteji va bitta "blue" elementli kortejni yopishtiring. Natijani chiqaring.',
           'colors = ("red", "green") + ("blue",)\nprint(colors)', "('red', 'green', 'blue')\n"),
  exercise('tuple-slice', 'days = ("Mon", "Tue", "Wed", "Thu", "Fri"). Выведите срезом первые два дня.',
           'days = ("Mon", "Tue", "Wed", "Thu", "Fri"). Kesma bilan birinchi ikki kunni chiqaring.',
           'days = ("Mon", "Tue", "Wed", "Thu", "Fri")\nprint(days[:2])', "('Mon', 'Tue')\n"),
 ))

add(12, 'unpack-convert', 'list-comprehension',
 'Генератор списка: новый список в одну строку\n\n'
 '1. Обычный способ: пустой список, `for` и `append` — три строки. **Генератор списка** делает то же в одну: `[n * 2 for n in numbers]` — «n * 2 для каждого n из numbers».\n\n'
 '2. В конце можно добавить условие-фильтр: `[n for n in numbers if n % 2 == 0]` — только чётные.\n\n'
 '3. Работает и со строками: `[name for name in names if name.startswith("A")]`.\n\n'
 'Запомните порядок: [что положить for переменная in откуда if условие]. Если запутались — напишите сначала обычный for с append.',
 'Ro‘yxat generatori: bir qatorda yangi ro‘yxat\n\n'
 '1. Oddiy usul: bo‘sh ro‘yxat, `for` va `append` — uch qator. **Ro‘yxat generatori** xuddi shuni bitta qatorda qiladi: `[n * 2 for n in numbers]` — «numbers dagi har bir n uchun n * 2».\n\n'
 '2. Oxiriga shart-filtr qo‘shish mumkin: `[n for n in numbers if n % 2 == 0]` — faqat juftlari.\n\n'
 '3. Satrlar bilan ham ishlaydi: `[name for name in names if name.startswith("A")]`.\n\n'
 'Tartibni eslab qoling: [nima qo‘yish for o‘zgaruvchi in qayerdan if shart]. Adashsangiz — avval append li oddiy for yozing.',
 '''numbers = [1, 2, 3, 4]
doubled = [n * 2 for n in numbers]
evens = [n for n in numbers if n % 2 == 0]
names = ["Ali", "Bob", "Anna"]
a_names = [name for name in names if name.startswith("A")]
print(doubled)
print(evens)
print(a_names)''', "[2, 4, 6, 8]\n[2, 4]\n['Ali', 'Anna']\n",
 tasks=(
  exercise('squares-list', 'Прочитайте строку чисел через пробел. Генератором списка сделайте список их квадратов и выведите его. Для примера 1 2 3.',
           'Bo‘sh joy bilan ajratilgan sonlar satrini o‘qing. Ro‘yxat generatori bilan ularning kvadratlari ro‘yxatini tuzib chiqaring. Namunada 1 2 3.',
           'numbers = [int(part) for part in input().split()]\nprint([n * n for n in numbers])', '[1, 4, 9]\n', stdin='1 2 3\n'),
  exercise('long-words', 'words = ["apple", "kiwi", "banana"]. Генератором списка оставьте слова длиннее 4 букв и выведите список.',
           'words = ["apple", "kiwi", "banana"]. Ro‘yxat generatori bilan 4 harfdan uzun so‘zlarni qoldiring va ro‘yxatni chiqaring.',
           'words = ["apple", "kiwi", "banana"]\nprint([word for word in words if len(word) > 4])', "['apple', 'banana']\n"),
 ))
