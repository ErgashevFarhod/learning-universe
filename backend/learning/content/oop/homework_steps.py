"""OOP 01–04 homework statements as numbered steps that name the code directly (owner, 2026-12-01, «первый вариант»).

Students could not implement from a dense paragraph. Checks, outputs and solutions stay unchanged.
Applied at the end of lesson0N_revision.py: HOMEWORK = apply(N, HOMEWORK).
"""


def steps(*items):
    return '\n\n'.join(items)


STEPS = {
 (1, 'movie'): (
  steps('Кинотеатр хранит фильмы. Нужен один класс — `Movie` (фильм).',
        '1. Создайте класс `Movie`. При создании он получает `title` (название), `year` (год) и `minutes` (длина в минутах). Сохраните их в `self.title`, `self.year` и `self.minutes`.',
        '2. В `__init__` вычислите ещё `self.hours` — целые часы: `minutes // 60` (например, 148 // 60 = 2).',
        '3. И `self.rest` — оставшиеся минуты: `minutes % 60` (148 % 60 = 28).',
        '4. Эти два атрибута не передают в скобках: Python считает их сам при создании объекта.'),
  steps('Kinoteatr filmlarni saqlaydi. Bitta klass kerak — `Movie` (film).',
        '1. `Movie` klassini yarating. Yaratilganda u `title` (nom), `year` (yil) va `minutes` (daqiqadagi uzunlik) ni oladi. Ularni `self.title`, `self.year` va `self.minutes` ga saqlang.',
        '2. `__init__` ichida yana `self.hours` ni hisoblang — butun soatlar: `minutes // 60` (masalan, 148 // 60 = 2).',
        '3. Va `self.rest` — qolgan daqiqalar: `minutes % 60` (148 % 60 = 28).',
        '4. Bu ikki atribut qavsda berilmaydi: obyekt yaratilganda Python ularni o‘zi hisoblaydi.'),
  'Помощь: `//` даёт целую часть деления, `%` — остаток.',
  'Yordam: `//` bo‘linmaning butun qismini, `%` — qoldiqni beradi.'),
 (1, 'card'): (
  steps('Банк выпускает карты. Нужен один класс — `Card` (карта).',
        '1. Создайте класс `Card`. При создании он получает `owner` (владелец), `number` (номер карты, строка) и `balance` (баланс). У `balance` значение по умолчанию `0`: `balance=0` в скобках `__init__`.',
        '2. Сохраните их в `self.owner`, `self.number` и `self.balance`.',
        '3. В `__init__` создайте `self.last4` — последние 4 цифры номера: срез строки `number[-4:]`.',
        '4. И `self.is_blocked = False`: новая карта всегда не заблокирована, в скобках это не передают.'),
  steps('Bank kartalar chiqaradi. Bitta klass kerak — `Card` (karta).',
        '1. `Card` klassini yarating. Yaratilganda u `owner` (egasi), `number` (karta raqami, satr) va `balance` (balans) ni oladi. `balance` ning standart qiymati `0`: `__init__` qavsida `balance=0`.',
        '2. Ularni `self.owner`, `self.number` va `self.balance` ga saqlang.',
        '3. `__init__` ichida `self.last4` ni yarating — raqamning oxirgi 4 ta raqami: satr kesimi `number[-4:]`.',
        '4. Va `self.is_blocked = False`: yangi karta doim bloklanmagan, bu qavsda berilmaydi.'),
  'Помощь: если при создании баланс не указан (`Card("Ali", "8600…")`), берётся `0` из `balance=0`.',
  'Yordam: yaratishda balans ko‘rsatilmasa (`Card("Ali", "8600…")`), `balance=0` dagi `0` olinadi.'),
 (2, 'elevator'): (
  steps('В доме 9 этажей. Нужен класс `Elevator` (лифт).',
        '1. Создайте класс `Elevator`. Сразу под строкой `class` напишите атрибут класса `max_floor = 9` — он общий для всех лифтов.',
        '2. В `__init__` (без параметров, кроме `self`) создайте `self.floor = 1`: каждый лифт начинает с 1-го этажа.',
        '3. Метод `up()`: если `self.floor` равен `Elevator.max_floor` → печатает `Top floor` и `return`; иначе `self.floor += 1`.',
        '4. Метод `down()`: если `self.floor` равен `1` → печатает `Ground floor` и `return`; иначе `self.floor -= 1`.',
        '5. Метод `go_to(floor)`: если `floor` меньше 1 или больше `Elevator.max_floor` → печатает `No such floor` и `return` (лифт остаётся на месте); иначе `self.floor = floor`.'),
  steps('Uyda 9 qavat bor. `Elevator` (lift) klassi kerak.',
        '1. `Elevator` klassini yarating. `class` qatorining darhol ostida klass atributi `max_floor = 9` ni yozing — u barcha liftlar uchun umumiy.',
        '2. `__init__` ichida (`self` dan boshqa parametrsiz) `self.floor = 1` ni yarating: har bir lift 1-qavatdan boshlaydi.',
        '3. `up()` metodi: `self.floor` `Elevator.max_floor` ga teng bo‘lsa → `Top floor` ni chiqaradi va `return`; aks holda `self.floor += 1`.',
        '4. `down()` metodi: `self.floor` `1` ga teng bo‘lsa → `Ground floor` ni chiqaradi va `return`; aks holda `self.floor -= 1`.',
        '5. `go_to(floor)` metodi: `floor` 1 dan kichik yoki `Elevator.max_floor` dan katta bo‘lsa → `No such floor` ni chiqaradi va `return` (lift joyida qoladi); aks holda `self.floor = floor`.'),
  'Помощь: `return` без значения сразу выходит из метода — строка ниже уже не выполнится.',
  'Yordam: qiymatsiz `return` metoddan darhol chiqadi — pastdagi qator bajarilmaydi.'),
 (2, 'account'): (
  steps('Нужен класс `Account` (банковский счёт).',
        '1. Создайте класс `Account`. Под строкой `class` напишите два атрибута класса: `bank = "Kapital"` и `count = 0`.',
        '2. `__init__(self, owner, balance=0)`: сохраните `self.owner` и `self.balance`. Затем увеличьте общий счётчик: `Account.count += 1`.',
        '3. `deposit(amount)` пополняет счёт: `self.balance += amount`.',
        '4. `withdraw(amount)` снимает деньги. Если `amount` больше `self.balance` → печатает `Not enough money` и `return`; иначе `self.balance -= amount`.',
        '5. `get_balance()` возвращает баланс: `return self.balance`.'),
  steps('`Account` (bank hisobi) klassi kerak.',
        '1. `Account` klassini yarating. `class` qatori ostida ikkita klass atributini yozing: `bank = "Kapital"` va `count = 0`.',
        '2. `__init__(self, owner, balance=0)`: `self.owner` va `self.balance` ni saqlang. Keyin umumiy hisoblagichni oshiring: `Account.count += 1`.',
        '3. `deposit(amount)` hisobni to‘ldiradi: `self.balance += amount`.',
        '4. `withdraw(amount)` pul yechadi. `amount` `self.balance` dan katta bo‘lsa → `Not enough money` ni chiqaradi va `return`; aks holda `self.balance -= amount`.',
        '5. `get_balance()` balansni qaytaradi: `return self.balance`.'),
  'Помощь: счётчик пишите через имя класса — `Account.count`, а не `self.count`, иначе он не будет общим.',
  'Yordam: hisoblagichni klass nomi orqali yozing — `self.count` emas, `Account.count`, aks holda u umumiy bo‘lmaydi.'),
 (3, 'phonebook'): (
  steps('Телефонная книга: два класса — `Contact` (контакт) и `PhoneBook` (книга).',
        '1. Создайте `Contact(name, phone)`: сохраните `self.name` и `self.phone`.',
        '2. Метод `__str__` у `Contact` возвращает `f"{self.name}: {self.phone}"`, например `Ali: +998901112233`.',
        '3. Создайте `PhoneBook`. В `__init__` создайте пустой список `self.contacts = []`.',
        '4. `add(contact)` добавляет контакт: `self.contacts.append(contact)`.',
        '5. `find(name)` проходит циклом `for contact in self.contacts`. Если `contact.name == name` → `return contact`. После цикла (никого не нашли) → `return None`.',
        '6. `show()` печатает все контакты с номерами: `for i, contact in enumerate(self.contacts, start=1)` и `print(f"{i}. {contact}")`.'),
  steps('Telefon kitobi: ikki klass — `Contact` (kontakt) va `PhoneBook` (kitob).',
        '1. `Contact(name, phone)` ni yarating: `self.name` va `self.phone` ni saqlang.',
        '2. `Contact` ning `__str__` metodi `f"{self.name}: {self.phone}"` ni qaytaradi, masalan `Ali: +998901112233`.',
        '3. `PhoneBook` ni yarating. `__init__` ichida bo‘sh ro‘yxat `self.contacts = []` yarating.',
        '4. `add(contact)` kontaktni qo‘shadi: `self.contacts.append(contact)`.',
        '5. `find(name)` `for contact in self.contacts` sikli bilan o‘tadi. `contact.name == name` bo‘lsa → `return contact`. Sikldan keyin (hech kim topilmadi) → `return None`.',
        '6. `show()` barcha kontaktlarni raqam bilan chiqaradi: `for i, contact in enumerate(self.contacts, start=1)` va `print(f"{i}. {contact}")`.'),
  'Помощь: `print(contact)` сам вызывает `__str__` — поэтому в `show()` достаточно подставить объект в f-строку.',
  'Yordam: `print(contact)` `__str__` ni o‘zi chaqiradi — shuning uchun `show()` da obyektni f-satrga qo‘yish yetarli.'),
 (3, 'order'): (
  steps('Заказ в кафе: два класса — `Dish` (блюдо) и `Order` (заказ).',
        '1. Создайте `Dish(name, price)`: сохраните `self.name` и `self.price`.',
        '2. `__str__` у `Dish` возвращает `f"{self.name} — {self.price} UZS"`, например `Plov — 35000 UZS`.',
        '3. Создайте `Order(table)`: сохраните `self.table` и создайте пустой список `self.items = []`.',
        '4. `add(dish, quantity=1)` добавляет в список кортеж из блюда и количества: `self.items.append((dish, quantity))`.',
        '5. `total()` считает сумму. Начните с `result = 0`, пройдите `for dish, quantity in self.items`, прибавляйте `dish.price * quantity`, в конце `return result`.',
        '6. В списке хранится сам объект блюда, а не его цена. Поэтому, если цена блюда изменится, `total()` посчитает уже новую цену.'),
  steps('Kafedagi buyurtma: ikki klass — `Dish` (taom) va `Order` (buyurtma).',
        '1. `Dish(name, price)` ni yarating: `self.name` va `self.price` ni saqlang.',
        '2. `Dish` ning `__str__` metodi `f"{self.name} — {self.price} UZS"` ni qaytaradi, masalan `Plov — 35000 UZS`.',
        '3. `Order(table)` ni yarating: `self.table` ni saqlang va bo‘sh ro‘yxat `self.items = []` yarating.',
        '4. `add(dish, quantity=1)` ro‘yxatga taom va miqdordan iborat kortejni qo‘shadi: `self.items.append((dish, quantity))`.',
        '5. `total()` summani hisoblaydi. `result = 0` dan boshlang, `for dish, quantity in self.items` bilan o‘ting, `dish.price * quantity` ni qo‘shing, oxirida `return result`.',
        '6. Ro‘yxatda narx emas, taom obyektining o‘zi saqlanadi. Shuning uchun taom narxi o‘zgarsa, `total()` yangi narxni hisoblaydi.'),
  'Помощь: двойные скобки в `append((dish, quantity))` — это один кортеж из двух значений.',
  'Yordam: `append((dish, quantity))` dagi qo‘sh qavslar — ikki qiymatdan iborat bitta kortej.'),
 (3, 'thermostat'): (
  steps('Нужен класс `Thermostat` (термостат) для комнаты.',
        '1. Создайте метод `set_temp(temp)`. Сначала проверка: если `temp` меньше 16 или больше 30 → `raise ValueError("Bad temperature")`.',
        '2. Если проверка прошла → `self.temp = temp`. При ошибке до этой строки дело не доходит, поэтому старая температура остаётся.',
        '3. `__init__(self, room, temp)`: сохраните `self.room`, а температуру задайте не напрямую, а через `self.set_temp(temp)` — так проверка работает и при создании.',
        '4. `__str__` возвращает `f"{self.room}: {self.temp} C"`, например `Kitchen: 22 C`.'),
  steps('Xona uchun `Thermostat` (termostat) klassi kerak.',
        '1. `set_temp(temp)` metodini yarating. Avval tekshiruv: `temp` 16 dan kichik yoki 30 dan katta bo‘lsa → `raise ValueError("Bad temperature")`.',
        '2. Tekshiruvdan o‘tsa → `self.temp = temp`. Xatoda bu qatorgacha yetib kelinmaydi, shuning uchun eski harorat qoladi.',
        '3. `__init__(self, room, temp)`: `self.room` ni saqlang, haroratni esa to‘g‘ridan-to‘g‘ri emas, `self.set_temp(temp)` orqali bering — shunda tekshiruv yaratishda ham ishlaydi.',
        '4. `__str__` `f"{self.room}: {self.temp} C"` ni qaytaradi, masalan `Kitchen: 22 C`.'),
  'Помощь: `raise` останавливает метод так же, как `return`, но сообщает об ошибке.',
  'Yordam: `raise` metodni `return` kabi to‘xtatadi, lekin xato haqida xabar beradi.'),
 (4, 'staff'): (
  steps('Сотрудники компании: родительский класс `Employee` и два дочерних — `Manager` и `Developer`.',
        '1. Создайте `Employee(name, salary)`: сохраните `self.name` и `self.salary`.',
        '2. У `Employee` метод `bonus()` возвращает `0`, а `info()` возвращает `f"{self.name}: {self.salary}"`.',
        '3. Создайте `Manager(Employee)`. Его `__init__(self, name, salary, team_size)` сначала вызывает `super().__init__(name, salary)`, потом сохраняет `self.team_size`.',
        '4. У `Manager` переопределите `bonus()`: `return self.salary * 20 // 100` (20% зарплаты).',
        '5. У `Manager` переопределите `info()`: `return super().info() + f", team: {self.team_size}"`.',
        '6. Создайте `Developer(Employee)`: переопределите только `bonus()`, который возвращает `1000000`.',
        '7. В «Проверь себя» цикл проходит по списку сотрудников и складывает `person.salary + person.bonus()` в `total`.'),
  steps('Kompaniya xodimlari: ota klass `Employee` va ikkita bola klass — `Manager` va `Developer`.',
        '1. `Employee(name, salary)` ni yarating: `self.name` va `self.salary` ni saqlang.',
        '2. `Employee` da `bonus()` metodi `0` ni, `info()` esa `f"{self.name}: {self.salary}"` ni qaytaradi.',
        '3. `Manager(Employee)` ni yarating. Uning `__init__(self, name, salary, team_size)` avval `super().__init__(name, salary)` ni chaqiradi, keyin `self.team_size` ni saqlaydi.',
        '4. `Manager` da `bonus()` ni qayta yozing: `return self.salary * 20 // 100` (maoshning 20%).',
        '5. `Manager` da `info()` ni qayta yozing: `return super().info() + f", team: {self.team_size}"`.',
        '6. `Developer(Employee)` ni yarating: faqat `1000000` qaytaradigan `bonus()` ni qayta yozing.',
        '7. «O‘zingizni tekshiring» da sikl xodimlar ro‘yxatidan o‘tadi va `person.salary + person.bonus()` ni `total` ga qo‘shadi.'),
  'Помощь: `super().info()` берёт готовый текст родителя — не нужно писать `name` и `salary` второй раз.',
  'Yordam: `super().info()` ota klassning tayyor matnini oladi — `name` va `salary` ni ikkinchi marta yozish shart emas.'),
 (4, 'notify'): (
  steps('Уведомления: родительский класс `Notification` и два дочерних — `SMS` и `Email`.',
        '1. Создайте `Notification(text)`: сохраните `self.text`.',
        '2. У `Notification` метод `send()` возвращает `f"Message: {self.text}"`.',
        '3. Создайте `SMS(Notification)`: переопределите только `send()`, который возвращает `f"SMS: {self.text}"`. `__init__` писать не нужно — он берётся от родителя.',
        '4. Создайте `Email(Notification)`. Его `__init__(self, text, address)` вызывает `super().__init__(text)` и сохраняет `self.address`.',
        '5. У `Email` метод `send()` возвращает `f"Email to {self.address}: {self.text}"`.',
        '6. В «Проверь себя» один цикл вызывает `send()` у каждого уведомления — каждый класс отвечает по-своему.'),
  steps('Bildirishnomalar: ota klass `Notification` va ikkita bola klass — `SMS` va `Email`.',
        '1. `Notification(text)` ni yarating: `self.text` ni saqlang.',
        '2. `Notification` da `send()` metodi `f"Message: {self.text}"` ni qaytaradi.',
        '3. `SMS(Notification)` ni yarating: faqat `f"SMS: {self.text}"` qaytaradigan `send()` ni qayta yozing. `__init__` yozish shart emas — u ota klassdan olinadi.',
        '4. `Email(Notification)` ni yarating. Uning `__init__(self, text, address)` `super().__init__(text)` ni chaqiradi va `self.address` ni saqlaydi.',
        '5. `Email` da `send()` metodi `f"Email to {self.address}: {self.text}"` ni qaytaradi.',
        '6. «O‘zingizni tekshiring» da bitta sikl har bir bildirishnomaning `send()` ini chaqiradi — har bir klass o‘zicha javob beradi.'),
  'Помощь: дочерний класс без своего `__init__` использует `__init__` родителя.',
  'Yordam: o‘z `__init__` i bo‘lmagan bola klass ota klassning `__init__` idan foydalanadi.'),
}


def apply(lesson, tasks):
    result = []
    for t in tasks:
        change = STEPS.get((lesson, t['key']))
        if change:
            t = {**t, 'ru': change[0], 'uz': change[1], 'hint': (change[2], change[3])}
        result.append(t)
    return result
