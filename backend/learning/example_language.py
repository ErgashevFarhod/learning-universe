"""Approved shared example vocabulary. Prose/UI translations are not translated here."""
import re

WORDS = {
 'Salom, мир!':'Hello, 🌍!', 'Salom, Python!':'Hello, Python!',
 'Siz o‘smirsiz':'Too young', 'Siz o\'smirsiz':'Too young',
 'Sog‘ bo‘ling':'Bye', "Sog\' bo\'ling":'Bye',
 'Xush kelibsiz':'Hello', 'Marhamat':'You are welcome', 'Rahmat':'Thanks', 'rahmat':'thanks',
 'Цена должна быть больше нуля':'Price must be positive',
 'Количество должно быть не меньше 1':'Count must be at least 1',
 'Не хватает заряда':'Low battery', 'Неверная цена':'Bad price',
 'Неверное количество':'Bad count', 'Неверная оценка':'Bad score',
 'Корзина пуста':'Cart is empty', 'Другая школа':'New School',
 'Мастер и Маргарита':'First Book','Война и мир':'Big Book',
 'Доброе утро':'Good morning', 'Для учёбы':'Study',
 'Ансамбль А':'Band A','Оркестр В':'Band C','Группа Б':'Band B',
 'Булгаков':'Tom','Гоголь':'Sam','Толстой':'Ben',
 'Мадина':'Madina','Тимур':'Timur','Каримова':'Karimova',
 'Шарик':'Spot','Бобик':'Bob','Бурёнка':'Daisy','Мурка':'Mia','Немо':'Nemo','Рекс':'Rex',
 'Шинель':'Small Book','Нос':'Short Book','Курс Python':'Python Course',
 'Книга':'Book','Ручка':'Pen','Товар':'Item','Курс':'Course',
 'Животное':'Animal','овчарка':'shepherd','Али':'Ali','Азиз':'Aziz',
 'Красные':'Red','Синие':'Blue','белый':'white','чёрный':'black',
 'ПРИВЕТ':'PLANET', 'Тишина':'Quiet','Утро':'Morning','Дождь':'Rain',
 'Учёба':'Study','Спорт':'Sport','Пустой':'Empty','привет':'planet',
 'Гав!':'Woof!', 'Мяу!':'Meow!', 'Му!':'Moo!',
 'son':'number', 'sharik':'spot', '10-А':'10-A','10-Б':'10-B',
 ' спит в будке':' sleeps in a dog house', ' спит':' sleeps',
 ' порода:':' breed:', ': собака':': dog', 'Имя:':'Name:',
 'Читаю:':'Read:', 'Плейлист «':'Playlist: ', 'Всего:':'Total:',
 'Итого:':'Total:', 'доставка:':'delivery:', ' звонок ':' call ',
 'Заряд:':'Battery:', ' заряжен':' charged', 'площадь':'area',
 'Программирование':'Programming','Moliyaviy hisobot':'Report',
 'Ko‘rsatkich':'Item','Kvartallar':'Quarters','Jami':'Total',
 'Daromad':'Income','Xarajatlar':'Costs',
 'Сохраните три атрибута / Uchta atributni saqlang':'Save three attributes',
 'Создайте две книги и выведите данные / Ikki kitob yarating va ma’lumot chiqaring':'Create two books and print their data',
 'Сохраните данные и увеличьте счётчик / Ma’lumotni saqlab, hisoblagichni oshiring':'Save the data and increase the count',
 'повторный подсчёт ничего не меняет':'the next total is the same',
}

def english_example(text):
    for old,new in sorted(WORDS.items(),key=lambda pair:len(pair[0]),reverse=True):
        text=re.sub(r'\b'+re.escape(old)+r'\b',lambda _:new,text) if old in ('son','sharik') else text.replace(old,new)
    text=re.sub(r'(?<=\s)сум\b','UZS',text)
    text=re.sub(r'(?<=\s)стр\.', 'pages', text)
    text=re.sub(r'(?<=\s)мин\.', 'min', text)
    text=re.sub(r'(?<=\s)мин\b', 'min', text)
    return text.replace('»:', ':')


def english_explanation(text):
    text=re.sub(r'\bsharik\b','spot',text)
    # Only quoted sample values and distinctive references change, not RU/UZ prose.
    text=re.sub(r'(["«])([^"«»\n]+)(["»])',lambda m:m[1]+english_example(m[2])+m[3],text)
    for word in ('Xush kelibsiz','Marhamat','Sog‘ bo‘ling','Siz o‘smirsiz','Rahmat','rahmat','Ko‘rsatkich','Kvartallar','Jami','Salom, мир!'):
        text=text.replace(word,WORDS[word])
    return text


EXECUTABLE_FIELDS = {'code','initial_code','starter','source','solution','check','output','expected_output','stdin','sample_input'}
PROSE_FIELDS = {'prompt_ru','prompt_uz','text_ru','text_uz','hint_ru','hint_uz'}

def english_config(value, example=False):
    if isinstance(value,str):
        return english_example(value) if example else value
    if isinstance(value,list):
        return [english_config(item,example) for item in value]
    if isinstance(value,dict):
        return {key:(english_explanation(item) if key in PROSE_FIELDS and isinstance(item,str)
                     else english_example(item) if key=='name' and isinstance(item,str)
                     else english_config(item,example or key in EXECUTABLE_FIELDS or key=='fields'))
                for key,item in value.items()}
    return value
