"""PDF pp.20–21,25–26. Author solutions are test fixtures, never API content."""
from .common import block
GROUP_SLUG = 'oop-lesson-42-tasks'
CAR_CHECK = '''c1 = Car("Chevrolet", "white")
c2 = Car("BYD", "black")
print(c1.brand, c1.wheels)     # Chevrolet 4
print(c2.brand, c2.wheels)     # BYD 4
print(Car.count)              # 2'''
TEAM_SOURCE = '''class Team:
    members = []

    def __init__(self, name):
        self.name = name

    def add(self, person):
        self.members.append(person)

red = Team("Red")
blue = Team("Blue")
red.add("Ali")
print(blue.members)'''
TEAM_CHECK = '''red = Team("Red")
blue = Team("Blue")
red.add("Ali")
print(red.members)     # ['Ali']
print(blue.members)    # []'''
COUNTER_CHECK = '''c = Counter()
c.increment()
c.increment()
c.increment()
print(c.get())       # 3
c.decrement()
print(c.get())       # 2
c.reset()
c.decrement()
print(c.get())       # 0'''
STUDENT_CHECK = '''s = Student("Madina")
print(s.average())     # 0
print(s.best())        # None
s.add_grade(5)
s.add_grade(4)
s.add_grade(9)         # Bad score
s.add_grade(3)
print(s.grades)        # [5, 4, 3]
print(s.average())     # 4.0
print(s.best())        # 5'''
TASKS = [
 dict(key='car', ru='4.1. Машины', uz='4.1. Mashinalar',
 text_ru='Создайте класс Car. Атрибут класса wheels равен 4, count начинается с 0 и считает созданные машины. При создании машина принимает brand и color, сохраняет их как собственные атрибуты. В __init__ увеличьте общий счётчик.\n\nСоздайте две машины с помощью кода проверки ниже. У обеих должно быть четыре колеса; Car.count должен стать равен 2. Страница 20 документа.',
 text_uz='Car klassini yarating. Klass atributi wheels 4ga teng, count 0dan boshlanib yaratilgan mashinalarni sanaydi. Mashina yaratilishda brand va color oladi, ularni shaxsiy atribut sifatida saqlaydi. __init__da umumiy hisoblagichni oshiring.\n\nPastdagi tekshiruv bilan ikkita mashina yarating. Ikkalasida to‘rttadan g‘ildirak, Car.count esa 2 bo‘lsin. Hujjatning 20-beti.',
 hint_ru='Структура: class Car → общие wheels и count → __init__(self, brand, color). Общий счётчик изменяйте через Car.count; данные машины сохраняйте через self.',
 hint_uz='Tuzilma: class Car → umumiy wheels va count → __init__(self, brand, color). Umumiy hisoblagichni Car.count orqali o‘zgartiring, mashina ma’lumotini self orqali saqlang.',
 starter='''class Car:
    wheels = 4
    count = 0

    def __init__(self, brand, color):
        # Save the data and increase the count
        pass''',check=CAR_CHECK,
 solution='''class Car:
    wheels = 4
    count = 0

    def __init__(self, brand, color):
        self.brand = brand
        self.color = color
        Car.count += 1''',output='Chevrolet 4\nBYD 4\n2\n'),
 dict(key='team',ru='4.2. Найди ошибку: команды',uz='4.2. Xatoni toping: jamoalar',
 text_ru='Запустите исходный код и объясните, почему у второй команды появился «Ali». Исправьте Team так, чтобы у каждой команды был свой список members.\n\nМетод add(person) должен добавлять участника только в текущую команду. После исправления red.members содержит «Ali», а blue.members остаётся пустым списком. Напишите исправленный класс в пустом редакторе. Страницы 20–21 документа.',
 text_uz='Asl kodni bajarib, nega ikkinchi jamoada «Ali» paydo bo‘lganini tushuntiring. Har jamoaning o‘z members ro‘yxati bo‘ladigan qilib Teamni tuzating.\n\nadd(person) metodida ishtirokchi faqat joriy jamoaga qo‘shilsin. Tuzatilgach red.membersda «Ali» bo‘lsin, blue.members bo‘sh qolsin. Tuzatilgan klassni bo‘sh muharrirga yozing. Hujjatning 20–21-betlari.',
 source=TEAM_SOURCE,check=TEAM_CHECK,
 solution='''class Team:
    def __init__(self, name):
        self.name = name
        self.members = []

    def add(self, person):
        self.members.append(person)''',output="['Ali']\n[]\n"),
 dict(key='counter',ru='5.1. Счётчик',uz='5.1. Hisoblagich',
 text_ru='Создайте класс Counter. При создании собственное значение value равно 0.\n\nincrement() увеличивает его на 1. decrement() уменьшает на 1, но не ниже нуля. reset() возвращает значение к 0. get() возвращает текущее число через return.\n\nМетоды вызываются у объекта: c.increment(), c.get(). Это личный счётчик, а не атрибут класса, общий для всех Counter. Проверьте последовательность ниже. Страница 25 документа.',
 text_uz='Counter klassini yarating. Yaratilganda uning shaxsiy value qiymati 0 bo‘lsin.\n\nincrement() uni 1ga oshiradi. decrement() 1ga kamaytiradi, ammo noldan pastga tushirmaydi. reset() 0ga qaytaradi. get() joriy sonni return bilan qaytaradi.\n\nMetodlar obyekt orqali chaqiriladi: c.increment(), c.get(). Bu barcha Counter uchun umumiy klass atributi emas, shaxsiy hisoblagich. Pastdagi ketma-ketlikni tekshiring. Hujjatning 25-beti.',
 check=COUNTER_CHECK,solution='''class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

    def decrement(self):
        if self.value > 0:
            self.value -= 1

    def reset(self):
        self.value = 0

    def get(self):
        return self.value''',output='3\n2\n0\n'),
 dict(key='student',ru='5.2. Оценки студента',uz='5.2. Talabaning baholari',
 text_ru='Создайте класс Student. При создании принимает name; у каждого студента свой пустой список grades.\n\nadd_grade(grade) добавляет оценку от 1 до 5 включительно. Если она вне диапазона, метод печатает «Bad score» и ничего не добавляет.\n\naverage() возвращает средний балл; если список пуст, возвращает 0. best() возвращает лучшую оценку; если список пуст, возвращает None.\n\nИспользуйте return в вычисляющих методах, вывод делайте кодом проверки. Для этого задания передавайте целочисленные оценки, дополнительную проверку типов не требуется добавлять. Страница 26 документа.',
 text_uz='Student klassini yarating. Yaratishda name oladi; har talabaning shaxsiy bo‘sh grades ro‘yxati bo‘lsin.\n\nadd_grade(grade) 1dan 5gacha, chegaralari bilan birga, baho qo‘shadi. Baho oraliqdan tashqarida bo‘lsa «Bad score» chiqarib, hech narsa qo‘shmaydi.\n\naverage() o‘rtacha bahoni, ro‘yxat bo‘sh bo‘lsa 0ni qaytaradi. best() eng yuqori bahoni, ro‘yxat bo‘sh bo‘lsa Noneni qaytaradi.\n\nHisoblovchi metodlarda return ishlating, natijani tekshiruv kodi chiqarsin. Bu masalaga butun baholar uzating, qo‘shimcha tur tekshiruvi shart emas. Hujjatning 26-beti.',
 check=STUDENT_CHECK,solution='''class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if not 1 <= grade <= 5:
            print("Bad score")
            return
        self.grades.append(grade)

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def best(self):
        if not self.grades:
            return None
        return max(self.grades)''',output='0\nNone\nBad score\n[5, 4, 3]\n4.0\n5\n'),
]

def grouped_task_blocks():
    blocks=[]
    for task in TASKS:
        key=task['key']
        blocks.append(block(key+'-instructions','theory',task['ru']+'\n\n'+task['text_ru'],task['uz']+'\n\n'+task['text_uz'],hint_ru=task.get('hint_ru',''),hint_uz=task.get('hint_uz','')))
        if task.get('source'):
            blocks.append(block(key+'-source','code','Код из задания','Masala kodi',code=task['source']))
        blocks.append(block(key+'-check','code','Проверь себя','O‘zingizni tekshiring',code=task['check']))
        blocks.append(block(key+'-starter','code','Ваш Python','Sizning Python',code=task.get('starter','')))
    return blocks
