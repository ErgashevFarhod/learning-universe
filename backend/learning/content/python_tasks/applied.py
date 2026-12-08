"""Two original applied tasks per session; no copied Stepik statements."""

T = {1: [{'title_ru': 'Две группы',
      'title_uz': 'Ikki guruh',
      'prompt_ru': 'В первой группе 12 учеников, во второй 8. Сохраните числа в переменных, выведите общее '
                   'количество.',
      'prompt_uz': 'Birinchi guruhda 12, ikkinchida 8. Sonlarni o‘zgaruvchida saqlab jami chiqaring.',
      'solution': 'first = 12\nsecond = 8\nprint(first + second)',
      'expected_output': '20\n',
      'sample_input': None,
      'files': [],
      'solution_files': []},
     {'title_ru': 'Остаток после покупки',
      'title_uz': 'Xariddan qolgan',
      'prompt_ru': 'Было 100, потратили 30 и 20. Сохраните значения и выведите остаток двумя '
                   'последовательными вычитаниями.',
      'prompt_uz': '100 bor edi, 30 va 20 sarflandi. Qiymatlarni saqlab ikki ketma-ket ayirishda qoldiqni '
                   'chiqaring.',
      'solution': 'balance = 100\nbalance = balance - 30\nbalance = balance - 20\nprint(balance)',
      'expected_output': '50\n',
      'sample_input': None,
      'files': [],
      'solution_files': []}],
 2: [{'title_ru': 'Последние цифры',
      'title_uz': 'Oxirgi raqamlar',
      'prompt_ru': 'Дано положительное двузначное целое. Выведите сумму двух цифр. Используйте // и %.',
      'prompt_uz': 'Musbat ikki xonali butun berilgan. Ikki raqam yig‘indisini// va% bilan chiqaring.',
      'solution': 'number = int(input())\nprint(number // 10 + number % 10)',
      'expected_output': '9\n',
      'sample_input': '45\n',
      'files': [],
      'solution_files': []},
     {'title_ru': 'Делим тетради',
      'title_uz': 'Daftar taqsimoti',
      'prompt_ru': 'Вводятся количество тетрадей и учеников, оба положительные целые. Выведите сколько '
                   'достанется каждому поровну и сколько останется, с новых строк.',
      'prompt_uz': 'Musbat daftar va o‘quvchi soni kiritiladi. Har biriga teng nechta va qoldiqni alohida '
                   'chiqaring.',
      'solution': 'items = int(input())\n'
                  'people = int(input())\n'
                  'print(items // people)\n'
                  'print(items % people)',
      'expected_output': '3\n2\n',
      'sample_input': '17\n5\n',
      'files': [],
      'solution_files': []}],
 3: [{'title_ru': 'Большее из двух',
      'title_uz': 'Ikkidan kattasi',
      'prompt_ru': 'Прочитайте два целых. Выведите большее, при равенстве любое из них. Не используйте max: '
                   'закрепляем if.',
      'prompt_uz': 'Ikki butunni o‘qing. Kattasini, teng bo‘lsa istalganini chiqaring. max emas if.',
      'solution': 'a = int(input())\nb = int(input())\nif a > b:\n    print(a)\nelse:\n    print(b)',
      'expected_output': '9\n',
      'sample_input': '4\n9\n',
      'files': [],
      'solution_files': []},
     {'title_ru': 'Модуль числа',
      'title_uz': 'Son moduli',
      'prompt_ru': 'Прочитайте целое. Выведите его абсолютное значение через if: отрицательное замените '
                   'противоположным.',
      'prompt_uz': 'Butunni o‘qing. if bilan mutlaq qiymat: manfiyni teskarisiga almashtiring.',
      'solution': 'number = int(input())\nif number < 0:\n    number = -number\nprint(number)',
      'expected_output': '7\n',
      'sample_input': '-7\n',
      'files': [],
      'solution_files': []}],
 4: [{'title_ru': 'Билет со скидкой',
      'title_uz': 'Chegirmali chipta',
      'prompt_ru': 'Прочитайте возраст и строку yes/no о студенческом билете. Скидка, если возраст меньше 7 '
                   'или билет yes. Выведите Discount либо Regular.',
      'prompt_uz': 'Yosh va talabalik bileti yes/no o‘qing. Yosh 7 dan kichik yoki bilet yes bo‘lsa '
                   'Discount, aks holda Regular.',
      'solution': 'age = int(input())\n'
                  'student = input()\n'
                  'if age < 7 or student == "yes":\n'
                  '    print("Discount")\n'
                  'else:\n'
                  '    print("Regular")',
      'expected_output': 'Discount\n',
      'sample_input': '18\nyes\n',
      'files': [],
      'solution_files': []},
     {'title_ru': 'Попадание в отрезок',
      'title_uz': 'Kesma ichida',
      'prompt_ru': 'Вводятся left, right, x; left<=right. Выведите Inside, если x между границами '
                   'включительно, иначе Outside.',
      'prompt_uz': 'left, right, x, left<=right. x chegaralar bilan ichida bo‘lsa Inside, aks holda Outside.',
      'solution': 'left = int(input())\n'
                  'right = int(input())\n'
                  'x = int(input())\n'
                  'if left <= x <= right:\n'
                  '    print("Inside")\n'
                  'else:\n'
                  '    print("Outside")',
      'expected_output': 'Inside\n',
      'sample_input': '2\n8\n8\n',
      'files': [],
      'solution_files': []}],
 5: [{'title_ru': 'Квадраты до N',
      'title_uz': 'Ngacha kvadrat',
      'prompt_ru': 'Дано N от 1 до 10. Выведите квадраты чисел 1..N, каждый с новой строки.',
      'prompt_uz': 'N 1 dan 10 gacha.1..N son kvadratini alohida chiqaring.',
      'solution': 'n = int(input())\nfor number in range(1, n + 1):\n    print(number * number)',
      'expected_output': '1\n4\n9\n',
      'sample_input': '3\n',
      'files': [],
      'solution_files': []},
     {'title_ru': 'Каждая вторая отметка',
      'title_uz': 'Har ikkinchi belgi',
      'prompt_ru': 'Дано N>=0. Выведите чётные числа от 0 до N включительно, по одному в строке. Примените '
                   'шаг range.',
      'prompt_uz': 'N>=0.0 danNgacha juft sonni alohida chiqaring. range qadamidan foydalaning.',
      'solution': 'n = int(input())\nfor number in range(0, n + 1, 2):\n    print(number)',
      'expected_output': '0\n2\n4\n6\n',
      'sample_input': '6\n',
      'files': [],
      'solution_files': []}],
 6: [{'title_ru': 'Сумма от 1 до N',
      'title_uz': '1 danNgacha yig‘indi',
      'prompt_ru': 'Дано N>=1. Накопите сумму 1..N циклом, выведите после цикла.',
      'prompt_uz': 'N>=1. Siklda 1..N yig‘ing, keyin chiqaring.',
      'solution': 'n = int(input())\n'
                  'total = 0\n'
                  'for number in range(1, n + 1):\n'
                  '    total += number\n'
                  'print(total)',
      'expected_output': '15\n',
      'sample_input': '5\n',
      'files': [],
      'solution_files': []},
     {'title_ru': 'Положительные измерения',
      'title_uz': 'Musbat o‘lchov',
      'prompt_ru': 'Вводится N>=1, затем N целых отдельными строками. Посчитайте только положительные, ноль '
                   'не подходит.',
      'prompt_uz': 'N>=1, keyin N butun alohida. Faqat musbatni sanang, nol kirmaydi.',
      'solution': 'n = int(input())\n'
                  'count = 0\n'
                  'for i in range(n):\n'
                  '    if int(input()) > 0:\n'
                  '        count += 1\n'
                  'print(count)',
      'expected_output': '2\n',
      'sample_input': '4\n5\n0\n-2\n7\n',
      'files': [],
      'solution_files': []}],
 7: [{'title_ru': 'Сумма цифр',
      'title_uz': 'Raqamlar yig‘indisi',
      'prompt_ru': 'Дано неотрицательное целое. Через while, //, % найдите сумму цифр; для 0 ответ 0.',
      'prompt_uz': 'Manfiy bo‘lmagan butun. while, //, % bilan raqam yig‘indisi;0 ga 0.',
      'solution': 'number = int(input())\n'
                  'total = 0\n'
                  'while number > 0:\n'
                  '    total += number % 10\n'
                  '    number //= 10\n'
                  'print(total)',
      'expected_output': '10\n',
      'sample_input': '1234\n',
      'files': [],
      'solution_files': []},
     {'title_ru': 'До первого нуля',
      'title_uz': 'Birinchi nolgacha',
      'prompt_ru': 'Читайте целые до 0. Ноль завершает ввод и не прибавляется. Выведите сумму предыдущих '
                   'чисел. В данных обязательно есть 0.',
      'prompt_uz': '0 gacha butun o‘qing.0 tugatadi, qo‘shilmaydi. Oldingi son yig‘indisi. Kirishda 0 '
                   'albatta bor.',
      'solution': 'total = 0\n'
                  'while True:\n'
                  '    number = int(input())\n'
                  '    if number == 0:\n'
                  '        break\n'
                  '    total += number\n'
                  'print(total)',
      'expected_output': '9\n',
      'sample_input': '4\n5\n0\n',
      'files': [],
      'solution_files': []}],
 8: [{'title_ru': 'Координаты мест',
      'title_uz': 'Joy koordinatasi',
      'prompt_ru': 'Даны rows, cols от 1 до 5. Вложенными циклами выведите все пары ряд/место от 1, через '
                   'пробел.',
      'prompt_uz': 'rows, cols 1..5. Ichki siklda 1 dan qator/joy juftini bo‘shliq bilan chiqaring.',
      'solution': 'rows = int(input())\n'
                  'cols = int(input())\n'
                  'for row in range(1, rows + 1):\n'
                  '    for col in range(1, cols + 1):\n'
                  '        print(row, col)',
      'expected_output': '1 1\n1 2\n1 3\n2 1\n2 2\n2 3\n',
      'sample_input': '2\n3\n',
      'files': [],
      'solution_files': []},
     {'title_ru': 'Пары с заданной суммой',
      'title_uz': 'Berilgan yig‘indili juft',
      'prompt_ru': 'Даны N>=1 и total. Выведите пары a, b от 1 до N, где a+b==total. Перебирайте a снаружи, '
                   'b внутри.',
      'prompt_uz': 'N>=1 va total.1..Ndagi a+b==total juftni chiqaring. a tashqi, b ichki.',
      'solution': 'n = int(input())\n'
                  'total = int(input())\n'
                  'for a in range(1, n + 1):\n'
                  '    for b in range(1, n + 1):\n'
                  '        if a + b == total:\n'
                  '            print(a, b)',
      'expected_output': '1 3\n2 2\n3 1\n',
      'sample_input': '3\n4\n',
      'files': [],
      'solution_files': []}],
 9: [{'title_ru': 'Слово наоборот',
      'title_uz': 'Teskari so‘z',
      'prompt_ru': 'Прочитайте непустое слово. Выведите True, если оно равно своему развороту, иначе False. '
                   'Регистр учитывается.',
      'prompt_uz': 'Bo‘sh bo‘lmagan so‘z. Teskari ko‘rinishiga teng bo‘lsa True, aks holda False. Registr '
                   'muhim.',
      'solution': 'word = input()\nprint(word == word[::-1])',
      'expected_output': 'True\n',
      'sample_input': 'level\n',
      'files': [],
      'solution_files': []},
     {'title_ru': 'Гласные буквы',
      'title_uz': 'Unli harflar',
      'prompt_ru': 'Прочитайте строку из строчных латинских букв. Посчитайте символы из набора "aeiou".',
      'prompt_uz': 'Kichik lotin harfli satr. "aeiou"dagi belgilar sonini toping.',
      'solution': 'text = input()\n'
                  'count = 0\n'
                  'for letter in text:\n'
                  '    if letter in "aeiou":\n'
                  '        count += 1\n'
                  'print(count)',
      'expected_output': '4\n',
      'sample_input': 'universe\n',
      'files': [],
      'solution_files': []}],
 10: [{'title_ru': 'Аккуратная фраза',
       'title_uz': 'Tartibli jumla',
       'prompt_ru': 'Дана строка слов с лишними пробелами/табуляциями. Сохраните слова, между ними один '
                    'пробел, по краям ничего.',
       'prompt_uz': 'Ortiqcha bo‘shliq/tabli so‘zlar. So‘z orasida bitta bo‘shliq, chetda hech narsa.',
       'solution': 'text = input()\nprint(" ".join(text.split()))',
       'expected_output': 'Ali Karim\n',
       'sample_input': '  Ali   Karim  \n',
       'files': [],
       'solution_files': []},
      {'title_ru': 'Фамилия и инициалы',
       'title_uz': 'Familiya va bosh harf',
       'prompt_ru': 'Вводятся три слова: имя, отчество, фамилия. Выведите фамилию, пробел, первые буквы '
                    'первых двух слов с точками. Все слова непустые.',
       'prompt_uz': 'Uch so‘z: ism, ota ismi, familiya. Familiya, bo‘shliq, dastlabki ikkisining bosh harfi '
                    'nuqta bilan.',
       'solution': 'parts = input().split()\nprint(parts[2] + " " + parts[0][0] + "." + parts[1][0] + ".")',
       'expected_output': 'Karimov A.B.\n',
       'sample_input': 'Ali Bek Karimov\n',
       'files': [],
       'solution_files': []}],
 11: [{'title_ru': 'Размах измерений',
       'title_uz': 'O‘lchov oralig‘i',
       'prompt_ru': 'Прочитайте непустой ряд целых одной строкой. Соберите список int. Выведите max-min.',
       'prompt_uz': 'Bo‘sh bo‘lmagan butunlar qatori. int list yig‘ib max-min chiqaring.',
       'solution': 'numbers = []\n'
                   'for part in input().split():\n'
                   '    numbers.append(int(part))\n'
                   'print(max(numbers) - min(numbers))',
       'expected_output': '8\n',
       'sample_input': '2 10 4\n',
       'files': [],
       'solution_files': []},
      {'title_ru': 'Оставляем положительные',
       'title_uz': 'Musbatni qoldiramiz',
       'prompt_ru': 'Прочитайте целые одной строкой, соберите новый список только положительных в исходном '
                    'порядке. Выведите Python-список.',
       'prompt_uz': 'Bir qatordagi butundan faqat musbat yangi ro‘yxat, asl tartibda. Python-list chiqaring.',
       'solution': 'result = []\n'
                   'for part in input().split():\n'
                   '    number = int(part)\n'
                   '    if number > 0:\n'
                   '        result.append(number)\n'
                   'print(result)',
       'expected_output': '[3, 5]\n',
       'sample_input': '-2 3 0 5\n',
       'files': [],
       'solution_files': []}],
 12: [{'title_ru': 'Два минимальных',
       'title_uz': 'Ikki kichik',
       'prompt_ru': 'Даны минимум два целых одной строкой. Отсортируйте список, выведите первые два через '
                    'пробел. Повторы допустимы.',
       'prompt_uz': 'Bir qatorda kamida ikki butun. Saralab dastlabki ikkitasini bo‘shliq bilan chiqaring. '
                    'Takror mumkin.',
       'solution': 'numbers = []\n'
                   'for part in input().split():\n'
                   '    numbers.append(int(part))\n'
                   'numbers.sort()\n'
                   'print(numbers[0], numbers[1])',
       'expected_output': '1 1\n',
       'sample_input': '4 1 3 1\n',
       'files': [],
       'solution_files': []},
      {'title_ru': 'Независимый рейтинг',
       'title_uz': 'Mustaqil reyting',
       'prompt_ru': 'Дан список[4, 1, 3]. Создайте отсортированную по убыванию копию. Выведите её и исходный '
                    'список, который должен сохраниться.',
       'prompt_uz': '[4, 1, 3] berilgan. Kamayuvchi saralangan nusxa yarating. Nusxa va o‘zgarmagan aslini '
                    'chiqaring.',
       'solution': 'numbers = [4, 1, 3]\n'
                   'ordered = sorted(numbers, reverse=True)\n'
                   'print(ordered)\n'
                   'print(numbers)',
       'expected_output': '[4, 3, 1]\n[4, 1, 3]\n',
       'sample_input': None,
       'files': [],
       'solution_files': []}],
 13: [{'title_ru': 'Функция выбора',
       'title_uz': 'Tanlash funksiyasi',
       'prompt_ru': 'show_larger(a, b) должна печатать большее число через if, без return. Вызовите для 4, 9 '
                    'и 10, 2.',
       'prompt_uz': 'show_larger(a, b) if bilan kattasini chiqarsin, returnsiz.4, 9 va 10, 2 ga chaqiring.',
       'solution': 'def show_larger(a, b):\n'
                   '    if a > b:\n'
                   '        print(a)\n'
                   '    else:\n'
                   '        print(b)\n'
                   '\n'
                   'show_larger(4, 9)\n'
                   'show_larger(10, 2)',
       'expected_output': '9\n10\n',
       'sample_input': None,
       'files': [],
       'solution_files': []},
      {'title_ru': 'Линии разной длины',
       'title_uz': 'Turli uzunlikli chiziq',
       'prompt_ru': 'line(length) печатает length дефисов. Вызовите для 3, затем 5. Не копируйте тело '
                    'дважды.',
       'prompt_uz': 'line(length) lengthta chiziq chiqarsin.3, keyin 5 ga chaqiring. Tanani ko‘chirmang.',
       'solution': 'def line(length):\n    print("-" * length)\n\nline(3)\nline(5)',
       'expected_output': '---\n-----\n',
       'sample_input': None,
       'files': [],
       'solution_files': []}],
 14: [{'title_ru': 'Модуль как результат',
       'title_uz': 'Modul natija sifatida',
       'prompt_ru': 'absolute(number) возвращает абсолютное значение без abs. Выведите absolute(-8)+2.',
       'prompt_uz': 'absolute(number) abssiz mutlaq qiymat qaytarsin. absolute(-8)+2 chiqaring.',
       'solution': 'def absolute(number):\n'
                   '    if number < 0:\n'
                   '        return -number\n'
                   '    return number\n'
                   '\n'
                   'print(absolute(-8) + 2)',
       'expected_output': '10\n',
       'sample_input': None,
       'files': [],
       'solution_files': []},
      {'title_ru': 'Сумма положительных',
       'title_uz': 'Musbat yig‘indisi',
       'prompt_ru': 'positive_total(numbers) возвращает сумму только положительных. Выведите для [-2, 0, 3, '
                    '5] и [].',
       'prompt_uz': 'positive_total(numbers) faqat musbat yig‘indisi. [-2, 0, 3, 5] va[]ga chiqaring.',
       'solution': 'def positive_total(numbers):\n'
                   '    total = 0\n'
                   '    for number in numbers:\n'
                   '        if number > 0:\n'
                   '            total += number\n'
                   '    return total\n'
                   '\n'
                   'print(positive_total([-2, 0, 3, 5]))\n'
                   'print(positive_total([]))',
       'expected_output': '8\n0\n',
       'sample_input': None,
       'files': [],
       'solution_files': []}],
 15: [{'title_ru': 'Ограничитель значения',
       'title_uz': 'Qiymat cheklovi',
       'prompt_ru': 'clamp(number, minimum=0) возвращает minimum, если number меньше, иначе number. Выведите '
                    'clamp(-5), clamp(-5, minimum=-10).',
       'prompt_uz': 'clamp(number, minimum=0) kichik bo‘lsa minimum, aks holda number. clamp(-5), clamp(-5, '
                    'minimum=-10) chiqaring.',
       'solution': 'def clamp(number, minimum=0):\n'
                   '    if number < minimum:\n'
                   '        return minimum\n'
                   '    return number\n'
                   '\n'
                   'print(clamp(-5))\n'
                   'print(clamp(-5, minimum=-10))',
       'expected_output': '0\n-5\n',
       'sample_input': None,
       'files': [],
       'solution_files': []},
      {'title_ru': 'Добавить без изменения',
       'title_uz': 'O‘zgartirmay qo‘shish',
       'prompt_ru': 'with_item(numbers, item=0) возвращает копию с новым item в конце. Для[1, 2] выведите '
                    'стандартный результат, затем исходный.',
       'prompt_uz': 'with_item(numbers, item=0) oxiriga item qo‘shilgan nusxa. [1, 2]ga standart natija, '
                    'keyin asl.',
       'solution': 'def with_item(numbers, item=0):\n'
                   '    result = numbers.copy()\n'
                   '    result.append(item)\n'
                   '    return result\n'
                   '\n'
                   'values = [1, 2]\n'
                   'print(with_item(values))\n'
                   'print(values)',
       'expected_output': '[1, 2, 0]\n[1, 2]\n',
       'sample_input': None,
       'files': [],
       'solution_files': []}],
 16: [{'title_ru': 'Чтение и отбор',
       'title_uz': 'O‘qish va tanlash',
       'prompt_ru': 'Напишите parse(text)→list целых и positives(numbers)→новый list положительных. '
                    'Прочитайте строку и выведите результат двух связанных шагов.',
       'prompt_uz': 'parse(text)→butun list va positives(numbers)→yangi musbat list. Satr o‘qib ikki bog‘liq '
                    'qadam natijasini chiqaring.',
       'solution': 'def parse(text):\n'
                   '    result = []\n'
                   '    for part in text.split():\n'
                   '        result.append(int(part))\n'
                   '    return result\n'
                   '\n'
                   'def positives(numbers):\n'
                   '    result = []\n'
                   '    for number in numbers:\n'
                   '        if number > 0:\n'
                   '            result.append(number)\n'
                   '    return result\n'
                   '\n'
                   'print(positives(parse(input())))',
       'expected_output': '[3, 5]\n',
       'sample_input': '-2 3 0 5\n',
       'files': [],
       'solution_files': []},
      {'title_ru': 'Отчёт по границе',
       'title_uz': 'Chegara hisoboti',
       'prompt_ru': 'count_passed(scores, minimum=60) возвращает количество баллов>=minimum. report(count) '
                    'возвращает "Passed: "+str(count). Свяжите функции для [59, 60, 61] и выведите.',
       'prompt_uz': 'count_passed(scores, minimum=60) mos ball soni, report(count) "Passed: "+str(count). '
                    '[59, 60, 61]ga bog‘lab chiqaring.',
       'solution': 'def count_passed(scores, minimum=60):\n'
                   '    count = 0\n'
                   '    for score in scores:\n'
                   '        if score >= minimum:\n'
                   '            count += 1\n'
                   '    return count\n'
                   '\n'
                   'def report(count):\n'
                   '    return "Passed: " + str(count)\n'
                   '\n'
                   'print(report(count_passed([59, 60, 61])))',
       'expected_output': 'Passed: 2\n',
       'sample_input': None,
       'files': [],
       'solution_files': []}],
 17: [{'title_ru': 'Частоты букв',
       'title_uz': 'Harf miqdori',
       'prompt_ru': 'Для строки из строчных букв посчитайте частоты символов в словаре. Выведите частоту a '
                    'через get, чтобы отсутствие давало 0.',
       'prompt_uz': 'Kichik harf satrida belgilarni lug‘atda sanang. a sonini get bilan, yo‘qlikka 0 '
                    'chiqaring.',
       'solution': 'counts = {}\n'
                   'for letter in input():\n'
                   '    counts[letter] = counts.get(letter, 0) + 1\n'
                   'print(counts.get("a", 0))',
       'expected_output': '3\n',
       'sample_input': 'banana\n',
       'files': [],
       'solution_files': []},
      {'title_ru': 'Сумма цен',
       'title_uz': 'Narx yig‘indisi',
       'prompt_ru': 'prices={"book":12000, "pen":3000}. Вводится строка названий через пробел; все есть в '
                    'prices, повторы означают несколько товаров. Выведите общую стоимость.',
       'prompt_uz': 'prices={"book":12000, "pen":3000}. Narxdagi nomlar bo‘shliq bilan, takror bir necha mahsulot. Total narxni chiqaring.',
       'solution': 'prices = {"book": 12000, "pen": 3000}\n'
                   'total = 0\n'
                   'for name in input().split():\n'
                   '    total += prices[name]\n'
                   'print(total)',
       'expected_output': '18000\n',
       'sample_input': 'book pen pen\n',
       'files': [],
       'solution_files': []}],
 18: [{'title_ru': 'Общие буквы',
       'title_uz': 'Umumiy harf',
       'prompt_ru': 'Прочитайте два слова в нижнем регистре. Выведите количество разных букв, которые есть в '
                    'обоих.',
       'prompt_uz': 'Ikki kichik harfli so‘z. Ikkalasida bor turli harf sonini chiqaring.',
       'solution': 'first = set(input())\nsecond = set(input())\nprint(len(first & second))',
       'expected_output': '2\n',
       'sample_input': 'book\nlook\n',
       'files': [],
       'solution_files': []},
      {'title_ru': 'Только первая группа',
       'title_uz': 'Faqat birinchi guruh',
       'prompt_ru': 'Даны две строки слов без пунктуации. Выведите в алфавитном порядке Python-список слов, '
                    'которые есть в первой, но нет во второй.',
       'prompt_uz': 'Tinishsiz ikki so‘z qatori. Faqat birinchida bor so‘zni alifboda Python-list chiqaring.',
       'solution': 'first = set(input().split())\n'
                   'second = set(input().split())\n'
                   'print(sorted(first - second))',
       'expected_output': "['blue', 'red']\n",
       'sample_input': 'red blue green\ngreen yellow\n',
       'files': [],
       'solution_files': []}],
 19: [{'title_ru': 'Среднее переменного набора',
       'title_uz': 'O‘zgaruvchan to‘plam o‘rtachasi',
       'prompt_ru': 'Напишите функцию average(*numbers), которая возвращает среднее арифметическое '
                    'переданных чисел. Если аргументов нет, верните None. Выведите результаты вызовов '
                    'average(2, 4, 6) и average() на отдельных строках. Исключения здесь не нужны.',
       'prompt_uz': 'Berilgan sonlarning o‘rtacha arifmetik qiymatini qaytaruvchi average(*numbers) '
                    'funksiyasini yozing. Argument bo‘lmasa, None qaytarsin. average(2, 4, 6) va average() '
                    'natijalarini alohida qatorlarda chiqaring. Bu masalada istisnolar kerak emas.',
       'solution': 'def average(*numbers):\n'
                   '    if not numbers:\n'
                   '        return None\n'
                   '    return sum(numbers) / len(numbers)\n'
                   '\n'
                   'print(average(2, 4, 6))\n'
                   'print(average())',
       'expected_output': '4.0\nNone\n',
       'sample_input': None,
       'files': [],
       'solution_files': []},
      {'title_ru': 'Карточка с настройками',
       'title_uz': 'Sozlamali kartochka',
       'prompt_ru': 'Напишите card(name, **details): создайте словарь с ключом name, затем добавьте '
                    'дополнительные поля методом update и верните словарь. Вызовите функцию с именем "Ali" и '
                    'city="Samarkand". Выведите значения name и city через пробел.',
       'prompt_uz': 'card(name, **details) funksiyasini yozing: name kalitli lug‘at yarating, update orqali '
                    'qo‘shimcha maydonlarni qo‘shing va lug‘atni qaytaring. Funksiyani "Ali" va '
                    'city="Samarkand" bilan chaqiring. name va city qiymatlarini bo‘sh joy bilan ajratib '
                    'chiqaring.',
       'solution': 'def card(name, **details):\n'
                   '    result = {"name": name}\n'
                   '    result.update(details)\n'
                   '    return result\n'
                   '\n'
                   'profile = card("Ali", city="Samarkand")\n'
                   'print(profile["name"])\n'
                   'print(profile["city"])',
       'expected_output': 'Ali\nSamarkand\n',
       'sample_input': None,
       'files': [],
       'solution_files': []}],
 20: [{'title_ru': 'Свой модуль утроения',
       'title_uz': 'Uch baravar moduli',
       'prompt_ru': 'Раскройте файл lesson_tools.py под условием. Напишите в нём функцию triple(number), '
                    'возвращающую число, умноженное на 3. В основном редакторе main.py импортируйте '
                    'lesson_tools и выведите результат lesson_tools.triple(4).',
       'prompt_uz': 'Shart ostidagi lesson_tools.py faylini oching. Unda sonni 3 ga ko‘paytirib qaytaruvchi '
                    'triple(number) funksiyasini yozing. Asosiy main.py muharririda lesson_tools modulini '
                    'import qiling va lesson_tools.triple(4) natijasini chiqaring.',
       'solution': 'import lesson_tools\nprint(lesson_tools.triple(4))',
       'expected_output': '12\n',
       'sample_input': None,
       'files': [{'name': 'lesson_tools.py', 'code': ''}],
       'solution_files': [{'name': 'lesson_tools.py',
                           'code': 'def triple(number):\n    return number * 3\n'}]},
      {'title_ru': 'Модуль очистки',
       'title_uz': 'Tozalash moduli',
       'prompt_ru': 'В приложенном text_tools.py уже есть функция clean(text): она убирает пробелы по краям '
                    'и переводит строку в нижний регистр. Через from ... import ... as импортируйте её под '
                    'именем normalize. Прочитайте одну строку через input(), вызовите normalize и выведите '
                    'результат.',
       'prompt_uz': 'Ilova qilingan text_tools.py faylida clean(text) funksiyasi tayyor: u chetdagi bo‘sh '
                    'joylarni olib tashlaydi va harflarni kichik registrga o‘tkazadi. Uni from ... import '
                    '... as yordamida normalize nomi bilan import qiling. input() orqali bitta qator o‘qing, '
                    'normalize funksiyasini chaqiring va natijani chiqaring.',
       'solution': 'from text_tools import clean as normalize\nprint(normalize(input()))',
       'expected_output': 'python\n',
       'sample_input': '  PYTHON  \n',
       'files': [{'name': 'text_tools.py', 'code': 'def clean(text):\n    return text.strip().lower()\n'}],
       'solution_files': [{'name': 'text_tools.py',
                           'code': 'def clean(text):\n    return text.strip().lower()\n'}]}],
 21: [{'title_ru': 'Счётчик неверных записей',
       'title_uz': 'Noto‘g‘ri yozuv soni',
       'prompt_ru': 'Переберите список ["4", "x", "3.5", "7"]. Для каждого элемента попробуйте int(text). '
                    'Считайте только неудачные преобразования: обработайте ValueError и увеличьте счётчик. В '
                    'конце выведите количество ошибок. Общий except не используйте.',
       'prompt_uz': '["4", "x", "3.5", "7"] ro‘yxatini ko‘rib chiqing. Har bir element uchun int(text) ni '
                    'sinang. Faqat muvaffaqiyatsiz o‘girishlarni sanang: ValueError ni ushlab, hisoblagichni '
                    'oshiring. Oxirida xatolar sonini chiqaring. Umumiy except ishlatmang.',
       'solution': 'failed = 0\n'
                   'for text in ["4", "x", "3.5", "7"]:\n'
                   '    try:\n'
                   '        int(text)\n'
                   '    except ValueError:\n'
                   '        failed += 1\n'
                   'print(failed)',
       'expected_output': '2\n',
       'sample_input': None,
       'files': [],
       'solution_files': []},
      {'title_ru': 'Первый корректный ввод',
       'title_uz': 'Birinchi to‘g‘ri kirish',
       'prompt_ru': 'Читайте строки через input(), пока не встретится запись целого числа. При ValueError '
                    'выведите Retry и запросите следующую строку. При успехе выведите полученное число и '
                    'завершите цикл через break. Во входных данных обязательно есть корректное целое число.',
       'prompt_uz': 'Butun son yozuvi uchraguncha input() orqali qatorlarni o‘qing. ValueError bo‘lsa, Retry '
                    'chiqaring va keyingi qatorni o‘qing. Muvaffaqiyatli bo‘lsa, olingan sonni chiqaring va '
                    'break bilan siklni tugating. Kirish ma’lumotlarida kamida bitta to‘g‘ri butun son bor.',
       'solution': 'while True:\n'
                   '    text = input()\n'
                   '    try:\n'
                   '        number = int(text)\n'
                   '    except ValueError:\n'
                   '        print("Retry")\n'
                   '        continue\n'
                   '    print(number)\n'
                   '    break',
       'expected_output': 'Retry\nRetry\n9\n',
       'sample_input': 'bad\n2.5\n9\n',
       'files': [],
       'solution_files': []}],
 22: [{'title_ru': 'Допустимый возраст',
       'title_uz': 'Yaroqli yosh',
       'prompt_ru': 'Напишите parse_age(text). Преобразуйте текст через int; допустимый возраст — от 0 до '
                    '120 включительно. Если число вне диапазона, вызовите raise ValueError. Обработайте '
                    'строки "18" и "150" в цикле: в except ValueError выводите Invalid, в else — возраст.',
       'prompt_uz': 'parse_age(text) funksiyasini yozing. Matnni int bilan songa aylantiring; yosh 0 dan 120 '
                    'gacha, chegaralar ham kiradi. Son oraliqdan tashqarida bo‘lsa, raise ValueError '
                    'chaqiring. Siklda "18" va "150" qatorlarini tekshiring: except ValueError ichida '
                    'Invalid, else ichida yoshni chiqaring.',
       'solution': 'def parse_age(text):\n'
                   '    age = int(text)\n'
                   '    if not 0 <= age <= 120:\n'
                   '        raise ValueError("Age out of range")\n'
                   '    return age\n'
                   '\n'
                   'for text in ["18", "150"]:\n'
                   '    try:\n'
                   '        age = parse_age(text)\n'
                   '    except ValueError:\n'
                   '        print("Invalid")\n'
                   '    else:\n'
                   '        print(age)',
       'expected_output': '18\nInvalid\n',
       'sample_input': None,
       'files': [],
       'solution_files': []},
      {'title_ru': 'Уборка при отказе',
       'title_uz': 'Rad etishda tozalash',
       'prompt_ru': 'Создайте конструкцию try / except ValueError / finally. В try намеренно вызовите raise '
                    'ValueError. В except выведите Invalid, в finally — Done. После всей конструкции '
                    'выведите After. Посмотрите, в каком порядке выполняются эти три действия.',
       'prompt_uz': 'try / except ValueError / finally tuzilmasini yarating. try ichida ataylab raise '
                    'ValueError chaqiring. except ichida Invalid, finally ichida Done chiqaring. Butun '
                    'tuzilmadan keyin After chiqaring. Uchta amalning bajarilish tartibini kuzating.',
       'solution': 'try:\n'
                   '    raise ValueError("Invalid")\n'
                   'except ValueError:\n'
                   '    print("Invalid")\n'
                   'finally:\n'
                   '    print("Done")\n'
                   'print("After")',
       'expected_output': 'Invalid\nDone\nAfter\n',
       'sample_input': None,
       'files': [],
       'solution_files': []}],
 23: [{'title_ru': 'Сохраняем итог',
       'title_uz': 'Yakun saqlash',
       'prompt_ru': 'Создайте словарь с именем Ali и суммой чисел [4, 5, 3] в полях name и total. Сохраните '
                    'словарь в report.json через json.dump, используя with и UTF-8. Затем отдельным with '
                    'прочитайте файл через json.load. Выведите восстановленные name и total через пробел.',
       'prompt_uz': 'name va total maydonlarida Ali ismi va [4, 5, 3] sonlarining yig‘indisi bo‘lgan lug‘at '
                    'yarating. with, UTF-8 va json.dump orqali uni report.json fayliga saqlang. Keyin '
                    'alohida with ichida json.load bilan o‘qing. Tiklangan name va total qiymatlarini bo‘sh '
                    'joy bilan ajratib chiqaring.',
       'solution': 'import json\n'
                   'report = {"name": "Ali", "total": sum([4, 5, 3])}\n'
                   'with open("report.json", "w", encoding="utf-8") as file:\n'
                   '    json.dump(report, file)\n'
                   'with open("report.json", "r", encoding="utf-8") as file:\n'
                   '    restored = json.load(file)\n'
                   'print(restored["name"], restored["total"])',
       'expected_output': 'Ali 12\n',
       'sample_input': None,
       'files': [],
       'solution_files': []},
      {'title_ru': 'Журнал строк',
       'title_uz': 'Qator jurnali',
       'prompt_ru': 'Во вспомогательном log.txt уже записана строка Start с переводом строки. Откройте файл '
                    'в режиме a и допишите Done с переводом строки. Затем откройте файл для чтения и '
                    'выведите количество строк. Исходную строку Start не перезаписывайте.',
       'prompt_uz': 'Yordamchi log.txt faylida Start va yangi qator belgisi bor. Faylni a rejimida ochib, '
                    'Done va yangi qator belgisini qo‘shing. Keyin faylni o‘qish uchun oching va qatorlar '
                    'sonini chiqaring. Dastlabki Start qatorini almashtirmang.',
       'solution': 'with open("log.txt", "a", encoding="utf-8") as file:\n'
                   '    file.write("Done\\n")\n'
                   'with open("log.txt", "r", encoding="utf-8") as file:\n'
                   '    print(len(file.readlines()))',
       'expected_output': '2\n',
       'sample_input': None,
       'files': [{'name': 'log.txt', 'code': 'Start\n'}],
       'solution_files': [{'name': 'log.txt', 'code': 'Start\n'}]}]}
