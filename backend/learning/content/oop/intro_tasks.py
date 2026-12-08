from .common import block

BOOK_TEST = '''b1 = Book("First Book", "Tom", 480)
b2 = Book("Small Book", "Sam", 60)
print(f"{b1.title} — {b1.author} ({b1.pages} pages)")
print(f"{b2.title} — {b2.author} ({b2.pages} pages)")'''
BOOK_SOLUTION = '''class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

''' + BOOK_TEST
PHONE_SOLUTION = '''class Phone:
    def __init__(self, brand, model, battery=100):
        self.brand = brand
        self.model = model
        self.battery = battery
        self.is_on = False

p1 = Phone("Samsung", "A55")
p2 = Phone("Apple", "iPhone", 45)
print(p1.brand, p1.model, p1.battery, p1.is_on)
print(p2.brand, p2.model, p2.battery, p2.is_on)'''
TASKS = [
 dict(slug='oop-task-book',title_ru='41 · Задача 3.1. Книга',title_uz='41 · 3.1-masala. Kitob',
 ru='Создай класс Book. При создании книга получает три значения: название (title), автора (author) и количество страниц (pages). Создай две книги и выведи информацию о каждой в формате: Название — Автор (N стр.). Это задача 3.1 со страницы 15 документа.',
 uz='Book klassini yarating. Kitob yaratishda uch qiymat oladi: sarlavha (title), muallif (author), betlar soni (pages). Ikki kitob yaratib, har biri haqida «Sarlavha — Muallif (N pages)» shaklida chiqaring. Bu hujjat 15-betidagi 3.1-masala.',
 hint_ru='Вспомните структуру: class Book → def __init__(self, title, author, pages) → self.title = title. Так же сохраните author и pages. После класса создайте b1 и b2; код «Проверь себя» можно использовать для вывода.',
 hint_uz='Tuzilmani eslang: class Book → def __init__(self, title, author, pages) → self.title = title. author va pagesni ham saqlang. Klassdan keyin b1 va b2 yarating; «O‘zingizni tekshiring» kodidan chiqarish uchun foydalaning.',
 starter='''class Book:
    def __init__(self, title, author, pages):
        # Save three attributes
        pass

# Create two books and print their data
''', solution=BOOK_SOLUTION,output='First Book — Tom (480 pages)\nSmall Book — Sam (60 pages)\n'),
 dict(slug='oop-task-phone',title_ru='41 · Задача 3.2. Телефон',title_uz='41 · 3.2-masala. Telefon',
 ru='Создай класс Phone: при создании принимает brand, model и battery; battery по умолчанию равен 100; атрибут is_on всегда равен False при создании. Его не передают в скобках. Это условия задачи 3.2 на странице 15. Создай два телефона: первый без явного battery, второй с battery=45. Выведи brand, model, battery, is_on для каждого.',
 uz='Phone klassini yarating: yaratishda brand, model va battery oladi; battery standart qiymati 100; is_on atributi yaratilganda doim False. Uni qavs ichida uzatmang. Bu 15-betdagi 3.2-masala shartlari. Ikki telefon yarating: birida battery aniq berilmasin, ikkinchisida battery=45. Har biri uchun brand, model, battery, is_on chiqaring.',
 hint_ru='Параметр со значением по умолчанию идёт после обязательных. self.is_on = False записывается внутри __init__. Посмотрите пример Phone в теории, но добавьте model.',
 hint_uz='Standart qiymatli parametr majburiylardan keyin yoziladi. self.is_on = False __init__ ichida yoziladi. Nazariyadagi Phone misoliga qarang, ammo modelni qo‘shing.',
 starter='# Напишите класс Phone / Phone klassini yozing\n',solution=PHONE_SOLUTION,output='Samsung A55 100 False\nApple iPhone 45 False\n')]

def task_blocks(data):
    return [block('instructions','theory',data['ru'],data['uz'],hint_ru=data['hint_ru'],hint_uz=data['hint_uz']),
            block('starter','code','Редактор Python','Python muharriri',code=data['starter']),
            block('target','code','Один пример корректного решения. Сначала попробуйте самостоятельно.','To‘g‘ri yechimning bir misoli. Avval mustaqil sinang.',code=data['solution'],output=data['output'])]

CAR_BROKEN = '''class Car
    def __init__(brand, color):
        self.brand = brand
        color = color

my_car = Car("Chevrolet", "white")
print(my_car.color)'''
CAR_SOLUTION = '''class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

my_car = Car("Chevrolet", "white")
print(my_car.color)'''
TASKS[1].update(
    starter='',hint_ru='',hint_uz='',
    ru='Создай класс Phone: при создании принимает brand, model и battery; battery по умолчанию равен 100; атрибут is_on всегда равен False при создании. Его не передают в скобках. Задача 3.2, страницы 15–16 документа.',
    uz='Phone klassini yarating: yaratishda brand, model va battery oladi; battery standart qiymati 100; is_on yaratilganda doim False. Uni qavs ichida uzatmang. Hujjatning 15–16-betlaridagi 3.2-masala.',
    solution='''class Phone:
    def __init__(self, brand, model, battery=100):
        self.brand = brand
        self.model = model
        self.battery = battery
        self.is_on = False

p = Phone("Samsung", "A54")
print(p.brand, p.model)
print(p.battery)
print(p.is_on)
p2 = Phone("Xiaomi", "Redmi 13", 40)
print(p2.battery)''',output='Samsung A54\n100\nFalse\n40\n')
TASKS.append(dict(
    slug='oop-task-errors',title_ru='41 · Задача 3.3. Найди ошибки',title_uz='41 · 3.3-masala. Xatolarni toping',
    ru='В этом коде три ошибки. Найди и исправь их. Объясни, почему каждая из них — ошибка. Перепиши исправленный вариант в пустой редактор и запусти. Задача 3.3 со страницы 16 документа.',
    uz='Bu kodda uchta xato bor. Ularni topib tuzating. Har biri nega xato ekanini tushuntiring. Tuzatilgan variantni bo‘sh muharrirga yozib bajaring. Hujjatning 16-betidagi 3.3-masala.',
    hint_ru='',hint_uz='',starter='',source=CAR_BROKEN,solution=CAR_SOLUTION,output='white\n'))

PHONE_TEST = '''p = Phone("Samsung", "A54")
print(p.brand, p.model)      # Samsung A54
print(p.battery)            # 100
print(p.is_on)              # False

p2 = Phone("Xiaomi", "Redmi 13", 40)
print(p2.battery)           # 40'''
TASKS[0]['check'] = BOOK_TEST
TASKS[1]['check'] = PHONE_TEST
GROUP_SLUG='oop-lesson-41-tasks'

def grouped_task_blocks():
    result=[]
    for data in TASKS:
        key=data['slug'].removeprefix('oop-task-')
        instructions=block(key+'-instructions','theory',
            data['title_ru'].split(' · ',1)[1]+'\n\n'+data['ru'],
            data['title_uz'].split(' · ',1)[1]+'\n\n'+data['uz'],
            hint_ru=data['hint_ru'],hint_uz=data['hint_uz'])
        result.append(instructions)
        if data.get('source'):
            result.append(block(key+'-source','code','Код из задания','Masala kodi',code=data['source']))
        if data.get('check'):
            result.append(block(key+'-check','code','Проверь себя','O‘zingizni tekshiring',code=data['check']))
        result.append(block(key+'-starter','code','Ваш Python','Sizning Python',code=data['starter']))
    return result
