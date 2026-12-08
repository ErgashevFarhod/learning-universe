import {useEffect,useState} from 'react';
import {Play,Pause,ArrowRight,RotateCcw,Globe,Route,Braces,Send,FileCode2,Folder,Database} from 'lucide-react';
import {Code} from './LessonView';
import type {Language} from './worlds';
import {DjangoCourseTrace,type DjangoTraceKind} from './DjangoCourseTrace';
import {resolveTutorialPath} from './djangoLabModel';
export type DjangoFile={name:string;code:string;initial_code:string;ru:string;uz:string};
type PilotLab = 'request'|'workspace'|'routing'|'relations'|'mtv';
export type DjangoLabKind = PilotLab | DjangoTraceKind;
type LabProps = {kind:DjangoLabKind;files?:DjangoFile[];language:Language;paused?:boolean};
export function DjangoLab({kind,...props}:LabProps) {
 switch(kind) {
  case 'table-keys': case 'migration': case 'ownership': case 'pages':
   return <DjangoCourseTrace key={kind} kind={kind} language={props.language}/>;
  default: return <DjangoPilotLab {...props} kind={kind}/>;
 }
}
function useSteps(last:number,paused:boolean){
 const [step,setStep]=useState(0),[playing,setPlaying]=useState(false);
 useEffect(()=>{if(!playing||paused)return;if(step>=last){setPlaying(false);return}const t=setTimeout(()=>setStep(s=>Math.min(s+1,last)),1600);return()=>clearTimeout(t)},[step,playing,last,paused]);
 useEffect(()=>{const stop=()=>{if(document.hidden)setPlaying(false)};document.addEventListener('visibilitychange',stop);return()=>document.removeEventListener('visibilitychange',stop)},[]);
 const go=(n:number)=>{setPlaying(false);setStep(n)};
 return {step,playing,go,toggle:()=>{if(step===last)setStep(0);setPlaying(v=>!v)}};
}
function DjangoPilotLab({kind,files=[],language,paused=false}:Omit<LabProps,'kind'>&{kind:PilotLab}){
 const ru=language==='ru',last=kind==='workspace'?4:kind==='mtv'?5:3;const {step,playing,go,toggle}=useSteps(last,paused);
 const [path,setPath]=useState('/blog/'),[submitted,setSubmitted]=useState('/blog/'),[selected,setSelected]=useState('manage.py'),[category,setCategory]=useState(2);
 const result=resolveTutorialPath(submitted),routing=kind==='routing';
 const controls=<div className="dj-lab-controls"><button onClick={()=>go(0)} aria-label={ru?'Начать схему заново':'Sxemani qayta boshlash'}><RotateCcw size={16}/></button><button onClick={toggle} disabled={paused}>{playing?<Pause size={16}/>:<Play size={16}/>} {ru?(playing?'Пауза':'Проиграть'):playing?'Pauza':'Ijro etish'}</button><button onClick={()=>go(Math.min(step+1,last))} disabled={step===last}>{ru?'Следующий шаг':'Keyingi qadam'}<ArrowRight size={16}/></button></div>;
 if(kind==='mtv'){
  const labels=ru?['Браузер','URLconf','View','Model','Template','Ответ']:['Brauzer','URLconf','View','Model','Template','Javob'];
  const text=ru?[
   'Пользователь просит страницу статьи. Браузер отправляет GET, а не запускает Python-класс у себя.',
   'Маршрут выбирает обработчик. Пока выбираем действие, а не читаем таблицы.',
   'View координирует работу: какие данные нужны и какой ответ показать.',
   'Model и ORM помогают получить данные. Это обращение инициирует view; не каждый ответ требует базы.',
   'Template получает готовые значения и формирует HTML. HTML описывает страницу, а не хранит записи базы.',
   'View возвращает HTTP-ответ, браузер отображает HTML. Для простого HttpResponse шаги Model и Template можно пропустить.',
  ]:[
   'Foydalanuvchi maqola sahifasini so‘raydi. Brauzer GET yuboradi, Python klassini o‘zida bajarmaydi.',
   'Marshrut ishlovchini tanlaydi. Hozir amal tanlanadi, jadvallar hali o‘qilmaydi.',
   'View ishni muvofiqlashtiradi: qaysi ma’lumot kerak va qanday javob ko‘rsatiladi.',
   'Model va ORM ma’lumot olishga yordam beradi. View murojaatni boshlaydi; har javobga baza shart emas.',
   'Template tayyor qiymatlarni olib HTML yaratadi. HTML sahifani tasvirlaydi, baza yozuvlarini saqlamaydi.',
   'View HTTP javobini qaytaradi, brauzer HTMLni ko‘rsatadi. Oddiy HttpResponse uchun Model va Template qadamlari kerak bo‘lmasligi mumkin.',
  ];
  return <section className="dj-lab"><div className="dj-lab-heading"><Globe size={20}/><span>{ru?'Вся картина: будущая страница с данными':'Butun manzara: kelajakdagi ma’lumotli sahifa'}</span></div><div className="dj-flow dj-flow-six" data-step={step}>{labels.map((label,i)=><button key={label} aria-label={label} className={`${step>=i?'dj-flow-reached':''} ${step===i?'dj-flow-active':''}`} aria-current={step===i?'step':undefined} onClick={()=>go(i)}><strong>{label}</strong><small>{['GET','path','request','data','HTML','200'][i]}</small></button>)}</div><div className="dj-trace" aria-live="polite"><p>{text[step]}</p><div className="dj-browser-result"><small>{labels[step]}</small><strong>{['/blog/1/','blog → detail','detail(request, post_id=1)','{title: "Hello Django"}','<h1>Hello Django</h1>','Hello Django'][step]}</strong></div></div>{controls}<small className="dj-lab-caption">{ru?'Предпросмотр архитектуры. Модели и шаблоны будем писать в следующих уроках, сейчас прослеживаем обязанности.':'Arxitektura bilan oldindan tanishuv. Model va shablonlarni keyingi darslarda yozamiz, hozir vazifalarni kuzatamiz.'}</small></section>;
 }
 if(kind==='relations'){
  const categories=[{id:1,name:'Python'},{id:2,name:'Django'}],posts=[{id:10,title:'Classes',category_id:1},{id:11,title:'First request',category_id:2},{id:12,title:'Routes',category_id:2}];
  return <section className="dj-lab dj-relations"><div className="dj-lab-heading"><Database size={20}/><span>{ru?'Предпросмотр: данные связаны ключом':'Oldinga qarash: ma’lumot kalit bilan bog‘langan'}</span></div><div className="dj-relation-tables"><div><h4>Category</h4><table><thead><tr><th>id</th><th>name</th></tr></thead><tbody>{categories.map(c=><tr key={c.id} className={category===c.id?'dj-row-active':''}><td>{c.id}</td><td><button aria-pressed={category===c.id} onClick={()=>setCategory(c.id)}>{c.name}</button></td></tr>)}</tbody></table></div><div className="dj-key-link" aria-hidden="true">id <span>⟷</span> category_id</div><div><h4>Post</h4><table><thead><tr><th>id</th><th>title</th><th>category_id</th></tr></thead><tbody>{posts.map(p=><tr key={p.id} className={category===p.category_id?'dj-row-active':''}><td>{p.id}</td><td>{p.title}</td><td>{p.category_id}</td></tr>)}</tbody></table></div></div><div className="dj-matched-cards" aria-live="polite">{posts.filter(p=>p.category_id===category).map(p=><article key={p.id}><small>{categories.find(c=>c.id===category)?.name}</small><strong>{p.title}</strong></article>)}</div><p>{ru?'Выделяем совпадающие ключи. Таблицы остаются раздельными; карточка собирает нужные значения. Модели и ORM — позже.':'Mos kalitlar ajratiladi. Jadvallar alohida qoladi; kartochka kerakli qiymatlarni oladi. Model va ORM keyin o‘rganiladi.'}</p></section>;
 }
 if(kind==='workspace'){
  const phases=ru?['Пустая папка','Окружение','Проект','Приложение','Связь']:['Bo‘sh papka','Muhit','Loyiha','Ilova','Bog‘lanish'];
  const visible=files.filter(f=>(step>=3||step>=2&&f.name!=='blog/urls.py'&&!f.name.startsWith('blog/'))&&(f.name!=='blog/urls.py'||step>=4));
  const active=visible.find(f=>f.name===selected)||visible[0];
  return <section className="dj-lab"><div className="dj-lab-heading"><Folder size={20}/><span>{ru?'Как растёт проект':'Loyiha qanday o‘sadi'}</span></div><div className="dj-phase-tabs">{phases.map((label,i)=><button key={label} aria-pressed={step===i} onClick={()=>go(i)}>{label}</button>)}</div><div className="dj-workspace"><div className="dj-file-tree"><strong>learning_blog/</strong>{step>=1&&<span className="dj-venv">.venv/</span>}{visible.map(f=><button key={f.name} className={active?.name===f.name?'dj-file-active':''} onClick={()=>setSelected(f.name)}><FileCode2 size={13}/>{f.name}</button>)}</div><div className="dj-file-code">{active?<><p>{active[language]}</p><Code code={step<4&&active.initial_code?active.initial_code:active.code} label={active.name} language={language}/></>:<p>{ru?'Нажмите «Окружение», затем «Проект». Здесь появятся файлы. Это карта действий, а не создание файлов на компьютере.':'«Muhit», keyin «Loyiha»ni bosing. Shu yerda fayllar paydo bo‘ladi. Bu amallar xaritasi; kompyuterda fayl yaratmaydi.'}</p>}</div></div>{controls}</section>;
 }
 const labels=ru?['Браузер','Маршрут','View','Ответ']:['Brauzer','Marshrut','View','Javob'];const icons=[Globe,Route,Braces,Send];
 const codeFile=step===1?(routing?'blog/urls.py':'config/urls.py'):step===2?'blog/views.py':null;const file=files.find(f=>f.name===codeFile);
 const details=ru?[
  `Браузер отправляет GET ${submitted}. HTML ещё не получен.`,
  result.reason==='redirect'?`Путь без конечного /: обычный CommonMiddleware перенаправит на ${result.body}.`:submitted.startsWith('/blog/')?`config/urls.py передаёт остаток «${submitted.slice(6)||'пусто'}» в blog/urls.py. Проверяем path по порядку.`:'Префикс blog/ не совпал. View приложения не выбирается.',
  result.view?`Вызывается ${result.view}(request${result.id!==null?`, post_id=${result.id}`:''}). ${result.reason==='data'?'Номер подходит, но статьи в словаре нет: Http404.':'Функция возвращает HttpResponse.'}`:'Для этого пути view не вызывается. Проверьте маршрут или перенаправление.',
  `Сервер возвращает ${result.status}. ${result.status===200?'Браузер показывает содержимое ответа.':result.status===301?'Новый адрес указан в ответе, браузер может сделать следующий запрос.':'404 — тоже ответ сервера, а не отсутствие соединения.'}`,
 ]:[
  `Brauzer GET ${submitted} yuboradi. HTML hali olinmagan.`,
  result.reason==='redirect'?`Oxirgi / yo‘q: odatiy CommonMiddleware ${result.body} ga yo‘naltiradi.`:submitted.startsWith('/blog/')?`config/urls.py «${submitted.slice(6)||'bo‘sh'}» qoldig‘ini blog/urls.py ga beradi. pathlar tartib bilan tekshiriladi.`:'blog/ prefiksi mos emas. Ilova viewingiz tanlanmaydi.',
  result.view?`${result.view}(request${result.id!==null?`, post_id=${result.id}`:''}) chaqiriladi. ${result.reason==='data'?'Raqam mos, lekin lug‘atda maqola yo‘q: Http404.':'Funksiya HttpResponse qaytaradi.'}`:'Bu yo‘lda view chaqirilmaydi. Marshrut yoki yo‘naltirishni tekshiring.',
  `Server ${result.status} qaytaradi. ${result.status===200?'Brauzer javob mazmunini ko‘rsatadi.':result.status===301?'Javob yangi manzilni beradi, brauzer keyingi so‘rovni yuborishi mumkin.':'404 ham server javobi; ulanish yo‘qligi emas.'}`,
 ];
 return <section className="dj-lab"><div className="dj-lab-heading"><Route size={20}/><span>{routing?(ru?'Лаборатория маршрута':'Marshrut laboratoriyasi'):(ru?'Модель запроса и ответа':'So‘rov va javob modeli')}</span></div>
 {routing?<form className="dj-route-form" onSubmit={e=>{e.preventDefault();setSubmitted(path);go(0)}}><label>{ru?'Путь запроса':'So‘rov yo‘li'}<input value={path} maxLength={100} onChange={e=>setPath(e.target.value)}/></label><button type="submit">GET <ArrowRight size={16}/></button></form>:<div className="dj-phase-tabs">{['/blog/','/missing/'].map(url=><button key={url} aria-pressed={submitted===url} onClick={()=>{setSubmitted(url);go(0)}}>{url}</button>)}</div>}
 {routing&&<div className="dj-url-presets">{['/blog/','/blog/about/','/blog/1/','/blog/999/','/blog/hello/'].map(url=><button key={url} onClick={()=>{setPath(url);setSubmitted(url);go(0)}}>{url}</button>)}</div>}
 <div className="dj-flow" data-step={step}>{labels.map((label,i)=>{const Icon=icons[i];return <button key={label} aria-label={label} aria-current={step===i?'step':undefined} className={`${step>=i?'dj-flow-reached':''} ${step===i?'dj-flow-active':''}`} onClick={()=>go(i)}><Icon size={25}/><strong>{label}</strong><small>{i===0?'GET':i===1?'urls.py':i===2?result.view||'—':step===3?result.status:'HTTP'}</small></button>})}</div>
 <div className="dj-trace" aria-live="polite"><p>{details[step]}</p>{step===3?<div className={`dj-browser-result ${result.status===404?'dj-not-found':''}`}><small>HTTP {result.status}</small><strong>{result.body}</strong></div>:file?<Code label={file.name} code={file.code} language={language}/>:<code>GET {submitted} HTTP/1.1</code>}</div>{controls}<small className="dj-lab-caption">{ru?'Схема объясняет готовый пример; запрос к вашему серверу здесь не отправляется.':'Sxema tayyor misolni tushuntiradi; bu yerdan serveringizga so‘rov yuborilmaydi.'}</small></section>;
}
