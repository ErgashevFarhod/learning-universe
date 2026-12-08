"""Scoped CSS reference: five audited slide sources, plus labelled course supplements.
Evol supplies the explanation / HTML / CSS / result pattern; entries fit lessons 7–16.
"""
SLUG = 'css-reference'
ENTRIES = []
CARD = '<article class="card"><h2>Learning Universe</h2><p>HTML · CSS · Python</p><a href="#course">Start</a></article>'
CARDS = '<div class="cards"><div class="card">HTML</div><div class="card">CSS</div><div class="card">Python</div></div>'
BASE = '.cards { min-height: 220px; padding: 12px; border: 2px dashed #7960a8; }\n.card { padding: 16px; background: #ede4ff; color: #30243d; border: 1px solid #7960a8; }\n'

def entry(key, title, ru, uz, css, note_ru, note_uz, html=CARD, topics=()):
    ENTRIES.append(dict(key=key, title=title, ru=ru, uz=uz, css=css, html=html,
                        note_ru=note_ru, note_uz=note_uz, topics=list(topics)))

entry('basics-rule','selector { property: value; }',
 'CSS-правило выбирает элементы и задаёт их оформление. Каждая декларация — свойство и значение.',
 'CSS qoidasi elementlarni tanlab, ularning ko‘rinishini belgilaydi. Har bir deklaratsiya xossa va qiymatdan iborat.',
 '.card { color: #4a2670; background-color: #eee4ff; padding: 16px; }',
 'Двоеточие отделяет свойство от значения; точка с запятой — декларации. Правило размещайте в styles.css или style в head.',
 'Ikki nuqta xossani qiymatdan, nuqtali vergul deklaratsiyalarni ajratadi. Qoidani styles.css yoki headdagi style ichiga yozing.')
entry('basics-selectors','tag · .class · #id · [attribute]',
 'Селектор тега выбирает все такие элементы, класс — группу, id — один уникальный элемент.',
 'Teg selektori shu turdagi elementlarni, klass guruhni, id bitta noyob elementni tanlaydi.',
 'p { color: #444; }\n.note { background: #fff1bd; }\n#intro { border-left: 4px solid #9b6400; padding: 12px; }\ninput[type="email"] { border: 2px solid #654296; }',
 'Класс начинается с точки, id — с решётки. Для повторяемых карточек используйте class, а не одинаковые id.',
 'Klass nuqta, id panjara bilan boshlanadi. Takroriy kartalar uchun bir xil id emas, class ishlating.',
 '<p id="intro" class="note">Introduction</p><p>Another paragraph</p><input type="email" placeholder="Email">')
entry('basics-cascade','cascade · specificity',
 'При одинаковой важности сначала сравнивается специфичность; при равенстве побеждает более позднее правило.',
 'Muhimligi bir xil bo‘lsa, avval spetsifiklik solishtiriladi; u ham teng bo‘lsa, keyingi qoida yutadi.',
 'p { color: #333; }\n.note { color: #8b3000; }\n.note { color: #47327a; }',
 'Это краткая модель обычных авторских правил без каскадных слоёв и !important. В примере обе .note равны по специфичности.',
 'Bu qatlamlar va !importantsiz oddiy muallif qoidalarining qisqa modeli. Namunadagi ikkala .note spetsifikligi teng.', '<p class="note">Which color wins?</p>')
entry('color-color','color', 'Задаёт цвет текста; обычно наследуется дочерними элементами.', 'Matn rangini belgilaydi; odatda ichki elementlarga meros bo‘ladi.',
 '.card { color: #55317c; }', 'Значения: имя цвета, #RRGGBB, rgb(), hsl(). Проверяйте читаемость текста на выбранном фоне.',
 'Qiymatlar: rang nomi, #RRGGBB, rgb(), hsl(). Tanlangan fonda matn o‘qilishini tekshiring.')
entry('color-background','background-color','Задаёт цвет фона элемента.','Element fonining rangini belgilaydi.',
 '.card { background-color: #eee4ff; padding: 20px; }', 'transparent — прозрачный фон; цвет фона не наследуется как color.',
 'transparent — shaffof fon; fon rangi color kabi meros bo‘lmaydi.')
entry('color-image','background-image · repeat · position · size',
 'Фоновое изображение или градиент дополняет фон. repeat, position и size управляют повторением, положением и размером.',
 'Fon rasmi yoki gradient fonni to‘ldiradi. repeat, position va size takrorlash, joylashuv va o‘lchamni boshqaradi.',
 '.card { min-height: 160px; padding: 20px; background-image: linear-gradient(135deg, #eee4ff, #ffd1b5); background-repeat: no-repeat; background-position: center; background-size: cover; }',
 'cover заполняет область и может обрезать картинку; contain сохраняет её целиком. Здесь градиент работает без внешнего файла.',
 'cover hududni to‘ldirib rasmni qirqishi mumkin; contain rasmni to‘liq saqlaydi. Bu yerda gradient tashqi faylsiz ishlaydi.')
entry('color-opacity','opacity','Прозрачность всего элемента вместе с текстом и потомками.','Elementning matn va ichki elementlari bilan birga shaffofligi.',
 '.card { opacity: 0.6; background: #654296; color: white; padding: 20px; }',
 '0 — невидим, 1 — непрозрачен. Для прозрачности только фона задайте альфа-канал цвета, а не opacity родителя.',
 '0 — ko‘rinmas, 1 — shaffof emas. Faqat fonni shaffof qilish uchun ota element opacitysi emas, rangning alfa kanalini ishlating.')
entry('text-family','font-family','Задаёт очередь шрифтов для текста.','Matn uchun shriftlar navbatini belgilaydi.',
 '.card { font-family: Georgia, "Times New Roman", serif; }',
 'Браузер берёт первый доступный шрифт. В конце укажите семейство serif, sans-serif или monospace.',
 'Brauzer mavjud birinchi shriftni oladi. Oxirida serif, sans-serif yoki monospace oilasini yozing.')
entry('text-size','font-size','Размер шрифта элемента.','Element shriftining o‘lchami.',
 '.card { font-size: 1rem; }\n.card h2 { font-size: 1.75rem; }',
 'rem зависит от корневого шрифта, em — от контекста шрифта элемента. Значение normal для font-size недопустимо.',
 'rem ildiz shriftiga, em elementning shrift kontekstiga bog‘liq. font-size uchun normal qiymati noto‘g‘ri.')
entry('text-weight','font-weight · font-style','Управляют насыщенностью и наклоном текста.','Matnning qalinligi va qiyaligini boshqaradi.',
 '.card h2 { font-weight: 700; }\n.card p { font-style: italic; }',
 'normal обычно 400, bold — 700. Семантическое выделение в HTML задают strong и em.',
 'normal odatda 400, bold — 700. HTMLda maʼnoviy ajratish uchun strong va em ishlatiladi.')
entry('text-line','line-height','Высота строки влияет на расстояние между строками.','Satr balandligi satrlar orasidagi masofaga taʼsir qiladi.',
 '.card { max-width: 280px; font-size: 18px; line-height: 1.6; }',
 'Безразмерное 1.6 умножается на размер шрифта. Слишком маленькая высота может наложить строки друг на друга.',
 'Birliksiz 1.6 shrift o‘lchamiga ko‘paytiriladi. Juda kichik balandlik satrlarni ustma-ust qo‘yishi mumkin.',
 '<p class="card">HTML gives the page structure. CSS makes that structure readable on a small screen and a large screen.</p>')
entry('text-align','text-align','Выравнивание строчного содержимого внутри блока.','Blok ichidagi satr mazmunini tekislaydi.',
 '.card { text-align: center; padding: 20px; }',
 'left, right, center, justify. Это свойство не центрирует сам блок; для блока используйте margin или layout.',
 'left, right, center, justify. Bu xossa blokning o‘zini markazlamaydi; blok uchun margin yoki layout ishlating.')
entry('text-decoration','text-decoration','Линия у текста: подчёркнуть, зачеркнуть или убрать.','Matn chizig‘i: tagiga chizish, ustidan chizish yoki olib tashlash.',
 '.card a { text-decoration: none; }\n.old { text-decoration: line-through; }',
 'Чаще всего нужен text-decoration: none — убрать подчёркивание у ссылок меню.',
 'Ko‘pincha text-decoration: none kerak — menyu havolalari tagidagi chiziqni olib tashlash uchun.')
entry('text-spacing','letter-spacing · word-spacing','Интервалы между символами и словами.','Harflar va so‘zlar orasidagi masofa.',
 '.card h2 { letter-spacing: 0.06em; }\n.card p { word-spacing: 0.2em; }',
 'Значения normal или длина. Большие и отрицательные значения могут ухудшить читаемость.',
 'normal yoki uzunlik qiymati. Katta va manfiy qiymatlar o‘qishni qiyinlashtirishi mumkin.')
entry('box-width','width · max-width','Ширина и её верхний предел.','Kenglik va uning yuqori chegarasi.',
 '.card { width: 100%; max-width: 360px; box-sizing: border-box; padding: 20px; background: #eee4ff; }',
 'Комбинация width:100% и max-width сохраняет карточку внутри узкого контейнера. Не задавайте большой фиксированный min-width.',
 'width:100% va max-width kartani tor konteyner ichida saqlaydi. Katta qatʼiy min-width bermang.')
entry('box-height','height · min-height','Высота и её нижний предел.','Balandlik va uning quyi chegarasi.',
 '.card { min-height: 140px; padding: 16px; background: #eee4ff; }',
 'min-height оставляет место, но позволяет расти с текстом. height в процентах обычно требует определённой высоты родителя.',
 'min-height joy qoldiradi, lekin matn bilan o‘sishga ruxsat beradi. Foizli height odatda ota elementning aniq balandligini talab qiladi.')
entry('box-padding','padding','Внутреннее расстояние от содержимого до границы.','Mazmundan chegaragacha bo‘lgan ichki masofa.',
 '.card { padding: 24px 12px; border: 2px solid #654296; }',
 '1 значение — все стороны; 2 — вертикаль/горизонталь; 4 — сверху, справа, снизу, слева. Отрицательный padding недопустим.',
 '1 qiymat — barcha tomonlar; 2 — vertikal/gorizontal; 4 — yuqori, o‘ng, past, chap. Manfiy padding mumkin emas.')
entry('box-margin','margin','Внешнее расстояние между блоками.','Bloklar orasidagi tashqi masofa.',
 '.card { max-width: 300px; margin: 20px auto; padding: 16px; background: #eee4ff; }',
 'auto по горизонтали центрирует блок с ограниченной шириной. Вертикальные margin соседних обычных блоков могут схлопываться.',
 'Gorizontal auto kengligi cheklangan blokni markazlaydi. Oddiy qo‘shni bloklarning vertikal marginlari qo‘shilib ketishi mumkin.')
entry('box-sizing','box-sizing','Определяет, что включает width и height.','width va height nimalarni o‘z ichiga olishini belgilaydi.',
 '.card { box-sizing: border-box; width: 240px; max-width: 100%; padding: 20px; border: 4px solid #654296; }',
 'border-box включает padding и border в заданную ширину. content-box добавляет их сверх width. Margin не входит ни в один вариант.',
 'border-box belgilangan kenglikka padding va borderni kiritadi. content-box ularni widthga qo‘shadi. Margin ikkala holatda ham tashqarida.')
entry('box-border','border · border-collapse','Граница элемента; объединение границ ячеек таблицы.','Element chegarasi; jadval kataklari chegaralarini birlashtirish.',
 'table { border-collapse: collapse; }\nth, td { border: 1px solid #654296; padding: 10px; }',
 'border: ширина стиль цвет. Для новых таблиц используйте CSS, а не устаревший HTML-атрибут border.',
 'border: kenglik uslub rang. Yangi jadvallarda eskirgan HTML border atributi o‘rniga CSS ishlating.',
 '<table><caption>Courses</caption><tr><th>Course</th><th>Hours</th></tr><tr><td>HTML</td><td>12</td></tr></table>')
entry('box-radius','border-radius','Скругляет углы границы и фона.','Chegara va fon burchaklarini yumaloqlaydi.',
 '.card { padding: 20px; border: 2px solid #654296; border-radius: 20px 4px; background: #eee4ff; }',
 'Длина или проценты. 50% превращает квадрат в круг, но не делает любой прямоугольник кругом.',
 'Uzunlik yoki foiz. 50% kvadratni doiraga aylantiradi, lekin har qanday to‘rtburchakni emas.')
entry('box-shadow','box-shadow','Добавляет внешнюю или внутреннюю тень.','Tashqi yoki ichki soya qo‘shadi.',
 '.card { margin: 20px; padding: 20px; background: #eee4ff; box-shadow: 4px 6px 12px #30243d40; }',
 'Первые два числа — сдвиг по X и Y, третье — размытие. Тень не резервирует место в потоке.',
 'Birinchi ikki son X va Y siljishi, uchinchisi xiralik. Soya oqimda joy ajratmaydi.')
entry('layout-display','display: block · inline · inline-block · none',
 'Определяет участие элемента в раскладке. none убирает его и занимаемое место.',
 'Elementning joylashuvdagi ishtirokini belgilaydi. none elementni egallagan joyi bilan olib tashlaydi.',
 '.card a { display: inline-block; padding: 12px; background: #eee4ff; }',
 'У inline обычные width/height не работают как у блока. display:none скрывает содержимое и от большинства вспомогательных технологий.',
 'Inlineda oddiy width/height blokdagidek ishlamaydi. display:none mazmunni ko‘pchilik yordamchi texnologiyalardan ham yashiradi.')
entry('layout-overflow','overflow','Что делать с содержимым, выходящим за размеры блока.','Blok o‘lchamidan tashqariga chiqqan mazmun bilan nima qilishni belgilaydi.',
 '.card { max-width: 240px; max-height: 100px; overflow: auto; border: 2px solid #654296; padding: 12px; }',
 'visible показывает за пределами; hidden обрезает; auto добавляет прокрутку при необходимости. Не обрезайте важный текст.',
 'visible tashqarida ko‘rsatadi; hidden qirqadi; auto zarur bo‘lsa aylantirishni qo‘shadi. Muhim matnni qirqmang.',
 '<div class="card"><h2>Course notes</h2><p>HTML structures the page.</p><p>CSS controls presentation.</p><p>Test every screen size.</p></div>')
entry('layout-position','position · top · right · bottom · left',
 'Способ позиционирования; смещения уточняют положение позиционированного элемента.',
 'Joylashtirish usuli; siljishlar joylashtirilgan elementning o‘rnini aniqlashtiradi.',
 '.card { position: relative; min-height: 180px; padding: 20px; background: #eee4ff; }\n.badge { position: absolute; top: 8px; right: 8px; background: #654296; color: white; padding: 4px; }',
 'absolute выходит из потока и привязывается к содержащему блоку; здесь его задаёт relative-родитель. fixed обычно привязан к viewport.',
 'absolute oqimdan chiqib, o‘zini tutuvchi blokka bog‘lanadi; bu yerda uni relative ota belgilaydi. fixed odatda viewportga bog‘lanadi.',
 '<article class="card"><span class="badge">NEW</span><h2>HTML</h2><p>Lesson 1</p></article>')
entry('layout-z-index','z-index','Управляет порядком наложения внутри контекста наложения.','Ustma-ust joylashuv kontekstida qatlamlar tartibini boshqaradi.',
 '.card { position: relative; background: #eee4ff; padding: 20px; min-height: 100px; }\n.badge { position: absolute; z-index: 2; top: 10px; left: 10px; padding: 8px; background: #654296; color: white; }',
 'Большое число не выводит элемент из контекста родителя. У flex/grid-элементов z-index может работать без position.',
 'Katta son elementni ota kontekstidan chiqarmaydi. Flex/grid elementlarida z-index positionsiz ham ishlashi mumkin.',
 '<article class="card"><h2>Course</h2><span class="badge">Overlay</span></article>')
entry('layout-float','float · clear','Обтекание небольшого элемента текстом; не основная система раскладки страницы.','Kichik element atrofidan matn oqimi; sahifa joylashuvining asosiy tizimi emas.',
 '.card { float: left; width: 80px; padding: 12px; margin: 0 12px 8px 0; background: #eee4ff; }\n.end { clear: both; }',
 'Для колонок используйте Flexbox или Grid. clear переносит следующий блок ниже плавающих элементов указанной стороны.',
 'Ustunlar uchun Flexbox yoki Grid ishlating. clear keyingi blokni ko‘rsatilgan tomondagi suzuvchi elementlardan pastga tushiradi.',
 '<div class="card">HTML</div><p>Text flows beside the small card. Add more text and observe the wrapping.</p><p class="end">Next section</p>')
entry('flex-display','display: flex','Создаёт flex-контейнер; его прямые дети становятся flex-элементами.','Flex konteyner yaratadi; uning bevosita bolalari flex element bo‘ladi.',
 BASE+'.cards { display: flex; gap: 12px; flex-wrap: wrap; }',
 'Свойство ставят родителю. Вложенные потомки не становятся flex-элементами этого контейнера.',
 'Xossa ota elementga beriladi. Ichkaridagi barcha avlodlar bu konteynerning flex elementi bo‘lavermaydi.', CARDS)
entry('flex-direction','flex-direction','Задаёт направление главной оси: строка или колонка.','Asosiy o‘q yo‘nalishini belgilaydi: satr yoki ustun.',
 BASE+'.cards { display: flex; flex-direction: column; gap: 12px; }',
 'row — вдоль строки, column — сверху вниз при обычном writing-mode. Reverse меняет визуальный порядок, а не порядок чтения DOM.',
 'row — satr bo‘ylab, column odatiy writing-modeda yuqoridan pastga. Reverse ko‘rinish tartibini o‘zgartiradi, DOM o‘qish tartibini emas.', CARDS)
entry('flex-justify','justify-content','Распределяет свободное место вдоль главной оси.','Asosiy o‘q bo‘ylab bo‘sh joyni taqsimlaydi.',
 BASE+'.cards { display: flex; justify-content: space-between; gap: 8px; flex-wrap: wrap; }',
 'flex-start, center, flex-end, space-between, space-around, space-evenly. Для column главная ось вертикальна; нужна свободная высота.',
 'flex-start, center, flex-end, space-between, space-around, space-evenly. Columnda asosiy o‘q vertikal; bo‘sh balandlik kerak.', CARDS)
entry('flex-align','align-items','Выравнивает элементы по поперечной оси в каждой flex-линии.','Har bir flex satridagi elementlarni ko‘ndalang o‘q bo‘yicha tekislaydi.',
 BASE+'.cards { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }',
 'stretch, flex-start, center, flex-end, baseline. Это не распределение нескольких линий: за него отвечает align-content.',
 'stretch, flex-start, center, flex-end, baseline. Bu bir nechta satr taqsimoti emas: buning uchun align-content bor.', CARDS)
entry('flex-gap','gap · row-gap · column-gap','Промежутки между элементами раскладки.','Joylashuv elementlari orasidagi masofa.',
 BASE+'.cards { display: flex; gap: 24px 12px; flex-wrap: wrap; }',
 'Два значения: межстрочный и межколоночный промежутки. gap не создаёт внешнего отступа вокруг контейнера.',
 'Ikki qiymat: satrlar va ustunlar oralig‘i. gap konteyner atrofida tashqi masofa yaratmaydi.', CARDS)
entry('flex-wrap','flex-wrap','Разрешает перенос flex-элементов на следующие линии.','Flex elementlarini keyingi satrlarga o‘tkazishga ruxsat beradi.',
 BASE+'.cards { display: flex; flex-wrap: wrap; gap: 12px; }\n.card { flex: 0 1 140px; min-width: 0; }',
 'nowrap — одна линия, wrap — перенос. При переносе высота контейнера должна позволять разместить все линии.',
 'nowrap — bitta satr, wrap — ko‘chirish. Ko‘chirilganda konteyner balandligi barcha satrlarga yetishi kerak.', CARDS)
entry('flex-content','align-content','Распределяет несколько flex-линий по поперечной оси.','Bir nechta flex satrini ko‘ndalang o‘q bo‘yicha taqsimlaydi.',
 BASE+'.cards { display: flex; flex-wrap: wrap; align-content: space-between; height: 300px; gap: 8px; max-width: 250px; }\n.card { flex: 0 0 80px; box-sizing: border-box; }',
 'Нужны wrap, несколько линий и свободное место по поперечной оси. Для элементов одной линии используйте align-items.',
 'wrap, bir nechta satr va ko‘ndalang o‘qda bo‘sh joy kerak. Bitta satr elementlari uchun align-items ishlating.', CARDS)
entry('flex-item','flex · align-self','Рост, сжатие, базовый размер и индивидуальное поперечное выравнивание.','O‘sish, qisqarish, asosiy o‘lcham va alohida ko‘ndalang tekislash.',
 BASE+'.cards { display: flex; gap: 8px; }\n.card { flex: 1 1 0; min-width: 0; overflow-wrap: anywhere; }\n.card:first-child { align-self: center; }',
 'flex: grow shrink basis. min-width:0 позволяет содержимому сжиматься; длинный текст должен переноситься.',
 'flex: grow shrink basis. min-width:0 mazmunni qisqartirishga ruxsat beradi; uzun matn ko‘chishi kerak.', CARDS)
entry('layout-grid','display: grid · grid-template-columns',
 'Дополнение к слайдам: простая сетка с одинаковыми колонками.', 'Slaydlarga qo‘shimcha: teng ustunli oddiy to‘r.',
 BASE+'.cards { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }',
 'Grid — двумерная раскладка. minmax(0,1fr) помогает колонке сжиматься без переполнения. Это обзор из занятия 14.',
 'Grid — ikki o‘lchamli joylashuv. minmax(0,1fr) ustunni toshmasdan qisqartiradi. Bu 14-darsdagi qisqa tanishuv.', CARDS)
entry('states-hover',':hover · :focus-visible',
 'Состояния указателя и клавиатурного фокуса.', 'Item va klaviatura fokusi holatlari.',
 'button { padding: 12px 20px; color: white; background: #654296; border: 2px solid transparent; }\nbutton:hover { background: #422466; }\nbutton:focus-visible { outline: 3px solid #d77a25; outline-offset: 3px; }',
 'Наведите указатель или перейдите к кнопке клавишей Tab. Не скрывайте outline без равноценной замены.',
 'Itemni olib boring yoki Tab bilan tugmaga o‘ting. Outlineni teng muqobilsiz yashirmang.', '<button type="button">Try me</button>')
entry('states-transition','transition','Плавный переход между двумя значениями изменяемого свойства.','O‘zgarayotgan xossaning ikki qiymati orasidagi silliq o‘tish.',
 'button { padding: 12px 20px; background: #eee4ff; border: 1px solid #654296; transition: background-color 200ms ease; }\nbutton:hover { background-color: #d1b8ee; }\n@media (prefers-reduced-motion: reduce) { button { transition: none; } }',
 'Укажите свойство, время, функцию скорости. Не все свойства анимируются. Учитывайте настройку уменьшения движения.',
 'Xossa, vaqt va tezlik funksiyasini yozing. Barcha xossalar animatsiyalanmaydi. Harakatni kamaytirish sozlamasini hisobga oling.', '<button type="button">Hover / Tab</button>')
entry('states-animation','@keyframes · animation',
 'Кратко из источника: последовательность ключевых кадров; дополнительная тема, не обязательный большой проект.',
 'Manbadan qisqacha: kalit kadrlar ketma-ketligi; qo‘shimcha mavzu, majburiy katta loyiha emas.',
 '.card { background: #eee4ff; padding: 16px; animation: pulse 2s ease-in-out 2; }\n@keyframes pulse { 50% { background-color: #ffd1b5; } }\n@media (prefers-reduced-motion: reduce) { .card { animation: none; } }',
 'В примере два повтора без мигания и бесконечного движения. Для основного курса достаточно понимать назначение.',
 'Namunada chaqnashsiz va cheksiz harakatsiz ikki takror bor. Asosiy kurs uchun vazifasini tushunish yetarli.')
entry('responsive-media','@media · fluid width',
 'Дополнение курса: меняет раскладку при изменении ширины окна.', 'Kurs qo‘shimchasi: oyna kengligi o‘zgarganda joylashuvni almashtiradi.',
 BASE+'.cards { display: grid; grid-template-columns: 1fr; gap: 12px; }\n@media (min-width: 560px) { .cards { grid-template-columns: repeat(2, minmax(0, 1fr)); } }',
 'Уменьшите и увеличьте окно: одна колонка становится двумя от 560px ширины preview. Это ширина примера, а не всего приложения.',
 'Oynani kichraytirib-kattalashtiring: preview kengligi 560pxdan boshlab ikki ustun bo‘ladi. Bu butun ilova emas, namuna kengligi.', CARDS)
entry('responsive-units','px · % · rem · vw',
 'Единицы связывают размеры с пикселем CSS, контейнером, корневым шрифтом или viewport.',
 'Birliklar o‘lchamlarni CSS pikseli, konteyner, ildiz shrifti yoki viewport bilan bog‘laydi.',
 '.card { width: 90%; max-width: 32rem; padding: 1rem; box-sizing: border-box; font-size: 1rem; }',
 '100vw вместе с полосой прокрутки/отступами может дать горизонтальное переполнение. Для обычного блока чаще достаточно width:100%.',
 '100vw aylantirish chizig‘i yoki chekinishlar bilan gorizontal toshishga olib kelishi mumkin. Oddiy blokka ko‘pincha width:100% yetadi.')
