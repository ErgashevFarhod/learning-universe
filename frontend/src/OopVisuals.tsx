import {useState,type ReactNode} from 'react';
import {ArrowLeft,ArrowRight,RotateCcw,Plus,Home,Cookie,Dog,Cat,Smartphone,PhoneCall,Camera,Package} from 'lucide-react';
import type {Language} from './worlds';
import {OopInlineText} from './OopText';
import './oopVisuals.css';

export type OopVisualKind='objects'|'principles'|'class-object'|'vocab'|'init-steps'|'self'|'courier'|'class-attr'|'shared-list'|'method-self'|'return-print'|'str-toggle'|'has-is'|'price-guard'|'method-lookup'|'super-steps'|'poly-loop'|'classes-map'|'cart';
type Props={language:Language};
const pick=(language:Language,ru:string,uz:string)=>language==='ru'?ru:uz;

function Caption({children}:{children:string}){return <p className="oopv-caption" aria-live="polite"><OopInlineText text={children}/></p>}
function Field({name,value,empty=false}:{name:string;value:string;empty?:boolean}){
 return <div className={`oopv-field${empty?' is-empty':''}`}><span>{name}</span><code>{value}</code></div>;
}

/* 1. Intro: one Phone class, objects created on demand, charge() changes only one object. */
function Objects({language}:Props){
 const presets:[string,number][]=[['Samsung',30],['iPhone',45],['Xiaomi',70]];
 const [count,setCount]=useState(1),[battery,setBattery]=useState(presets.map(p=>p[1])),[last,setLast]=useState<number|null>(null);
 const reset=()=>{setCount(1);setBattery(presets.map(p=>p[1]));setLast(null)};
 const caption=last!==null?pick(language,`\`phone_${last+1}.charge()\` — заряд 100 только у этого телефона. У остальных заряд прежний: у каждого объекта свои данные.`,`\`phone_${last+1}.charge()\` — faqat shu telefonda zaryad 100. Qolganlarida zaryad o‘zgarmadi: har bir obyektning o‘z ma’lumoti bor.`)
  :count<3?pick(language,'Класс `Phone` один. Нажмите «Создать объект» — появится ещё один телефон по тому же шаблону.','`Phone` klassi bitta. «Obyekt yaratish»ni bosing — shu andoza bo‘yicha yana bitta telefon paydo bo‘ladi.')
  :pick(language,'Три объекта одного класса. Теперь нажмите `charge()` у любого телефона.','Bitta klassning uchta obyekti. Endi istalgan telefonda `charge()` ni bosing.');
 return <div className="oopv">
  <div className="oopv-row">
   <div className="oopv-class"><small>{pick(language,'КЛАСС · шаблон','KLASS · andoza')}</small><strong>Phone</strong><Field name={pick(language,'данные','ma’lumot')} value="brand, battery" empty/><Field name={pick(language,'действия','amallar')} value="call(), charge()" empty/></div>
   <div className="oopv-arrow"><ArrowRight size={26}/><button className="oopv-btn" disabled={count>=3} onClick={()=>{setCount(count+1);setLast(null)}}><Plus size={16}/>{pick(language,'Создать объект','Obyekt yaratish')}</button></div>
   <div className="oopv-objects">{presets.slice(0,count).map(([brand],i)=><div key={brand} className={`oopv-object${last===i?' is-hot':''}`}>
    <small>{pick(language,'ОБЪЕКТ','OBYEKT')} · phone_{i+1}</small><Smartphone size={30} strokeWidth={1.4}/>
    <Field name="brand" value={`"${brand}"`}/><Field name="battery" value={String(battery[i])}/>
    <span className="oopv-battery"><span style={{width:`${battery[i]}%`}}/></span>
    <button className="oopv-btn small" onClick={()=>{const b=[...battery];b[i]=100;setBattery(b);setLast(i)}}>charge()</button>
   </div>)}</div>
  </div>
  <Caption>{caption}</Caption>
  <button className="oopv-reset" onClick={reset}><RotateCcw size={14}/>{pick(language,'Сначала','Boshidan')}</button>
 </div>;
}

/* 2. Four principles: one click — one small picture. */
function Principles({language}:Props){
 const [active,setActive]=useState(0);
 const names=language==='ru'?['Абстракция','Инкапсуляция','Наследование','Полиморфизм']:['Abstraksiya','Inkapsulyatsiya','Vorislik','Polimorfizm'];
 const short=language==='ru'?['видим только нужное','данные и действия вместе','берём всё от родителя','одна команда — разный результат']:['faqat keraklisini ko‘ramiz','ma’lumot va amal birga','ota-klassdan hammasini olamiz','bitta buyruq — turli natija'];
 const scenes:ReactNode[]=[
  <div className="oopv-scene" key="a"><div className="oopv-box is-front"><small>{pick(language,'ВЫ ВИДИТЕ','SIZ KO‘RASIZ')}</small><PhoneCall size={28}/><code>call()</code></div><ArrowRight/><div className="oopv-box is-hidden"><small>{pick(language,'СКРЫТО ВНУТРИ','ICHKARIDA YASHIRIN')}</small><span>{pick(language,'сигнал → антенна → сеть → связь','signal → antenna → tarmoq → aloqa')}</span></div></div>,
  <div className="oopv-scene" key="b"><div className="oopv-capsule"><small>{pick(language,'ОДИН ОБЪЕКТ','BITTA OBYEKT')} · phone</small><Field name={pick(language,'данные','ma’lumot')} value="battery = 45"/><Field name={pick(language,'действие','amal')} value="charge() → battery = 100"/></div></div>,
  <div className="oopv-scene" key="c"><div className="oopv-box"><small>{pick(language,'РОДИТЕЛЬ','OTA-KLASS')}</small><strong>Phone</strong><code>call(), charge()</code></div><ArrowRight/><div className="oopv-box is-front"><small>{pick(language,'НАСЛЕДНИК','VORIS')}</small><strong>Smartphone</strong><code>call(), charge()</code><code className="oopv-new"><Camera size={13}/> + photo()</code></div></div>,
  <div className="oopv-scene" key="d"><code className="oopv-command">sound()</code><div className="oopv-fork"><div className="oopv-box"><Dog size={26}/><span>Dog → "Woof"</span></div><div className="oopv-box"><Cat size={26}/><span>Cat → "Meow"</span></div></div></div>
 ];
 return <div className="oopv">
  <div className="oopv-tabs" role="group">{names.map((name,i)=><button key={name} aria-pressed={active===i} onClick={()=>setActive(i)}><b>{name}</b><span>{short[i]}</span></button>)}</div>
  {scenes[active]}
  <Caption>{[
   pick(language,'**Абстракция**: нажимаем `call()` и не думаем, как устроена связь внутри.','**Abstraksiya**: `call()` ni bosamiz va ichkarida aloqa qanday ishlashini o‘ylamaymiz.'),
   pick(language,'**Инкапсуляция**: заряд и действие «зарядить» лежат в одном объекте.','**Inkapsulyatsiya**: zaryad va «zaryadlash» amali bitta obyektda turadi.'),
   pick(language,'**Наследование**: смартфон умеет всё, что телефон, и ещё снимает фото.','**Vorislik**: smartfon telefon qila oladigan hamma narsani qiladi va yana suratga oladi.'),
   pick(language,'**Полиморфизм**: команда одна — `sound()`, а результат у каждого свой.','**Polimorfizm**: buyruq bitta — `sound()`, natija esa har birida o‘zgacha.')][active]}</Caption>
 </div>;
}

/* 3. Class and object: template with empty slots, objects with own values. */
function ClassObject({language}:Props){
 type Example={id:string;label:string;icon:ReactNode;template:string;fields:string[];objects:{name:string;values:string[]}[]};
 const examples:Example[]=[
  {id:'house',label:pick(language,'Чертёж и дома','Chizma va uylar'),icon:<Home size={28} strokeWidth={1.4}/>,template:pick(language,'Чертёж дома','Uy chizmasi'),fields:[pick(language,'хозяин','egasi'),pick(language,'цвет','rangi')],
   objects:[{name:pick(language,'дом 1','1-uy'),values:[pick(language,'Каримовы','Karimovlar'),pick(language,'синий','ko‘k')]},{name:pick(language,'дом 2','2-uy'),values:[pick(language,'Юсуповы','Yusupovlar'),pick(language,'белый','oq')]},{name:pick(language,'дом 3','3-uy'),values:[pick(language,'Алиевы','Aliyevlar'),pick(language,'зелёный','yashil')]}]},
  {id:'cookie',label:pick(language,'Форма и печенье','Qolip va pechene'),icon:<Cookie size={28} strokeWidth={1.4}/>,template:pick(language,'Форма-звёздочка','Yulduzcha qolip'),fields:[pick(language,'форма','shakli'),pick(language,'украшение','bezagi')],
   objects:[{name:pick(language,'печенье 1','1-pechene'),values:[pick(language,'звезда','yulduz'),pick(language,'шоколад','shokolad')]},{name:pick(language,'печенье 2','2-pechene'),values:[pick(language,'звезда','yulduz'),pick(language,'орехи','yong‘oq')]},{name:pick(language,'печенье 3','3-pechene'),values:[pick(language,'звезда','yulduz'),pick(language,'без украшения','bezaksiz')]}]},
  {id:'python',label:pick(language,'В Python','Python da'),icon:<Dog size={28} strokeWidth={1.4}/>,template:'class Dog',fields:['name','age'],
   objects:[{name:'rex = Dog("Rex", 3)',values:['"Rex"','3']},{name:'spot = Dog("Spot", 5)',values:['"Spot"','5']},{name:'bim = Dog("Bim", 1)',values:['"Bim"','1']}]},
 ];
 const [id,setId]=useState('house'),[count,setCount]=useState(1);
 const ex=examples.find(e=>e.id===id)!;
 return <div className="oopv">
  <div className="oopv-tabs three" role="group">{examples.map(e=><button key={e.id} aria-pressed={id===e.id} onClick={()=>{setId(e.id);setCount(1)}}><b>{e.label}</b></button>)}</div>
  <div className="oopv-row">
   <div className="oopv-class"><small>{pick(language,'КЛАСС · шаблон','KLASS · andoza')}</small>{ex.icon}<strong>{ex.template}</strong>{ex.fields.map(f=><Field key={f} name={f} value="?" empty/>)}</div>
   <div className="oopv-arrow"><ArrowRight size={26}/><button className="oopv-btn" disabled={count>=3} onClick={()=>setCount(count+1)}><Plus size={16}/>{pick(language,'Создать объект','Obyekt yaratish')}</button></div>
   <div className="oopv-objects">{ex.objects.slice(0,count).map(o=><div className="oopv-object" key={o.name}><small>{pick(language,'ОБЪЕКТ','OBYEKT')}</small>{ex.icon}<strong className="oopv-object-name">{o.name}</strong>{ex.fields.map((f,i)=><Field key={f} name={f} value={o.values[i]}/>)}</div>)}</div>
  </div>
  <Caption>{count===1?pick(language,'У шаблона поля пустые (`?`): он только описывает. Значения появляются у объекта. Нажмите «Создать объект».','Andozada maydonlar bo‘sh (`?`): u faqat tasvirlaydi. Qiymatlar obyektda paydo bo‘ladi. «Obyekt yaratish»ni bosing.')
   :pick(language,`Шаблон один — объектов уже ${count}. Поля одинаковые, значения у каждого свои.`,`Andoza bitta — obyektlar allaqachon ${count} ta. Maydonlar bir xil, qiymatlar har birida o‘zgacha.`)}</Caption>
 </div>;
}

/* 4. Vocabulary: four words highlighted in one small class. */
function Vocab({language}:Props){
 const lines:[string,string][]=[['class Student:','class'],['    def __init__(self, name, age):',''],['        self.name = name','attr'],['        self.age = age','attr'],['',''],['    def say_hi(self):','method'],['        print("Hi, I am", self.name)','method'],['',''],['madina = Student("Madina", 20)','object'],['madina.say_hi()','method']];
 const words:[string,string,string][]=[
  ['class',pick(language,'Класс','Klass'),pick(language,'**Класс** — шаблон. Строка `class Student:` описывает, какими будут все студенты.','**Klass** — andoza. `class Student:` qatori barcha talabalar qanday bo‘lishini tasvirlaydi.')],
  ['object',pick(language,'Объект','Obyekt'),pick(language,'**Объект** — конкретный студент `madina`, созданный по шаблону `Student(...)`.','**Obyekt** — `Student(...)` andozasi bo‘yicha yaratilgan aniq talaba `madina`.')],
  ['attr',pick(language,'Атрибуты','Atributlar'),pick(language,'**Атрибуты** — данные объекта: `self.name`, `self.age`. Это существительные: у студента есть имя и возраст.','**Atributlar** — obyekt ma’lumoti: `self.name`, `self.age`. Bular otlar: talabaning ismi va yoshi bor.')],
  ['method',pick(language,'Методы','Metodlar'),pick(language,'**Методы** — действия объекта: функция `say_hi` внутри класса. Это глаголы: студент здоровается.','**Metodlar** — obyekt amallari: klass ichidagi `say_hi` funksiyasi. Bular fe’llar: talaba salomlashadi.')],
 ];
 const [active,setActive]=useState('class');
 return <div className="oopv">
  <div className="oopv-tabs" role="group">{words.map(([id,label])=><button key={id} className={`is-${id}`} aria-pressed={active===id} onClick={()=>setActive(id)}><b>{label}</b></button>)}</div>
  <pre className="oopv-code">{lines.map(([text,kind],i)=><span key={i} className={kind===active?`is-on is-${kind}`:''}>{text||' '}{'\n'}</span>)}</pre>
  <Caption>{words.find(w=>w[0]===active)![2]}</Caption>
 </div>;
}

/* Memory picture shared by init-steps, self and courier. */
function Memory({title,fields,hot,note}:{title:string;fields:[string,string][];hot?:string;note?:string}){
 return <div className="oopv-object oopv-memory"><small>{title}</small>{fields.length===0?<span className="oopv-empty">{note}</span>:fields.map(([k,v])=><div key={k} className={hot===k?'is-hot-field':''}><Field name={k} value={v}/></div>)}</div>;
}

/* 5. Dog("Rex", 3) step by step: __new__ creates, __init__ fills. */
function InitSteps({language}:Props){
 const [step,setStep]=useState(0);
 const obj=pick(language,'объект №1','1-obyekt');
 const steps:{line:string;text:string;params:[string,string][];fields:[string,string][];hot?:string;rex?:boolean}[]=[
  {line:'rex = Dog("Rex", 3)',text:pick(language,'Python видит вызов класса `Dog(...)` — надо создать собаку.','Python `Dog(...)` klass chaqiruvini ko‘radi — it yaratish kerak.'),params:[],fields:[]},
  {line:'__new__',text:pick(language,'`__new__` (создатель) делает **пустой** объект. Мы этот метод не пишем — Python вызывает его сам.','`__new__` (yaratuvchi) **bo‘sh** obyekt yasaydi. Bu metodni biz yozmaymiz — Python uni o‘zi chaqiradi.'),params:[],fields:[]},
  {line:'def __init__(self, name, age):',text:pick(language,'Python сам вызывает `__init__`: `self` = объект №1, `name` = "Rex", `age` = 3.','Python `__init__` ni o‘zi chaqiradi: `self` = 1-obyekt, `name` = "Rex", `age` = 3.'),params:[['self',obj],['name','"Rex"'],['age','3']],fields:[]},
  {line:'self.name = name',text:pick(language,'`self.name = name` — имя записано **в объект**.','`self.name = name` — ism **obyektga** yozildi.'),params:[['self',obj],['name','"Rex"'],['age','3']],fields:[['name','"Rex"']],hot:'name'},
  {line:'self.age = age',text:pick(language,'`self.age = age` — возраст тоже в объекте.','`self.age = age` — yosh ham obyektda.'),params:[['self',obj],['name','"Rex"'],['age','3']],fields:[['name','"Rex"'],['age','3']],hot:'age'},
  {line:'rex = …',text:pick(language,'`__init__` закончился: параметры исчезли, а объект с данными попал в переменную `rex`.','`__init__` tugadi: parametrlar yo‘qoldi, ma’lumotli obyekt esa `rex` o‘zgaruvchisiga tushdi.'),params:[],fields:[['name','"Rex"'],['age','3']],rex:true},
 ];
 const s=steps[step];
 return <div className="oopv">
  <div className="oopv-stepbar"><span>{pick(language,'Шаг','Qadam')} {step+1} / {steps.length}</span><code>{s.line}</code></div>
  <div className="oopv-row">
   <div className={`oopv-params${s.params.length?'':' is-gone'}`}><small>{pick(language,'ПАРАМЕТРЫ __init__','__init__ PARAMETRLARI')}</small>{s.params.length?s.params.map(([k,v])=><Field key={k} name={k} value={v}/>):<span className="oopv-empty">{step<2?pick(language,'ещё не вызван','hali chaqirilmagan'):pick(language,'исчезли','yo‘qoldi')}</span>}</div>
   <div className="oopv-arrow"><ArrowRight size={26}/></div>
   {step===0?<div className="oopv-object is-ghost"><small>{pick(language,'ОБЪЕКТА ЕЩЁ НЕТ','HALI OBYEKT YO‘Q')}</small></div>:<div>{s.rex&&<div className="oopv-label">rex →</div>}<Memory title={obj} fields={s.fields} hot={s.hot} note={pick(language,'пусто','bo‘sh')}/></div>}
  </div>
  <Caption>{s.text}</Caption>
  <div className="oopv-nav"><button className="oopv-btn" disabled={step===0} onClick={()=>setStep(step-1)}><ArrowLeft size={16}/>{pick(language,'Назад','Orqaga')}</button><button className="oopv-btn" disabled={step===steps.length-1} onClick={()=>setStep(step+1)}>{pick(language,'Далее','Keyingi')}<ArrowRight size={16}/></button></div>
 </div>;
}

/* 6. self: the same line works for whichever object is being created. */
function Self({language}:Props){
 const dogs:[string,string,string][]=[['rex','Rex','3'],['spot','Spot','5']];
 const [i,setI]=useState(0);const [v,name,age]=dogs[i];
 return <div className="oopv">
  <div className="oopv-tabs" role="group">{dogs.map(([d,n,a],j)=><button key={d} aria-pressed={i===j} onClick={()=>setI(j)}><b><code>{d} = Dog("{n}", {a})</code></b></button>)}</div>
  <div className="oopv-row">
   <pre className="oopv-code oopv-self-code"><span>{'def __init__(self, name, age):\n'}</span><span className="is-on is-attr">{'    self.name = name\n'}</span><span className="is-on is-attr">{'    self.age = age'}</span></pre>
   <div className="oopv-arrow"><span className="oopv-self-tag">self = {v}</span><ArrowRight size={26}/></div>
   <div><div className="oopv-label">{v} →</div><Memory title={pick(language,`объект ${v}`,`${v} obyekti`)} fields={[['name',`"${name}"`],['age',age]]}/></div>
  </div>
  <Caption>{pick(language,`Код в классе один и тот же. Сейчас создаётся \`${v}\`, поэтому \`self\` — это \`${v}\`, и \`self.name = name\` работает как \`${v}.name = "${name}"\`.`,`Klassdagi kod bir xil. Hozir \`${v}\` yaratilmoqda, shuning uchun \`self\` — bu \`${v}\`, va \`self.name = name\` xuddi \`${v}.name = "${name}"\` kabi ishlaydi.`)}</Caption>
 </div>;
}

/* 7. Parameter (courier) vs attribute (parcel). */
function Courier({language}:Props){
 const [after,setAfter]=useState(false);
 return <div className="oopv">
  <div className="oopv-tabs" role="group"><button aria-pressed={!after} onClick={()=>setAfter(false)}><b>{pick(language,'Во время __init__','__init__ ishlayotganda')}</b></button><button aria-pressed={after} onClick={()=>setAfter(true)}><b>{pick(language,'После __init__','__init__ dan keyin')}</b></button></div>
  <div className="oopv-row">
   <div className={`oopv-params${after?' is-gone':''}`}><small>{pick(language,'ПАРАМЕТР · курьер','PARAMETR · kuryer')}</small><Package size={26} strokeWidth={1.4}/>{after?<span className="oopv-empty">{pick(language,'dog_name исчез','dog_name yo‘qoldi')}</span>:<Field name="dog_name" value='"Rex"'/>}</div>
   <div className="oopv-arrow"><code>self.name = dog_name</code><ArrowRight size={26}/></div>
   <Memory title={pick(language,'АТРИБУТ · посылка в объекте','ATRIBUT · obyektdagi posilka')} fields={[['name','"Rex"']]} hot={after?undefined:'name'}/>
  </div>
  <Caption>{after?pick(language,'`__init__` закончился: параметра `dog_name` больше нет, а `self.name` остался в объекте. Поэтому `Dog("Rex").name` выводит `Rex`.','`__init__` tugadi: `dog_name` parametri endi yo‘q, `self.name` esa obyektda qoldi. Shuning uchun `Dog("Rex").name` `Rex` ni chiqaradi.')
   :pick(language,'Параметр `dog_name` принёс значение `"Rex"`, и мы положили его в объект: `self.name = dog_name`.','`dog_name` parametri `"Rex"` qiymatini olib keldi va biz uni obyektga joyladik: `self.name = dog_name`.')}</Caption>
 </div>;
}

/* ---------- Lesson 02 ---------- */
function ClassAttr({language}:Props){
 const [school,setSchool]=useState('IT Academy'),[own,setOwn]=useState<string|null>(null),[query,setQuery]=useState<'a'|'b'|null>(null);
 const reset=()=>{setSchool('IT Academy');setOwn(null);setQuery(null)};
 const foundInObject=query==='a'&&own!==null;
 const result=query?(foundInObject?own:school):'';
 const caption=!query?pick(language,'Нажмите `print(a.school)` и посмотрите, где Python ищет атрибут. Потом измените школу двумя способами.','`print(a.school)` ni bosing va Python atributni qayerdan qidirishini ko‘ring. Keyin maktabni ikki usulda o‘zgartiring.')
  :foundInObject?pick(language,`У \`a\` есть **свой** \`school\` — Python нашёл его в объекте и дальше не ищет: \`${result}\`.`,`\`a\` da **o‘zining** \`school\` i bor — Python uni obyektda topdi va boshqa qidirmaydi: \`${result}\`.`)
  :pick(language,`В объекте \`${query}\` нет \`school\` → Python берёт его из класса \`Student\`: \`${result}\`.`,`\`${query}\` obyektida \`school\` yo‘q → Python uni \`Student\` klassidan oladi: \`${result}\`.`);
 return <div className="oopv">
  <div className="oopv-actions">
   <button className="oopv-btn small" onClick={()=>setQuery('a')}>print(a.school)</button>
   <button className="oopv-btn small" onClick={()=>setQuery('b')}>print(b.school)</button>
   <button className="oopv-btn small" onClick={()=>{setSchool('Python School');setQuery(null)}}>Student.school = "Python School"</button>
   <button className="oopv-btn small" onClick={()=>{setOwn('New School');setQuery(null)}}>a.school = "New School"</button>
  </div>
  <div className="oopv-stack">
   <div className={`oopv-class${query&&!foundInObject?' is-hit':''}`}><small>{pick(language,'КЛАСС','KLASS')}</small><strong>Student</strong><Field name="school" value={`"${school}"`}/></div>
   <div className="oopv-objects two">{(['a','b'] as const).map(v=><div key={v} className={`oopv-object${query===v?(v==='a'&&foundInObject?' is-hit':' is-miss'):''}`}><small>{pick(language,'ОБЪЕКТ','OBYEKT')} {v}</small><Field name="name" value={v==='a'?'"Madina"':'"Timur"'}/>{v==='a'&&own!==null?<Field name="school" value={`"${own}"`}/>:<span className="oopv-empty">{pick(language,'своего school нет','o‘z school i yo‘q')}</span>}</div>)}</div>
  </div>
  {query&&<div className="oopv-result">{`>>> ${result}`}</div>}
  <Caption>{caption}</Caption>
  <button className="oopv-reset" onClick={reset}><RotateCcw size={14}/>{pick(language,'Сначала','Boshidan')}</button>
 </div>;
}

function SharedList({language}:Props){
 const [mode,setMode]=useState<'class'|'init'>('class'),[count,setCount]=useState(0);
 const fives=Array(count).fill('5').join(', ');
 const list=(v:string)=>`[${v}]`;
 return <div className="oopv">
  <div className="oopv-tabs" role="group"><button aria-pressed={mode==='class'} onClick={()=>{setMode('class');setCount(0)}}><b>{pick(language,'grades = [] в классе','grades = [] klassda')}</b><span>{pick(language,'ошибка','xato')}</span></button><button aria-pressed={mode==='init'} onClick={()=>{setMode('init');setCount(0)}}><b>{pick(language,'self.grades = [] в __init__','__init__ da self.grades = []')}</b><span>{pick(language,'правильно','to‘g‘ri')}</span></button></div>
  <div className="oopv-actions"><button className="oopv-btn small" onClick={()=>setCount(Math.min(count+1,3))}>a.grades.append(5)</button></div>
  {mode==='class'?<div className="oopv-stack">
   <div className="oopv-class is-hit"><small>{pick(language,'КЛАСС Student · один список','Student KLASSI · bitta ro‘yxat')}</small><code className="oopv-list">grades = {list(fives)}</code></div>
   <div className="oopv-objects two">{['a','b'].map(v=><div key={v} className="oopv-object"><small>{pick(language,'ОБЪЕКТ','OBYEKT')} {v}</small><span>{v}.grades → <b>{pick(language,'общий список','umumiy ro‘yxat')}</b></span><code className="oopv-list">{list(fives)}</code></div>)}</div>
  </div>:<div className="oopv-objects two">{['a','b'].map(v=><div key={v} className="oopv-object"><small>{pick(language,'ОБЪЕКТ','OBYEKT')} {v}</small><span>{pick(language,'свой список','o‘z ro‘yxati')}</span><code className="oopv-list">grades = {list(v==='a'?fives:'')}</code></div>)}</div>}
  <Caption>{mode==='class'?pick(language,'Список один на всех: оценка Мадины появилась и у Тимура. `a.grades is b.grades` → `True`.','Ro‘yxat hammaga bitta: Madinaning bahosi Timurda ham paydo bo‘ldi. `a.grades is b.grades` → `True`.'):pick(language,'У каждого свой список: оценка попала только в `a`. `a.grades is b.grades` → `False`.','Har birida o‘z ro‘yxati: baho faqat `a` ga tushdi. `a.grades is b.grades` → `False`.')}</Caption>
 </div>;
}

function MethodSelf({language}:Props){
 const [bat,setBat]=useState<[number,number]>([80,50]),[last,setLast]=useState<{i:number;ok:boolean}|null>(null);
 const names=['p1','p2'],brands=['Samsung','iPhone'];
 const call=(i:number)=>{const b=[...bat] as [number,number];const ok=b[i]>=20;if(ok)b[i]-=20;setBat(b);setLast({i,ok})};
 return <div className="oopv">
  <div className="oopv-actions">{names.map((n,i)=><button key={n} className="oopv-btn small" onClick={()=>call(i)}>{n}.call(10)</button>)}<button className="oopv-btn small" onClick={()=>{setBat([80,50]);setLast(null)}}><RotateCcw size={13}/></button></div>
  {last&&<div className="oopv-stepbar"><code>{names[last.i]}.call(10)</code><ArrowRight size={16}/><code>Phone.call(self={names[last.i]}, minutes=10)</code></div>}
  <div className="oopv-objects two">{names.map((n,i)=><div key={n} className={`oopv-object${last?.i===i?' is-hot':''}`}><small>{pick(language,'ОБЪЕКТ','OBYEKT')} · {n}</small><Smartphone size={26} strokeWidth={1.4}/><Field name="brand" value={`"${brands[i]}"`}/><Field name="battery" value={String(bat[i])}/><span className="oopv-battery"><span style={{width:`${bat[i]}%`}}/></span></div>)}</div>
  <Caption>{!last?pick(language,'Метод `call` в классе один. Вызовите его у разных телефонов — `self` каждый раз будет тем телефоном, у которого вызвали.','`call` metodi klassda bitta. Uni turli telefonlarda chaqiring — `self` har safar chaqirilgan telefon bo‘ladi.')
   :last.ok?pick(language,`\`self\` = \`${names[last.i]}\`: заряд уменьшился только у него.`,`\`self\` = \`${names[last.i]}\`: zaryad faqat unda kamaydi.`)
   :pick(language,`У \`${names[last.i]}\` меньше 20% — \`Low battery\`, заряд не меняется.`,`\`${names[last.i]}\` da 20% dan kam — \`Low battery\`, zaryad o‘zgarmaydi.`)}</Caption>
 </div>;
}

function ReturnPrint({language}:Props){
 const [mode,setMode]=useState<'print'|'return'>('print');
 const p=mode==='print';
 return <div className="oopv">
  <div className="oopv-tabs" role="group"><button aria-pressed={p} onClick={()=>setMode('print')}><b>print(...)</b><span>{pick(language,'показывает','ko‘rsatadi')}</span></button><button aria-pressed={!p} onClick={()=>setMode('return')}><b>return ...</b><span>{pick(language,'возвращает','qaytaradi')}</span></button></div>
  <div className="oopv-row three">
   <div className="oopv-box"><small>{pick(language,'МЕТОД','METOD')}</small><code>{p?'area_print()':'area()'}</code><code>{p?'print(3 * 4)':'return 3 * 4'}</code></div>
   <div className="oopv-arrow"><ArrowRight size={26}/></div>
   <div className="oopv-stack">
    <div className="oopv-screen"><small>{pick(language,'ЭКРАН','EKRAN')}</small><code>{p?'12':pick(language,'(пусто)','(bo‘sh)')}</code></div>
    <div className="oopv-box"><small>{pick(language,'ПЕРЕМЕННАЯ','O‘ZGARUVCHI')}</small><code>x = {p?'None':'12'}</code><code className={p?'oopv-bad':'oopv-good'}>{p?'x + 4 → TypeError':'x + 4 → 16'}</code></div>
   </div>
  </div>
  <Caption>{p?pick(language,'`print` показал 12 на экране, но в переменную пришло `None`. Считать с ним дальше нельзя.','`print` ekranda 12 ni ko‘rsatdi, lekin o‘zgaruvchiga `None` keldi. U bilan keyin hisoblab bo‘lmaydi.'):pick(language,'`return` отдал 12 в переменную. Его можно сложить, сравнить или напечатать позже.','`return` 12 ni o‘zgaruvchiga berdi. Uni keyin qo‘shish, solishtirish yoki chop etish mumkin.')}</Caption>
 </div>;
}

/* ---------- Lesson 03 ---------- */
function StrToggle({language}:Props){
 const [on,setOn]=useState(false);
 return <div className="oopv">
  <div className="oopv-tabs" role="group"><button aria-pressed={!on} onClick={()=>setOn(false)}><b>{pick(language,'Без __str__','__str__ siz')}</b></button><button aria-pressed={on} onClick={()=>setOn(true)}><b>{pick(language,'С __str__','__str__ bilan')}</b></button></div>
  <pre className="oopv-code">{'class Book:\n    def __init__(self, title, author):\n        self.title = title\n        self.author = author\n'}{on&&<span className="is-on is-method">{'\n    def __str__(self):\n        return f"«{self.title}», {self.author}"\n'}</span>}{'\nb = Book("Big Book", "Ben")\nprint(b)'}</pre>
  <div className="oopv-screen"><small>{pick(language,'ЭКРАН','EKRAN')}</small><code>{on?'«Big Book», Ben':'<__main__.Book object at 0x7f3a2c1d0e50>'}</code></div>
  <Caption>{on?pick(language,'`print(b)` вызвал `__str__` и напечатал то, что метод вернул.','`print(b)` `__str__` ni chaqirdi va metod qaytargan matnni chiqardi.'):pick(language,'Без `__str__` Python печатает имя класса и адрес в памяти — для человека бесполезно.','`__str__` siz Python klass nomi va xotiradagi manzilni chiqaradi — odam uchun foydasiz.')}</Caption>
 </div>;
}

function HasIs({language}:Props){
 const pairs:[string,string,'has'|'is'][]=[['Playlist','Song','has'],['Dog','Animal','is'],['Cart','Product','has'],['PhysicalProduct','Product','is'],['Car','Engine','has']];
 const [answers,setAnswers]=useState<Record<number,'has'|'is'>>({});
 const done=Object.keys(answers).length,right=pairs.filter((p,i)=>answers[i]===p[2]).length;
 const word=(k:'has'|'is')=>k==='has'?pick(language,'имеет','ega'):pick(language,'является','hisoblanadi');
 return <div className="oopv">
  <div className="oopv-pairs">{pairs.map(([a,b,k],i)=><div key={i} className={`oopv-pair${answers[i]?(answers[i]===k?' is-right':' is-wrong'):''}`}>
   <code>{a}</code><span className="oopv-pair-q">…</span><code>{b}</code>
   <div className="oopv-pair-btns">{(['has','is'] as const).map(x=><button key={x} aria-pressed={answers[i]===x} onClick={()=>setAnswers(a=>({...a,[i]:x}))}>{word(x)}</button>)}</div>
   {answers[i]&&<span className="oopv-pair-note">{answers[i]===k?'✓':'✗'} {k==='has'?pick(language,'композиция: хранит в атрибуте','kompozitsiya: atributda saqlaydi'):pick(language,'наследование: class '+a+'('+b+')','vorislik: class '+a+'('+b+')')}</span>}
  </div>)}</div>
  <Caption>{done<pairs.length?pick(language,'Для каждой пары выберите: первый класс **имеет** второй или **является** им?','Har bir juftlik uchun tanlang: birinchi klass ikkinchisiga **ega** yoki u **hisoblanadimi**?'):pick(language,`Верно ${right} из ${pairs.length}. «Имеет» — объект внутри атрибута, «является» — наследование.`,`${pairs.length} tadan ${right} tasi to‘g‘ri. «Ega» — atribut ichidagi obyekt, «hisoblanadi» — vorislik.`)}</Caption>
 </div>;
}

function PriceGuard({language}:Props){
 const [price,setPrice]=useState(10000),[last,setLast]=useState<number|null>(null);
 const bad=last!==null&&last<=0;
 return <div className="oopv">
  <div className="oopv-actions">{[12000,0,-5,8000].map(v=><button key={v} className="oopv-btn small" onClick={()=>{setLast(v);if(v>0)setPrice(v)}}>p.set_price({v})</button>)}</div>
  <div className="oopv-row three">
   <div className={`oopv-box${last===null?'':bad?' is-bad':' is-good'}`}><small>{pick(language,'ПРОВЕРКА','TEKSHIRUV')}</small><code>if price &lt;= 0:</code>{last!==null&&<code>{last} &lt;= 0 → {bad?'True':'False'}</code>}<code className={bad?'oopv-bad':''}>{bad?'raise ValueError':'self.price = price'}</code></div>
   <div className="oopv-arrow"><ArrowRight size={26}/></div>
   <div className="oopv-object"><small>{pick(language,'ОБЪЕКТ','OBYEKT')} p</small><Field name="name" value='"Book"'/><div className={last!==null&&!bad?'is-hot-field':''}><Field name="price" value={String(price)}/></div></div>
  </div>
  <Caption>{last===null?pick(language,'Попробуйте разные цены. Проверка стоит **до** записи.','Turli narxlarni sinang. Tekshiruv yozishdan **oldin** turadi.'):bad?pick(language,`\`${last}\` не прошло проверку: \`ValueError\`, цена осталась ${price}.`,`\`${last}\` tekshiruvdan o‘tmadi: \`ValueError\`, narx ${price} bo‘lib qoldi.`):pick(language,`\`${last}\` прошло проверку и записано в \`self.price\`.`,`\`${last}\` tekshiruvdan o‘tdi va \`self.price\` ga yozildi.`)}</Caption>
 </div>;
}

/* ---------- Lesson 04 ---------- */
function MethodLookup({language}:Props){
 const classes:Record<string,{parent:string|null;methods:string[]}>={Animal:{parent:null,methods:['__init__','sleep']},Dog:{parent:'Animal',methods:['bark']},Cat:{parent:'Animal',methods:[]}};
 const objs:[string,string][]=[['rex','Dog'],['murka','Cat']];
 const [obj,setObj]=useState(0),[method,setMethod]=useState('sleep');
 const chain:string[]=[];let c:string|null=objs[obj][1];while(c){chain.push(c);c=classes[c].parent}
 const found=chain.find(k=>classes[k].methods.includes(method));
 return <div className="oopv">
  <div className="oopv-actions">{objs.map(([o,k],i)=><button key={o} className={`oopv-btn small${obj===i?' is-on':''}`} onClick={()=>setObj(i)}>{o} = {k}(...)</button>)}</div>
  <div className="oopv-actions">{['sleep','bark'].map(m=><button key={m} className={`oopv-btn small${method===m?' is-on':''}`} onClick={()=>setMethod(m)}>{objs[obj][0]}.{m}()</button>)}</div>
  <div className="oopv-chain">{chain.map((k,i)=>{const hit=k===found,passed=!found||chain.indexOf(found)>i;return <div key={k} className="oopv-chain-step"><div className={`oopv-class${hit?' is-hit':passed?' is-miss':''}`}><small>{i===0?pick(language,'КЛАСС ОБЪЕКТА','OBYEKT KLASSI'):pick(language,'РОДИТЕЛЬ','OTA-KLASS')}</small><strong>{k}</strong><code>{classes[k].methods.join(', ')||'pass'}</code></div>{i<chain.length-1&&<ArrowRight size={22}/>}</div>})}{!found&&<div className="oopv-chain-step"><ArrowRight size={22}/><div className="oopv-box is-bad"><code>AttributeError</code></div></div>}</div>
  <Caption>{found?pick(language,`Python ищет \`${method}\` сначала в \`${chain[0]}\`${found!==chain[0]?`, не находит и идёт к родителю \`${found}\` — там нашёл`:' — и сразу находит'}.`,`Python \`${method}\` ni avval \`${chain[0]}\` da qidiradi${found!==chain[0]?`, topmaydi va ota-klass \`${found}\` ga o‘tadi — u yerda topdi`:' — va darhol topadi'}.`):pick(language,`\`${method}\` нет ни в \`${chain[0]}\`, ни в \`Animal\` → \`AttributeError\`. Наследники не берут методы друг у друга.`,`\`${method}\` na \`${chain[0]}\` da, na \`Animal\` da bor → \`AttributeError\`. Vorislar bir-biridan metod olmaydi.`)}</Caption>
 </div>;
}

function SuperSteps({language}:Props){
 const [step,setStep]=useState(0);
 const steps:{where:string;line:string;fields:[string,string][];hot?:string;text:string}[]=[
  {where:'Dog.__init__',line:'d = Dog("Rex", 3, "shepherd")',fields:[],text:pick(language,'Python создал пустой объект и запустил `Dog.__init__` с `name`, `age`, `breed`.','Python bo‘sh obyekt yaratdi va `Dog.__init__` ni `name`, `age`, `breed` bilan ishga tushirdi.')},
  {where:'Animal.__init__',line:'super().__init__(name, age)',fields:[['name','"Rex"'],['age','3']],hot:'age',text:pick(language,'`super().__init__` передаёт работу родителю: `Animal.__init__` записывает `name` и `age` **в тот же объект**.','`super().__init__` ishni ota-klassga beradi: `Animal.__init__` `name` va `age` ni **o‘sha obyektga** yozadi.')},
  {where:'Dog.__init__',line:'self.breed = breed',fields:[['name','"Rex"'],['age','3'],['breed','"shepherd"']],hot:'breed',text:pick(language,'Вернулись в `Dog.__init__` и дописали своё: `breed`.','`Dog.__init__` ga qaytdik va o‘zinikini qo‘shdik: `breed`.')},
  {where:'d',line:'print(d.name, d.age, d.breed)',fields:[['name','"Rex"'],['age','3'],['breed','"shepherd"']],text:pick(language,'Один объект `d` — все три атрибута. Второго животного `super()` не создал.','Bitta `d` obyekti — uchala atribut. `super()` ikkinchi hayvon yaratmadi.')},
 ];
 const s=steps[step];
 return <div className="oopv">
  <div className="oopv-stepbar"><span>{pick(language,'Шаг','Qadam')} {step+1} / {steps.length}</span><code>{s.line}</code></div>
  <div className="oopv-row three">
   <div className="oopv-stack">{['Dog.__init__','Animal.__init__'].map(w=><div key={w} className={`oopv-class${s.where===w?' is-hit':''}`}><strong>{w}</strong></div>)}</div>
   <div className="oopv-arrow"><ArrowRight size={26}/></div>
   <Memory title={pick(language,'объект d','d obyekti')} fields={s.fields} hot={s.hot} note={pick(language,'пусто','bo‘sh')}/>
  </div>
  <Caption>{s.text}</Caption>
  <div className="oopv-nav"><button className="oopv-btn" disabled={step===0} onClick={()=>setStep(step-1)}><ArrowLeft size={16}/>{pick(language,'Назад','Orqaga')}</button><button className="oopv-btn" disabled={step===steps.length-1} onClick={()=>setStep(step+1)}>{pick(language,'Далее','Keyingi')}<ArrowRight size={16}/></button></div>
 </div>;
}

function PolyLoop({language}:Props){
 const base:[string,string,string][]=[['Dog','Bob','Woof!'],['Cat','Mia','Meow!'],['Fish','Nemo','...']];
 const [cow,setCow]=useState(false),[shown,setShown]=useState(0);
 const animals=cow?[...base,['Cow','Daisy','Moo!'] as [string,string,string]]:base;
 return <div className="oopv">
  <div className="oopv-actions"><button className="oopv-btn small" onClick={()=>setShown(Math.min(shown+1,animals.length))}>{pick(language,'Следующий шаг цикла','Siklning keyingi qadami')}</button><button className="oopv-btn small" disabled={cow} onClick={()=>{setCow(true);setShown(0)}}><Plus size={13}/>class Cow(Animal)</button><button className="oopv-btn small" onClick={()=>{setCow(false);setShown(0)}}><RotateCcw size={13}/></button></div>
  <pre className="oopv-code"><span className="is-on is-method">{'for animal in animals:\n    print(animal.name, animal.speak())'}</span></pre>
  <div className="oopv-objects">{animals.map(([k,n,s],i)=><div key={k} className={`oopv-object${i===shown-1?' is-hot':''}`}><small>{k}</small><strong className="oopv-object-name">{n}</strong><code>{i<shown?`→ ${n} ${s}`:'speak() ?'}</code>{k==='Fish'&&i<shown&&<span className="oopv-empty">{pick(language,'метод от Animal','Animal metodi')}</span>}</div>)}</div>
  <Caption>{cow?pick(language,'Добавили `Cow` — код цикла не изменился ни на букву.','`Cow` qo‘shildi — sikl kodi bir harf ham o‘zgarmadi.'):pick(language,'Цикл каждый раз пишет одно и то же `animal.speak()`, а каждый объект отвечает по-своему.','Sikl har safar bir xil `animal.speak()` ni yozadi, har bir obyekt esa o‘zicha javob beradi.')}</Caption>
 </div>;
}

/* ---------- Lesson 05 ---------- */
function ClassesMap({language}:Props){
 const info:Record<string,[string,string]>={
  Product:['`name`, `price`, `set_price()` с проверкой, `__str__`, `delivery_cost()` = 0.','`name`, `price`, tekshiruvli `set_price()`, `__str__`, `delivery_cost()` = 0.'],
  PhysicalProduct:['**Является** `Product`. Добавляет `weight_kg`, доставка 5000.','`Product` **hisoblanadi**. `weight_kg` qo‘shadi, yetkazish 5000.'],
  DigitalProduct:['**Является** `Product`. Своего `__init__` нет, доставка 0.','`Product` **hisoblanadi**. O‘z `__init__` i yo‘q, yetkazish 0.'],
  Cart:['**Имеет** товары: список `(product, quantity)`, `add()`, `total()`, `show()`.','Mahsulotlarga **ega**: `(product, quantity)` ro‘yxati, `add()`, `total()`, `show()`.'],
 };
 const [active,setActive]=useState('Product');
 const btn=(k:string)=><button className={`oopv-class oopv-map-btn${active===k?' is-hit':''}`} onClick={()=>setActive(k)}><strong>{k}</strong></button>;
 return <div className="oopv">
  <div className="oopv-map">
   <div className="oopv-map-left">{btn('Product')}<div className="oopv-map-label">↑ {pick(language,'является','hisoblanadi')}</div><div className="oopv-map-kids">{btn('PhysicalProduct')}{btn('DigitalProduct')}</div></div>
   <div className="oopv-map-mid"><span>← {pick(language,'имеет','ega')}</span></div>
   {btn('Cart')}
  </div>
  <Caption>{`**${active}**: `+info[active][language==='ru'?0:1]}</Caption>
 </div>;
}

function CartDemo({language}:Props){
 type Row={name:string;price:number;qty:number;delivery:number};
 const [rows,setRows]=useState<Row[]>([]);
 const add=(r:Row)=>setRows([...rows,r]);
 const total=rows.reduce((s,r)=>s+r.price*r.qty+r.delivery,0);
 return <div className="oopv">
  <div className="oopv-actions">
   <button className="oopv-btn small" onClick={()=>add({name:'Book',price:10000,qty:2,delivery:5000})}>cart.add(book, 2)</button>
   <button className="oopv-btn small" onClick={()=>add({name:'Book',price:10000,qty:1,delivery:5000})}>cart.add(book)</button>
   <button className="oopv-btn small" onClick={()=>add({name:'Course',price:30000,qty:1,delivery:0})}>cart.add(course)</button>
   <button className="oopv-btn small" onClick={()=>setRows([])}><RotateCcw size={13}/></button>
  </div>
  <table className="oopv-table"><thead><tr><th>{pick(language,'Строка','Qator')}</th><th>price × quantity</th><th>delivery_cost()</th><th>{pick(language,'Итого строки','Qator jami')}</th></tr></thead>
   <tbody>{rows.length===0?<tr><td colSpan={4} className="oopv-empty">Cart is empty</td></tr>:rows.map((r,i)=><tr key={i}><td>{i+1}. {r.name}</td><td>{r.price} × {r.qty}</td><td>{r.delivery}</td><td><b>{r.price*r.qty+r.delivery}</b></td></tr>)}</tbody></table>
  <div className="oopv-result">cart.total() → {total}</div>
  <Caption>{rows.length===0?pick(language,'Соберите корзину из примера: `add(book, 2)` и `add(course)` — должно получиться 55000.','Misoldagi savatni yig‘ing: `add(book, 2)` va `add(course)` — 55000 chiqishi kerak.'):pick(language,'Доставка считается **один раз за строку**, а не за каждую книгу. Сравните `add(book, 2)` и два раза `add(book)`.','Yetkazish har bir kitob uchun emas, **har bir qator uchun bir marta** hisoblanadi. `add(book, 2)` va ikki marta `add(book)` ni solishtiring.')}</Caption>
 </div>;
}

export function OopVisual({kind,language}:{kind:OopVisualKind;language:Language}){
 switch(kind){
  case 'objects':return <Objects language={language}/>;
  case 'principles':return <Principles language={language}/>;
  case 'class-object':return <ClassObject language={language}/>;
  case 'vocab':return <Vocab language={language}/>;
  case 'init-steps':return <InitSteps language={language}/>;
  case 'self':return <Self language={language}/>;
  case 'courier':return <Courier language={language}/>;
  case 'class-attr':return <ClassAttr language={language}/>;
  case 'shared-list':return <SharedList language={language}/>;
  case 'method-self':return <MethodSelf language={language}/>;
  case 'return-print':return <ReturnPrint language={language}/>;
  case 'str-toggle':return <StrToggle language={language}/>;
  case 'has-is':return <HasIs language={language}/>;
  case 'price-guard':return <PriceGuard language={language}/>;
  case 'method-lookup':return <MethodLookup language={language}/>;
  case 'super-steps':return <SuperSteps language={language}/>;
  case 'poly-loop':return <PolyLoop language={language}/>;
  case 'classes-map':return <ClassesMap language={language}/>;
  case 'cart':return <CartDemo language={language}/>;
 }
}
