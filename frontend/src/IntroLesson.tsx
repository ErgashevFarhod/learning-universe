import {useEffect,useRef,useState} from 'react';
import {ArrowLeft,ArrowRight,BookOpen,Check,Clock3,Globe2,Maximize,Minimize,Monitor,RefreshCw} from 'lucide-react';
import {api} from './api';
import type {Block,Lesson} from './learning';
import type {Language} from './worlds';
import {IntroLab,type IntroScene} from './IntroLab';
import {HtmlLessonText} from './HtmlLessonText';
import './intro.css';
export const INTRO_SLUG='html-00-digital-world';
export const INTRO_CHAPTERS=[
 {key:'hello',minutes:8,ru:'Знакомство',uz:'Tanishuv'},
 {key:'machine',minutes:17,ru:'Компьютер',uz:'Kompyuter'},
 {key:'network',minutes:15,ru:'Интернет',uz:'Internet'},
 {key:'browser',minutes:20,ru:'Путь страницы',uz:'Sahifa yo‘li'},
 {key:'building',minutes:20,ru:'За экраном',uz:'Ekran ortida'},
 {key:'tools',minutes:15,ru:'Инструменты',uz:'Vositalar'},
 {key:'first-page',minutes:15,ru:'Первая страница',uz:'Birinchi sahifa'},
 {key:'finish',minutes:10,ru:'Что узнали',uz:'Nimalarni bildik'},
] as const;
function IntroScreen({block,language,paused,draft,onDraft}:{block:Block;language:Language;paused:boolean;draft?:string;onDraft:(value:string)=>void}){
 const [title,...text]=block.text.split('\n\n');
 return <article className={`zero-screen scene-${block.config.intro_scene}`} id={`zero-${block.key}`} data-intro-key={block.key}><div className="zero-screen-copy"><h2>{title}</h2><div>{text.filter(Boolean).map((p,i)=><p key={i}><HtmlLessonText text={p}/></p>)}</div></div><div className="zero-screen-visual"><IntroLab scene={block.config.intro_scene as IntroScene} blockKey={block.key} language={language} paused={paused} initialCode={block.code} draft={draft} onDraft={onDraft}/></div></article>;
}
export function IntroLesson({language,paused,onBack}:{language:Language;paused:boolean;onBack:()=>void}){
 const t=(ru:string,uz:string)=>language==='ru'?ru:uz;
 const [data,setData]=useState<Lesson|null>(null),[error,setError]=useState(false),[retry,setRetry]=useState(0),[notes,setNotes]=useState(false),[index,setIndex]=useState(0),[full,setFull]=useState(false),[drafts,setDrafts]=useState<Record<string,string>>({});
 const root=useRef<HTMLElement>(null),scrollAfter=useRef(false),heading=useRef<HTMLHeadingElement>(null);
 useEffect(()=>{let active=true;setError(false);api<Lesson>(`content/${INTRO_SLUG}/?lang=${language}`).then(lesson=>{if(!active)return;setData(lesson);const key=new URLSearchParams(location.search).get('screen')?.split(':');if(key?.[0]===INTRO_SLUG){const found=lesson.blocks.findIndex(b=>b.key===key[1]);if(found>=0)setIndex(found)}}).catch(()=>{if(active)setError(true)});return()=>{active=false}},[language,retry]);
 useEffect(()=>{const change=()=>setFull(document.fullscreenElement===root.current);document.addEventListener('fullscreenchange',change);return()=>document.removeEventListener('fullscreenchange',change)},[]);
 useEffect(()=>{if(!scrollAfter.current)return;scrollAfter.current=false;heading.current?.focus({preventScroll:true});root.current?.scrollIntoView({block:'start',behavior:'instant'})},[index]);
 function move(next:number){if(!data)return;const at=Math.max(0,Math.min(next,data.blocks.length-1));setIndex(at);const url=new URL(location.href);url.searchParams.set('screen',`${INTRO_SLUG}:${data.blocks[at].key}`);history.replaceState(null,'',url);if(notes)document.getElementById('zero-'+data.blocks[at].key)?.scrollIntoView({block:'start',behavior:paused?'instant':'smooth'});else scrollAfter.current=true}
 async function fullscreen(){try{if(document.fullscreenElement)await document.exitFullscreen();else await root.current?.requestFullscreen()}catch{setFull(false)}}
 if(error)return <section className="zero-lesson"><button onClick={onBack}><ArrowLeft/>{t('К HTML','HTMLga')}</button><p role="alert">{t('Не получилось загрузить знакомство. Проверьте соединение и попробуйте снова.','Tanishuv yuklanmadi. Ulanishni tekshirib yana sinang.')}</p><button onClick={()=>setRetry(n=>n+1)}><RefreshCw size={16}/>{t('Повторить','Yana urinish')}</button></section>;
 if(!data)return <section className="zero-lesson"><p role="status">{t('Открываем цифровой мир…','Raqamli dunyoni ochamiz…')}</p></section>;
 const current=data.blocks[index],chapter=INTRO_CHAPTERS.find(c=>c.key===current.config.intro_chapter)!;
 return <section ref={root} className={`zero-lesson ${notes?'zero-notes':'zero-slides'} ${paused?'zero-still':''}`} onKeyDown={e=>{if(notes||!(e.target instanceof HTMLElement)||e.target.closest('input,textarea,select,button,a,[contenteditable="true"]'))return;if(e.key==='ArrowRight'){e.preventDefault();move(index+1)}if(e.key==='ArrowLeft'){e.preventDefault();move(index-1)}}}>
 <div className="zero-toolbar"><button className="zero-back" onClick={onBack}><ArrowLeft size={17}/>{t('К HTML','HTMLga')}</button><div className="zero-mode"><button aria-pressed={!notes} onClick={()=>setNotes(false)}><Monitor size={16}/>{t('Презентация','Taqdimot')}</button><button aria-pressed={notes} onClick={()=>setNotes(true)}><BookOpen size={16}/>{t('Конспект','Konspekt')}</button>{document.fullscreenEnabled&&<button aria-label={full?t('Выйти из полного экрана','To‘liq ekrandan chiqish'):t('На весь экран','To‘liq ekran')} onClick={fullscreen}>{full?<Minimize size={17}/>:<Maximize size={17}/>}</button>}</div></div>
 <div className="zero-heading"><span className="zero-number">0</span><div><p className="zero-kicker"><Globe2 size={14}/>{t('Открытое знакомство · без регистрации','Ochiq tanishuv · ro‘yxatdan o‘tishsiz')}</p><h1 ref={heading} tabIndex={-1}>{data.title.replace(/^00 · /,'')}</h1><p className="zero-subtitle">{data.summary}</p></div><span className="zero-duration"><Clock3 size={17}/>{t('120 минут вместе','Birga 120 daqiqa')}</span></div>
 <nav className="zero-chapters" aria-label={t('Главы знакомства','Tanishuv boblari')}>{INTRO_CHAPTERS.map(c=><button key={c.key} aria-current={chapter.key===c.key?'step':undefined} onClick={()=>move(data.blocks.findIndex(b=>b.config.intro_chapter===c.key))}>{c[language]}<span>{c.minutes} {t('мин','daq')}</span></button>)}</nav>
 <div className="zero-section-caption"><span>{chapter[language]}</span><span>{t('Нажимайте, пробуйте, задавайте вопросы','Bosing, sinang, savol bering')}</span></div>
 <div className="zero-content">{(notes?data.blocks:[current]).map(block=><IntroScreen key={block.key} block={block} language={language} paused={paused} draft={drafts[block.key]} onDraft={value=>setDrafts(old=>({...old,[block.key]:value}))}/>)}</div>
 {!notes&&<nav className="zero-pagination" aria-label={t('Экраны знакомства','Tanishuv ekranlari')}><button disabled={index===0} onClick={()=>move(index-1)} aria-label={t('Предыдущий экран','Oldingi ekran')}><ArrowLeft size={20}/></button><div><span>{String(index+1).padStart(2,'0')} <i>/ {data.blocks.length}</i></span><div className="zero-progress"><span style={{width:`${(index+1)/data.blocks.length*100}%`}}/></div></div><button disabled={index===data.blocks.length-1} onClick={()=>move(index+1)} aria-label={t('Следующий экран','Keyingi ekran')}><ArrowRight size={20}/></button></nav>}
 <details className="zero-teacher"><summary>{t('Для преподавателя: как провести встречу','O‘qituvchi uchun: uchrashuvni olib borish')}</summary><p>{t('Время у глав — ориентир для встречи с вопросами, обсуждением и практикой, а не таймер чтения. Сначала попросите предположить результат, затем нажмите кнопку. Не вводите все сокращения сразу. Дайте ученикам побыть браузером и сервером; установку выполняйте вместе. Если не хватает времени, закончите первой страницей и вернитесь к деталям позже.','Bob vaqti savol, suhbat va amaliyotli uchrashuv uchun mo‘ljal, o‘qish taymeri emas. Avval natijani taxmin qilishni so‘rang, keyin tugmani bosing. Hamma qisqartmani birdan kiritmang. O‘quvchilar brauzer va server rolini o‘ynasin; o‘rnatishni birga bajaring. Vaqt yetmasa birinchi sahifa bilan yakunlab tafsilotga keyin qayting.')}</p></details>
 <footer className="zero-sources"><span><Check size={15}/>{t('Знакомство всегда открыто. Остальной курс — по приглашению.','Tanishuv ochiq qoladi. Qolgan kursga taklif kerak.')}</span><a href="#/html/lessons">{t('К урокам HTML','HTML darslariga')}<ArrowRight size={15}/></a><details><summary>{t('Технические источники','Texnik manbalar')}</summary><a href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works" target="_blank" rel="noreferrer">MDN · How the web works</a><a href="https://code.visualstudio.com/docs/getstarted/overview" target="_blank" rel="noreferrer">VS Code · Get started</a><p>{t('Объяснения, схемы и упражнения созданы для Learning Universe. Модели упрощены и не выполняют настоящие сетевые запросы.','Izoh, sxema va mashqlar Learning Universe uchun yaratilgan. Modellar soddalashtirilgan, haqiqiy tarmoq so‘rovini bajarmaydi.')}</p></details></footer>
 </section>;
}
