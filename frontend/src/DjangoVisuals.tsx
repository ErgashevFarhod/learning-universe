import {useState,type ReactElement} from 'react';
import {ArrowRight,RotateCcw,Globe,Cpu,FileCode2,ChefHat,Warehouse,UtensilsCrossed,User,Folder,FileText,Route,Database,LayoutTemplate} from 'lucide-react';
import type {Language} from './worlds';
import {HtmlLessonText} from './HtmlLessonText';
import './djangoVisuals.css';

export type DjangoVisualKind='static-dynamic'|'request'|'mtv-cafe'|'venv'|'files'|'it-worked'|'run-ways'|'mvt-flow'|'project-apps'|'startapp-files'|'templates-where'|'first-page'|'url-match'|'url-chain'|'templates-folder';
type Props={language:Language};

/** Step-by-step scheme with «Следующий шаг» and «Сначала». */
function Steps({language,items}:{language:Language;items:{icon:ReactElement;title:string;text:string}[]}){
 const [step,setStep]=useState(0),ru=language==='ru';
 return <div className="slide-lab djv">
  <div className="djv-chain">{items.map((item,i)=><div key={item.title} className={`djv-node${i<=step?' is-on':''}${i===step?' is-current':''}`}>{item.icon}<strong>{item.title}</strong>{i<items.length-1&&<ArrowRight className="djv-arrow" size={18}/>}</div>)}</div>
  <p className="djv-caption" aria-live="polite"><HtmlLessonText text={items[step].text}/></p>
  <div className="lab-controls"><button onClick={()=>setStep(0)}><RotateCcw size={15}/>{ru?'Сначала':'Boshidan'}</button><button disabled={step===items.length-1} onClick={()=>setStep(s=>s+1)}>{ru?'Следующий шаг':'Keyingi qadam'}<ArrowRight size={15}/></button><span className="djv-count">{step+1} / {items.length}</span></div>
 </div>;
}

function StaticDynamic({language}:Props){
 const ru=language==='ru',users=['Ali','Malika'],[user,setUser]=useState(0);
 const feeds=[['Football news','Python course -20%'],['New book: Sapiens','Flowers delivery']];
 return <div className="slide-lab djv">
  <div className="lab-controls"><span className="djv-label">{ru?'Кто открыл сайт:':'Saytni kim ochdi:'}</span>{users.map((name,i)=><button key={name} aria-pressed={user===i} onClick={()=>setUser(i)}><User size={15}/>{name}</button>)}</div>
  <div className="djv-two">
   <div><h3>{ru?'HTML-страница (статическая)':'HTML sahifa (statik)'}</h3><div className="djv-browser"><div className="djv-bar">index.html</div><div className="djv-page"><b>My Shop</b><p>Welcome!</p><p>Sale: all items -10%</p></div></div><p className="djv-note">{ru?'Одинаковая для всех: файл не знает, кто его открыл.':'Hamma uchun bir xil: fayl uni kim ochganini bilmaydi.'}</p></div>
   <div><h3>{ru?'Сайт на Django (динамический)':'Django dagi sayt (dinamik)'}</h3><div className="djv-browser"><div className="djv-bar">127.0.0.1:8000</div><div className="djv-page"><b>My Shop</b><p>Hello, {users[user]}!</p>{feeds[user].map(line=><p key={line}>{line}</p>)}<p>{ru?'Корзина':'Savat'}: {user?1:3}</p></div></div><p className="djv-note">{ru?'Python собирает страницу для каждого из данных в базе.':'Python sahifani har kim uchun bazadagi maʼlumotlardan yig‘adi.'}</p></div>
  </div>
 </div>;
}

function RequestFlow({language}:Props){
 const ru=language==='ru';
 return <Steps language={language} items={ru?[
  {icon:<Globe/>,title:'Браузер',text:'Вы вводите `127.0.0.1:8000` — браузер отправляет **запрос**: «дай страницу».'},
  {icon:<Cpu/>,title:'Django (Python)',text:'Django получает запрос и запускает ваш Python-код: решает, что показать.'},
  {icon:<FileCode2/>,title:'HTML',text:'Python собирает готовый HTML и отправляет его назад — это **ответ**.'},
  {icon:<Globe/>,title:'Страница',text:'Браузер показывает HTML. Он не знает, что страницу собрал Python — он получил обычный HTML.'},
 ]:[
  {icon:<Globe/>,title:'Brauzer',text:'Siz `127.0.0.1:8000` ni kiritasiz — brauzer **so‘rov** yuboradi: «sahifani ber».'},
  {icon:<Cpu/>,title:'Django (Python)',text:'Django so‘rovni oladi va Python kodingizni ishga tushiradi: nimani ko‘rsatishni hal qiladi.'},
  {icon:<FileCode2/>,title:'HTML',text:'Python tayyor HTML ni yig‘ib, orqaga yuboradi — bu **javob**.'},
  {icon:<Globe/>,title:'Sahifa',text:'Brauzer HTML ni ko‘rsatadi. U sahifani Python yig‘ganini bilmaydi — u oddiy HTML oldi.'},
 ]}/>;
}

function MtvCafe({language}:Props){
 const ru=language==='ru';
 return <Steps language={language} items={ru?[
  {icon:<User/>,title:'Гость',text:'Гость заказывает плов — как браузер просит страницу `/menu/`.'},
  {icon:<ChefHat/>,title:'View · повар',text:'**View** (логика) принимает заказ и решает, что нужно: рис, мясо, морковь.'},
  {icon:<Warehouse/>,title:'Model · склад',text:'**Model** (данные) — склад: повар берёт оттуда продукты. В Django — записи из базы данных.'},
  {icon:<UtensilsCrossed/>,title:'Template · подача',text:'**Template** (HTML-шаблон) — тарелка: в каком виде блюдо выйдет к гостю.'},
  {icon:<User/>,title:'Гость',text:'Гость получает готовое блюдо — браузер получает готовую HTML-страницу.'},
 ]:[
  {icon:<User/>,title:'Mehmon',text:'Mehmon palov buyuradi — brauzer `/menu/` sahifasini so‘ragani kabi.'},
  {icon:<ChefHat/>,title:'View · oshpaz',text:'**View** (mantiq) buyurtmani qabul qiladi va nima kerakligini hal qiladi: guruch, go‘sht, sabzi.'},
  {icon:<Warehouse/>,title:'Model · ombor',text:'**Model** (maʼlumotlar) — ombor: oshpaz mahsulotlarni shu yerdan oladi. Django da — bazadagi yozuvlar.'},
  {icon:<UtensilsCrossed/>,title:'Template · tortish',text:'**Template** (HTML shablon) — likopcha: taom mehmonga qanday ko‘rinishda chiqadi.'},
  {icon:<User/>,title:'Mehmon',text:'Mehmon tayyor taomni oladi — brauzer tayyor HTML sahifani oladi.'},
 ]}/>;
}

function Venv({language}:Props){
 const ru=language==='ru',[isolated,setIsolated]=useState(false);
 const project=(name:string,version:string,ok:boolean)=><div className={`djv-project${ok?'':' is-broken'}`}><Folder size={18}/><strong>{name}</strong><span>{ru?'нужен':'kerak'} Django {version}</span>{isolated&&<div className="djv-box">venv · Django {version}</div>}<em>{ok?(ru?'работает':'ishlaydi'):(ru?'сломался':'buzildi')}</em></div>;
 return <div className="slide-lab djv">
  <div className="lab-controls"><button aria-pressed={!isolated} onClick={()=>setIsolated(false)}>{ru?'Без окружения':'Muhitsiz'}</button><button aria-pressed={isolated} onClick={()=>setIsolated(true)}>{ru?'С окружением':'Muhit bilan'}</button></div>
  {!isolated&&<div className="djv-global">{ru?'Весь компьютер':'Butun kompyuter'}: <b>Django 6</b> {ru?'(одна версия на всех)':'(hamma uchun bitta versiya)'}</div>}
  <div className="djv-two">{project('old_shop','4',isolated)}{project('new_blog','6',true)}</div>
  <p className="djv-caption"><HtmlLessonText text={isolated?(ru?'У каждого проекта своя коробка `venv` со своей версией — проекты не мешают друг другу.':'Har bir loyihaning o‘z versiyali `venv` qutisi bor — loyihalar bir-biriga xalaqit bermaydi.'):(ru?'Поставили Django 6 на весь компьютер — новый проект работает, а старому нужен был Django 4.':'Django 6 butun kompyuterga o‘rnatildi — yangi loyiha ishlaydi, eskisiga esa Django 4 kerak edi.')}/></p>
 </div>;
}

function Files({language}:Props){
 const ru=language==='ru',[dot,setDot]=useState(true);
 const withDot:[string,number,string,string][]=[
  ['academy/',0,'Папка проекта. Её открываем в VS Code.','Loyiha papkasi. Uni VS Code da ochamiz.'],
  ['.venv/',1,'Окружение: здесь лежит Django. Свой код сюда не пишем.','Muhit: Django shu yerda. O‘z kodimizni bu yerga yozmaymiz.'],
  ['manage.py',1,'Пульт управления проектом: через него запускаем `runserver` и другие команды.','Loyihaning boshqaruv pulti: `runserver` va boshqa buyruqlarni u orqali ishga tushiramiz.'],
  ['config/',1,'Папка настроек всего сайта — её имя мы дали в `startproject config .`','Butun sayt sozlamalari papkasi — nomini `startproject config .` da berdik.'],
  ['settings.py',2,'Настройки: язык `LANGUAGE_CODE`, часовой пояс `TIME_ZONE`, список приложений.','Sozlamalar: til `LANGUAGE_CODE`, vaqt mintaqasi `TIME_ZONE`, ilovalar ro‘yxati.'],
  ['urls.py',2,'Адреса страниц сайта. Будем писать в следующем уроке.','Sayt sahifalarining manzillari. Keyingi darsda yozamiz.'],
  ['__init__.py, asgi.py, wsgi.py',2,'Служебные файлы Django. Не трогаем.','Django ning xizmat fayllari. Tegmaymiz.'],
 ];
 const noDot:[string,number,string,string][]=[
  ['academy/',0,'Папка проекта, здесь лежит `.venv`.','Loyiha papkasi, `.venv` shu yerda.'],
  ['.venv/',1,'Окружение — на своём месте.','Muhit — o‘z joyida.'],
  ['config/',1,'**Лишняя папка.** Без точки Django сам создал папку `config` и положил проект внутрь.','**Ortiqcha papka.** Nuqtasiz Django o‘zi `config` papkasini yaratib, loyihani ichiga joyladi.'],
  ['manage.py',2,'Пульт ушёл на уровень глубже: перед каждой командой нужен `cd config`.','Pult bir daraja chuqurga ketdi: har bir buyruqdan oldin `cd config` kerak.'],
  ['config/',2,'Вторая папка `config` внутри первой — легко перепутать, в какую заходить.','Birinchisining ichida ikkinchi `config` — qaysi biriga kirishni adashtirish oson.'],
  ['settings.py',3,'Настройки — теперь на три уровня вглубь.','Sozlamalar — endi uch daraja ichkarida.'],
  ['urls.py',3,'Адреса страниц — тоже глубоко.','Sahifa manzillari — ular ham chuqurda.'],
 ];
 const files=dot?withDot:noDot;
 const [active,setActive]=useState(2);
 const show=(d:boolean)=>{setDot(d);setActive(2);};
 return <div className="slide-lab djv djv-files">
  <div className="lab-controls"><button aria-pressed={dot} onClick={()=>show(true)}>{ru?'С точкой: startproject config .':'Nuqta bilan: startproject config .'}</button><button aria-pressed={!dot} onClick={()=>show(false)}>{ru?'Без точки: startproject config':'Nuqtasiz: startproject config'}</button></div>
  <div className="djv-tree">{files.map(([name,depth],i)=><button key={i} style={{paddingLeft:12+depth*20}} aria-pressed={active===i} className={!dot&&i===2?'djv-extra':undefined} onClick={()=>setActive(i)}>{name.endsWith('/')?<Folder size={15}/>:<FileText size={15}/>}{name}</button>)}</div>
  <p className="djv-caption"><HtmlLessonText text={files[active][ru?2:3]}/></p>
 </div>;
}

function RunWays({language}:Props){
 const ru=language==='ru',[inside,setInside]=useState(true);
 const rows:[string,string][]=[
  [ru?'Запустить сервер':'Serverni ishga tushirish','python manage.py runserver'],
  [ru?'Миграции':'Migratsiyalar','python manage.py migrate'],
  [ru?'Создать приложение':'Ilova yaratish','python manage.py startapp courses'],
  [ru?'Создать админа':'Admin yaratish','python manage.py createsuperuser'],
 ];
 return <div className="slide-lab djv">
  <div className="lab-controls"><button aria-pressed={inside} onClick={()=>setInside(true)}>{ru?'Активировал — в комнате':'Faollashtirdim — xonada'}</button><button aria-pressed={!inside} onClick={()=>setInside(false)}>{ru?'Новый терминал — снаружи':'Yangi terminal — tashqarida'}</button></div>
  <div className="djv-terminal"><span className="djv-prompt">{inside?'(academy) ':''}academy %</span> python manage.py runserver{!inside&&<div className="djv-error">ModuleNotFoundError: No module named 'django'</div>}</div>
  <table className="djv-table"><thead><tr><th>{ru?'Что делаем':'Nima qilamiz'}</th><th>{ru?'Команда':'Buyruq'}</th><th>{ru?'Результат':'Natija'}</th></tr></thead>
   <tbody>{rows.map(([what,cmd])=><tr key={what}><td>{what}</td><td><code>{cmd}</code></td><td className={inside?'djv-ok':'djv-bad'}>{inside?(ru?'работает':'ishlaydi'):(ru?'ошибка':'xato')}</td></tr>)}</tbody></table>
  <p className="djv-caption"><HtmlLessonText text={inside?(ru?'В начале строки `(academy)` — вы внутри окружения, все команды Django работают.':'Qator boshida `(academy)` — siz muhit ichidasiz, Django ning barcha buyruqlari ishlaydi.'):(ru?'Надписи нет — вы снаружи, Django здесь нет. Сначала активируйте: `source .venv/bin/activate` (Windows: `.venv\\Scripts\\activate`).':'Yozuv yo‘q — siz tashqaridasiz, bu yerda Django yo‘q. Avval faollashtiring: `source .venv/bin/activate` (Windows: `.venv\\Scripts\\activate`).')}/></p>
 </div>;
}

function ItWorked({language}:Props){
 const ru=language==='ru';
 return <div className="slide-lab djv">
  <div className="djv-browser djv-worked"><div className="djv-bar">http://127.0.0.1:8000/</div><div className="djv-rocket-page"><div className="djv-rocket" aria-hidden="true">🚀</div><b>The install worked successfully! Congratulations!</b><p>You are seeing this page because DEBUG=True is in your settings file and you have not configured any URLs.</p></div></div>
  <p className="djv-caption">{ru?'Так выглядит стартовая страница Django. Это ещё не наш сайт — это проверка, что всё установлено правильно.':'Django ning boshlang‘ich sahifasi shunday ko‘rinadi. Bu hali bizning sayt emas — hammasi to‘g‘ri o‘rnatilganini tekshirish.'}</p>
 </div>;
}

/* ===== Lesson 02 (2026-11-15) ===== */

function MvtFlow({language}:Props){
 const ru=language==='ru';
 return <Steps language={language} items={ru?[
  {icon:<Globe/>,title:'Браузер',text:'Пользователь открывает адрес `127.0.0.1:8000/` — браузер отправляет **запрос**.'},
  {icon:<Route/>,title:'urls.py',text:'Django ищет адрес в `urlpatterns`: сначала в `config/urls.py`, потом в `courses/urls.py`, и находит строку `path(\'\', views.home)`: значит, вызвать функцию `home`.'},
  {icon:<Cpu/>,title:'View',text:'Функция `home` в `courses/views.py` решает, что показать. Если нужны данные — просит их у Model.'},
  {icon:<Database/>,title:'Model',text:'**Model** берёт данные из базы (посты, товары). Сегодня этот шаг пропускаем — подключим в уроке 03.'},
  {icon:<LayoutTemplate/>,title:'Template',text:'`render` берёт шаблон `home.html` и собирает из него готовый HTML.'},
  {icon:<Globe/>,title:'Страница',text:'Браузер получает HTML и показывает страницу. Путь: URL → View → Model → Template → браузер.'},
 ]:[
  {icon:<Globe/>,title:'Brauzer',text:'Foydalanuvchi `127.0.0.1:8000/` manzilini ochadi — brauzer **so‘rov** yuboradi.'},
  {icon:<Route/>,title:'urls.py',text:'Django manzilni `urlpatterns` dan qidiradi: avval `config/urls.py` da, keyin `courses/urls.py` da, va `path(\'\', views.home)` qatorini topadi: demak, `home` funksiyasini chaqirish kerak.'},
  {icon:<Cpu/>,title:'View',text:'`courses/views.py` dagi `home` funksiyasi nimani ko‘rsatishni hal qiladi. Maʼlumot kerak bo‘lsa — Model dan so‘raydi.'},
  {icon:<Database/>,title:'Model',text:'**Model** bazadan maʼlumot oladi (postlar, mahsulotlar). Bugun bu qadamni o‘tkazib yuboramiz — 03-darsda ulaymiz.'},
  {icon:<LayoutTemplate/>,title:'Template',text:'`render` `home.html` shablonini olib, undan tayyor HTML yig‘adi.'},
  {icon:<Globe/>,title:'Sahifa',text:'Brauzer HTML ni oladi va sahifani ko‘rsatadi. Yo‘l: URL → View → Model → Template → brauzer.'},
 ]}/>;
}

function ProjectApps({language}:Props){
 const ru=language==='ru',[active,setActive]=useState(1);
 const apps:[string,string,string,string][]=[
  ['users','/login/','Вход на сайт: логин и пароль.','Saytga kirish: login va parol.'],
  ['courses','/','Курсы центра и главная страница. Его мы создаём сегодня.','Markaz kurslari va bosh sahifa. Uni bugun yaratamiz.'],
  ['students','/students/','Ученики и запись на курс. Урок 05.','O‘quvchilar va kursga yozilish. 05-dars.'],
  ['teachers','/teachers/','Преподаватели центра.','Markaz o‘qituvchilari.'],
 ];
 return <div className="slide-lab djv">
  <div className="djv-project-box"><Folder size={18}/><strong>config</strong><span>{ru?'проект: settings.py + urls.py — общие для всего сайта':'loyiha: settings.py + urls.py — butun sayt uchun umumiy'}</span></div>
  <div className="djv-apps">{apps.map(([name],i)=><button key={name} aria-pressed={active===i} onClick={()=>setActive(i)}><Folder size={15}/>{name}</button>)}</div>
  <p className="djv-caption"><HtmlLessonText text={`**${apps[active][0]}** (${ru?'приложение':'ilova'}) · ${ru?'адрес':'manzil'} \`${apps[active][1]}\` — ${apps[active][ru?2:3]}`}/></p>
 </div>;
}

function StartappFiles({language}:Props){
 const ru=language==='ru',[active,setActive]=useState(3);
 const files:[string,number,string,string,boolean][]=[
  ['academy/',0,'Папка проекта.','Loyiha papkasi.',false],
  ['courses/',1,'**Новая папка** — приложение `courses`. Её создала команда `startapp courses`.','**Yangi papka** — `courses` ilovasi. Uni `startapp courses` buyrug‘i yaratdi.',true],
  ['migrations/',2,'Изменения базы данных. Понадобится в уроке 03.','Maʼlumotlar bazasi o‘zgarishlari. 03-darsda kerak bo‘ladi.',true],
  ['views.py',2,'**Сегодня работаем здесь:** функции, которые отвечают браузеру.','**Bugun shu yerda ishlaymiz:** brauzerga javob beradigan funksiyalar.',true],
  ['models.py',2,'Модели — описание данных для базы. Урок 03.','Modellar — baza uchun maʼlumotlar tavsifi. 03-dars.',true],
  ['admin.py',2,'Подключение моделей к админке. Урок 03.','Modellarni admin panelga ulash. 03-dars.',true],
  ['apps.py, tests.py, __init__.py',2,'Служебные файлы. Пока не трогаем.','Xizmat fayllari. Hozircha tegmaymiz.',true],
  ['config/',1,'Проект: `settings.py` и `urls.py`. Сюда подключим приложение.','Loyiha: `settings.py` va `urls.py`. Ilovani shu yerga ulaymiz.',false],
  ['templates/',1,'Эту папку создаём **сами** рядом с `manage.py`: здесь будут все HTML-шаблоны.','Bu papkani `manage.py` yonida **o‘zimiz** yaratamiz: barcha HTML shablonlar shu yerda bo‘ladi.',true],
  ['manage.py',1,'Пульт управления: `startapp`, `runserver` и другие команды.','Boshqaruv pulti: `startapp`, `runserver` va boshqa buyruqlar.',false],
 ];
 return <div className="slide-lab djv djv-files">
  <div className="djv-tree">{files.map(([name,depth,,,isNew],i)=><button key={i} style={{paddingLeft:12+depth*20}} aria-pressed={active===i} className={isNew?'djv-new':undefined} onClick={()=>setActive(i)}>{name.endsWith('/')?<Folder size={15}/>:<FileText size={15}/>}{name}</button>)}</div>
  <p className="djv-caption"><HtmlLessonText text={files[active][ru?2:3]}/></p>
 </div>;
}

function TemplatesWhere({language}:Props){
 const ru=language==='ru',[root,setRoot]=useState(true);
 const tree:[string,number,boolean][]=root?[
  ['academy/',0,false],['courses/',1,false],['views.py',2,false],['config/',1,false],['settings.py',2,false],['templates/',1,true],['home.html',2,true],['about.html',2,true],['manage.py',1,false],
 ]:[
  ['academy/',0,false],['courses/',1,false],['templates/',2,true],['home.html',3,true],['views.py',2,false],['students/',1,false],['templates/',2,true],['students.html',3,true],['config/',1,false],['manage.py',1,false],
 ];
 return <div className="slide-lab djv djv-files">
  <div className="lab-controls"><button aria-pressed={root} onClick={()=>setRoot(true)}>{ru?'Наш способ: одна папка templates':'Bizning usul: bitta templates papkasi'}</button><button aria-pressed={!root} onClick={()=>setRoot(false)}>{ru?'Второй способ: в каждом приложении':'Ikkinchi usul: har bir ilovada'}</button></div>
  <div className="djv-tree">{tree.map(([name,depth,hl],i)=><div key={i} className={`djv-row${hl?' djv-new':''}`} style={{paddingLeft:12+depth*20}}>{name.endsWith('/')?<Folder size={15}/>:<FileText size={15}/>}{name}</div>)}</div>
  <div className="djv-terminal"><span className="djv-prompt">config/settings.py</span><br/>'DIRS': {root?"[BASE_DIR / 'templates']":'[]'},<br/>'APP_DIRS': True,</div>
  <p className="djv-caption"><HtmlLessonText text={root?(ru?'Все шаблоны в одной папке рядом с `manage.py`. Django не знает про неё сам — поэтому пишем путь в `DIRS`.':'Barcha shablonlar `manage.py` yonidagi bitta papkada. Django u haqida o‘zi bilmaydi — shuning uchun yo‘lni `DIRS` ga yozamiz.'):(ru?'Папка `templates` внутри каждого приложения. `DIRS` не нужен: `APP_DIRS: True` и так ищет там. Но шаблоны разбросаны по разным папкам — поэтому в курсе берём первый способ.':'Har bir ilova ichida `templates` papkasi. `DIRS` kerak emas: `APP_DIRS: True` u yerdan o‘zi qidiradi. Lekin shablonlar turli papkalarga sochilgan — shuning uchun kursda birinchi usulni olamiz.')}/></p>
 </div>;
}

function FirstPage({language}:Props){
 const ru=language==='ru';
 return <div className="slide-lab djv">
  <div className="djv-browser"><div className="djv-bar">http://127.0.0.1:8000/</div><div className="djv-page"><h1 className="djv-h1">IT Academy</h1><p>Learn Python and Django with us.</p></div></div>
  <p className="djv-caption">{ru?'Это наша страница: Django взял templates/home.html и отправил его браузеру.':'Bu bizning sahifa: Django templates/home.html ni olib, brauzerga yubordi.'}</p>
 </div>;
}

function UrlMatch({language}:Props){
 const ru=language==='ru',[addr,setAddr]=useState('/');
 const rows:[string,string,string][]=[['admin/','admin.site.urls',''],['','home','home.html'],['about/','about','about.html']];
 const found=rows.findIndex(([p])=>'/'+p===addr);
 return <div className="slide-lab djv">
  <div className="lab-controls"><span className="djv-label">{ru?'Открыть адрес:':'Manzilni ochish:'}</span>{['/','/about/','/admin/','/contacts/'].map(a=><button key={a} aria-pressed={addr===a} onClick={()=>setAddr(a)}>{a}</button>)}</div>
  <div className="djv-terminal"><span className="djv-prompt">config/urls.py</span>{rows.map(([p,fn],i)=><div key={p} className={`djv-line${found===i?' is-match':''}`}>path('{p}', {fn}),</div>)}</div>
  <div className="djv-browser"><div className="djv-bar">http://127.0.0.1:8000{addr}</div><div className="djv-page">{found<0?<><b className="djv-404">Page not found (404)</b><p>{ru?'Django проверил все строки — такого адреса нет.':'Django hamma qatorni tekshirdi — bunday manzil yo‘q.'}</p></>:found===0?<p><b>Django administration</b></p>:<><h1 className="djv-h1">{found===1?'IT Academy':'About us'}</h1><p>{found===1?'This is my first template.':'I am learning Django.'}</p></>}</div></div>
  <p className="djv-caption"><HtmlLessonText text={found<0?(ru?`Адреса \`${addr}\` нет в \`urlpatterns\` — ответ **404**.`:`\`${addr}\` manzili \`urlpatterns\` da yo‘q — javob **404**.`):found===0?(ru?'Строка `admin/` открывает готовую админку Django.':'`admin/` qatori Django ning tayyor admin panelini ochadi.'):(ru?`Совпала строка \`path('${rows[found][0]}', ${rows[found][1]})\` → функция \`${rows[found][1]}\` → шаблон \`${rows[found][2]}\`.`:`\`path('${rows[found][0]}', ${rows[found][1]})\` qatori mos keldi → \`${rows[found][1]}\` funksiyasi → \`${rows[found][2]}\` shabloni.`)}/></p>
 </div>;
}

/* ===== Lesson 02 (2026-11-17): request chain browser → config/urls → app urls → view → template ===== */

function UrlChain({language}:Props){
 const ru=language==='ru',[addr,setAddr]=useState('/about/'),[step,setStep]=useState(0);
 const page=addr==='/'?'home':addr==='/about/'?'about':'';
 const heading=page==='home'?'IT Academy':'About us';
 type Item={title:string;file:string;lines:string[];hl:number;text:string};
 const items:Item[]=[
  {title:ru?'Браузер':'Brauzer',file:'manage.py runserver',lines:[`GET ${addr}`],hl:0,
   text:ru?`Браузер просит адрес \`${addr}\`. Его принимает сервер, который мы запустили через \`manage.py runserver\`.`:`Brauzer \`${addr}\` manzilini so‘raydi. Uni \`manage.py runserver\` orqali ishga tushirgan serverimiz qabul qiladi.`},
  {title:'config/urls.py',file:'config/urls.py',lines:["path('admin/', admin.site.urls),","path('', include('courses.urls')),"],hl:1,
   text:ru?'**Ядро проекта.** Адрес не начинается с `admin/` — значит, Django отдаёт его приложению: `include(\'courses.urls\')`.':'**Loyiha yadrosi.** Manzil `admin/` bilan boshlanmaydi — demak, Django uni ilovaga beradi: `include(\'courses.urls\')`.'},
  {title:'courses/urls.py',file:'courses/urls.py',lines:["path('', views.home),","path('about/', views.about),"],hl:page==='home'?0:page==='about'?1:-1,
   text:page?(ru?`Адреса приложения. Совпала строка \`path('${page==='home'?'':'about/'}', views.${page})\` → вызвать функцию \`${page}\`.`:`Ilova manzillari. \`path('${page==='home'?'':'about/'}', views.${page})\` qatori mos keldi → \`${page}\` funksiyasini chaqirish.`)
       :(ru?'Ни одна строка не совпала. Django дальше не идёт и отвечает **404** (страница не найдена).':'Birorta qator mos kelmadi. Django davom etmaydi va **404** (sahifa topilmadi) javobini beradi.')},
  {title:'courses/views.py',file:'courses/views.py',lines:[`def ${page}(request):`,`    return render(request, '${page}.html')`],hl:1,
   text:ru?`Функция \`${page}\` говорит, **какой** шаблон показать: \`${page}.html\`.`:`\`${page}\` funksiyasi **qaysi** shablonni ko‘rsatishni aytadi: \`${page}.html\`.`},
  {title:'templates',file:`templates/${page}.html`,lines:['<!DOCTYPE html>','<html>','<body>',`    <h1>${heading}</h1>`,'</body>','</html>'],hl:3,
   text:ru?`Django ищет \`${page}.html\` в папке \`templates\` (путь из \`DIRS\`), собирает HTML и отправляет браузеру.`:`Django \`${page}.html\` ni \`templates\` papkasidan (\`DIRS\` dagi yo‘l) qidiradi, HTML yig‘ib, brauzerga yuboradi.`},
 ];
 const last=page?items.length-1:2,item=items[Math.min(step,last)];
 const choose=(a:string)=>{setAddr(a);setStep(0)};
 return <div className="slide-lab djv">
  <div className="lab-controls"><span className="djv-label">{ru?'Открыть адрес:':'Manzilni ochish:'}</span>{['/','/about/','/contacts/'].map(a=><button key={a} aria-pressed={addr===a} onClick={()=>choose(a)}>{a}</button>)}</div>
  <div className="djv-chain">{items.map((it,i)=><div key={it.title} className={`djv-node${i<=step&&i<=last?' is-on':''}${i===step?' is-current':''}`}>{i===0?<Globe/>:i<3?<Route/>:i===3?<Cpu/>:<LayoutTemplate/>}<strong>{it.title}</strong>{i<items.length-1&&<ArrowRight className="djv-arrow" size={18}/>}</div>)}</div>
  <div className="djv-terminal"><span className="djv-prompt">{item.file}</span>{item.lines.map((line,i)=><div key={i} className={`djv-line${i===item.hl?' is-match':''}`}>{line}</div>)}</div>
  {step===last&&<div className="djv-browser"><div className="djv-bar">http://127.0.0.1:8000{addr}</div><div className="djv-page">{page?<h1 className="djv-h1">{heading}</h1>:<b className="djv-404">Page not found (404)</b>}</div></div>}
  <p className="djv-caption" aria-live="polite"><HtmlLessonText text={item.text}/></p>
  <div className="lab-controls"><button onClick={()=>setStep(0)}><RotateCcw size={15}/>{ru?'Сначала':'Boshidan'}</button><button disabled={step>=last} onClick={()=>setStep(s=>s+1)}>{ru?'Следующий шаг':'Keyingi qadam'}<ArrowRight size={15}/></button><span className="djv-count">{Math.min(step,last)+1} / {last+1}</span></div>
 </div>;
}

/* Lesson 02 (2026-11-17): where templates live — one folder `templates` next to manage.py. */
function TemplatesFolder({language}:Props){
 const ru=language==='ru',[active,setActive]=useState(3);
 const files:[string,number,string,string,boolean][]=[
  ['academy/',0,'Папка проекта — её открываем в VS Code.','Loyiha papkasi — uni VS Code da ochamiz.',false],
  ['config/',1,'**Ядро:** настройки `settings.py` и главный `urls.py`. HTML сюда **не** кладём.','**Yadro:** `settings.py` sozlamalari va asosiy `urls.py`. HTML bu yerga **qo‘yilmaydi**.',false],
  ['courses/',1,'**Приложение:** Python-код — `views.py`, `urls.py`. HTML сюда **не** кладём.','**Ilova:** Python kodi — `views.py`, `urls.py`. HTML bu yerga **qo‘yilmaydi**.',false],
  ['templates/',1,'**Все HTML-шаблоны сайта.** Папку создаём **сами**, рядом с `manage.py`. Имя — ровно `templates` (с **s**).','**Saytning barcha HTML shablonlari.** Papkani `manage.py` yonida **o‘zimiz** yaratamiz. Nomi — aynan `templates` (**s** bilan).',true],
  ['home.html',2,'Шаблон главной страницы `/`.','Bosh sahifa `/` shabloni.',true],
  ['about.html',2,'Шаблон страницы «О нас» `/about/`.','«Biz haqimizda» `/about/` sahifasi shabloni.',true],
  ['manage.py',1,'Пульт управления: `runserver`, `startapp` и другие команды.','Boshqaruv pulti: `runserver`, `startapp` va boshqa buyruqlar.',false],
 ];
 return <div className="slide-lab djv djv-files">
  <div className="djv-tree">{files.map(([name,depth,,,isNew],i)=><button key={i} style={{paddingLeft:12+depth*20}} aria-pressed={active===i} className={isNew?'djv-new':undefined} onClick={()=>setActive(i)}>{name.endsWith('/')?<Folder size={15}/>:<FileText size={15}/>}{name}</button>)}</div>
  <p className="djv-caption"><HtmlLessonText text={files[active][ru?2:3]}/></p>
 </div>;
}

export function DjangoVisual({kind,language}:{kind:DjangoVisualKind;language:Language}){
 switch(kind){
  case 'static-dynamic':return <StaticDynamic language={language}/>;
  case 'request':return <RequestFlow language={language}/>;
  case 'mtv-cafe':return <MtvCafe language={language}/>;
  case 'venv':return <Venv language={language}/>;
  case 'files':return <Files language={language}/>;
  case 'it-worked':return <ItWorked language={language}/>;
  case 'run-ways':return <RunWays language={language}/>;
  case 'mvt-flow':return <MvtFlow language={language}/>;
  case 'project-apps':return <ProjectApps language={language}/>;
  case 'startapp-files':return <StartappFiles language={language}/>;
  case 'templates-where':return <TemplatesWhere language={language}/>;
  case 'first-page':return <FirstPage language={language}/>;
  case 'url-match':return <UrlMatch language={language}/>;
  case 'url-chain':return <UrlChain language={language}/>;
  case 'templates-folder':return <TemplatesFolder language={language}/>;
 }
}
