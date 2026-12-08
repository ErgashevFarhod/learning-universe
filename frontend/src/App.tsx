import {IntroLesson,INTRO_SLUG} from './IntroLesson';
import {DjangoLessonView} from './DjangoLessonView';
import {DjangoTaskView} from './DjangoTaskView';
import {displayTitle} from './displayTitle';
import { useState,useEffect,useRef,type CSSProperties } from 'react';
import { ArrowLeft,ArrowRight,LockKeyhole,Pause,Play,X,ArrowUpRight,LogOut } from 'lucide-react';
import { worlds,messages,adjacent,type Language } from './worlds';
import { LiquidScene } from './LiquidScene';
import { Illustration } from './Illustration';
import { api,type Session } from './api';
import {LessonView} from './LessonView';
import {PythonTaskView} from './PythonTaskView';
import {ReferenceView} from './ReferenceView';
import {TaskView} from './TaskView';
import {PresentationLesson} from './PresentationLesson';
import {lessonText} from './learning';
import {djangoNotesLessons,restoreHtmlBookmark} from './htmlCourse';
import './lesson.css';
import {AccessForm,type AccessRoute} from './AccessForm';
import {ScrollTop} from './ScrollTop';
function initialLanguage():Language{try{return localStorage.getItem('lu-language')==='uz'?'uz':'ru'}catch{return 'ru'}}
export default function App(){
 const [language,setLanguage]=useState<Language>(initialLanguage),[index,setIndex]=useState(0),[phase,setPhase]=useState('idle'),[direction,setDirection]=useState(1);
 const [paused,setPaused]=useState(false),[reduced,setReduced]=useState(false),[session,setSession]=useState<Session>({status:'guest'});
 const [accessLink,setAccessLink]=useState<AccessRoute|null>(null),[error,setError]=useState(''),[section,setSection]=useState<number|null>(null),[entries,setEntries]=useState<{slug:string;title:string}[]>([]),[contentError,setContentError]=useState(false),[listLoading,setListLoading]=useState(false),[slug,setSlug]=useState<string|null>(null);
 const dialog=useRef<HTMLDialogElement>(null),timer=useRef<ReturnType<typeof setTimeout>|undefined>(undefined),trigger=useRef<HTMLElement|null>(null);
 const t=messages[language],world=worlds[index];
 const navigate=(subject:string,kind:number|null,contentSlug?:string)=>{window.location.hash=kind===null?'':`/${subject}/${['lessons','reference','tasks'][kind]}${contentSlug?'/'+contentSlug:''}`};
 useEffect(()=>{const sync=()=>{const parts=window.location.hash.slice(1).split('/').filter(Boolean);if(parts[0]==='invite'||parts[0]==='reset'){setAccessLink({kind:parts[0],token:parts[1]||''});dialog.current?.showModal()}else setAccessLink(null);const worldIndex=worlds.findIndex(w=>w.id===parts[0]);const sectionIndex=['lessons','reference','tasks'].indexOf(parts[1]);if(worldIndex>=0&&sectionIndex>=0){setIndex(worldIndex);setSection(sectionIndex);setSlug(restoreHtmlBookmark(parts))}else{setSection(null);setSlug(null)}};sync();window.addEventListener('hashchange',sync);return()=>window.removeEventListener('hashchange',sync)},[]);
 useEffect(()=>{const mq=matchMedia('(prefers-reduced-motion: reduce)');const change=()=>setReduced(mq.matches);change();mq.addEventListener('change',change);return()=>mq.removeEventListener('change',change)},[]);
 useEffect(()=>{document.documentElement.lang=language;try{localStorage.setItem('lu-language',language)}catch{/* Storage is optional. */}},[language]);
 useEffect(()=>{api<Session>('session/').then(setSession).catch(()=>{});return()=>clearTimeout(timer.current)},[]);
 useEffect(()=>{if(section===null)return;setContentError(false);setListLoading(true);setEntries([]);let active=true;api<{items:{slug:string;title:string}[]}>(`content/?subject=${world.id}&kind=${['lesson','reference','exercise'][section]}&lang=${language}`).then(r=>{if(active){setEntries(r.items);setListLoading(false)}}).catch(()=>{if(active){setContentError(true);setListLoading(false)}});return()=>{active=false}},[section,world.id,language,session.status]);
 const move=(target:number,dir:number)=>{if(phase!=='idle'||target===index)return;setDirection(dir);setPhase('out');timer.current=setTimeout(()=>{setIndex(target);setPhase('in');timer.current=setTimeout(()=>setPhase('idle'),reduced?0:480)},reduced?0:360)};
 const open=()=>{trigger.current=document.activeElement as HTMLElement;setError('');dialog.current?.showModal()};

 const close=()=>{dialog.current?.close();trigger.current?.focus()};
 const enter=(n:number)=>{if(session.status==='approved'||(world.id==='html'&&n===0))navigate(world.id,n);else open()};

 async function logout(){try{setSession(await api<Session>('logout/',{}));navigate(world.id,null)}catch{setError(t.error);open()}}
 const styles={'--bg':world.bg,'--ring':world.ring,'--highlight':world.light,'--ink':world.text,'--direction':direction} as CSSProperties;
 return <main style={styles} className={`${section===null?'home-screen':''} ${paused||reduced?'is-paused':''}`} onKeyDown={e=>{if(dialog.current?.open||section!==null||e.target instanceof HTMLInputElement)return;if(e.key==='ArrowRight'){e.preventDefault();move(adjacent(index,1),1)}if(e.key==='ArrowLeft'){e.preventDefault();move(adjacent(index,-1),-1)}}}>
 <div className={`universe${section===null?' universe-home':''}`}>
  <header><a className="brand" href="/" aria-label="Learning Universe"><span className="brand-star">✳</span><span>LEARNING UNIVERSE</span></a><div className="header-tools"><button className="motion-toggle" onClick={()=>setPaused(!paused)} aria-label={paused?t.play:t.pause} aria-pressed={paused}>{paused?<Play size={15}/>:<Pause size={15}/>}</button><div className="language" aria-label={t.language}>{(['ru','uz'] as const).map(l=><button key={l} aria-pressed={language===l} onClick={()=>setLanguage(l)}>{l.toUpperCase()}</button>)}</div><button className="login-button" onClick={session.status==='guest'?open:logout}>{session.status==='guest'?t.login:<><span>{session.username}</span><LogOut size={16}/></>}</button></div></header>
  {section===null?<>
  <div className={`world-content phase-${phase}`}>
   <LiquidScene world={world} paused={paused||reduced}/>
   <div className="world-title" aria-live="polite"><h1>{world.name[language]}</h1><p>{world.description[language]}</p></div>
  </div>
 <nav className="world-navigation" aria-label={t.worlds}><button className="navigation" disabled={phase!=='idle'||section!==null} aria-label={t.back} title={t.back} onClick={()=>move(adjacent(index,-1),-1)}><ArrowLeft aria-hidden="true"/></button><div className="pagination" aria-label={t.worlds}>{worlds.map((w,i)=><button key={w.id} aria-label={w.name[language]} aria-current={i===index?'step':undefined} disabled={phase!=='idle'||section!==null} onClick={()=>move(i,i>index?1:-1)}><span/></button>)}</div><button className="navigation" disabled={phase!=='idle'||section!==null} aria-label={t.next} title={t.next} onClick={()=>move(adjacent(index,1),1)}><ArrowRight aria-hidden="true"/></button></nav>

  <div className="access-indicator"><div className={`access-pill${world.id==='html'?' with-intro':''}`}>{session.status!=='approved'?<button className="glass-lock" onClick={open} aria-label={t.access}><LockKeyhole size={18}/></button>:<span className="approved-dot" title={t.approved}/>}{world.id==='html'&&<a className="intro-home-link" href={`#/html/lessons/${INTRO_SLUG}`}><span className="intro-pulse" aria-hidden="true"/>{language==='ru'?'0 · Бесплатное знакомство — начните здесь':'0 · Bepul tanishuv — shu yerdan boshlang'}<ArrowUpRight size={13}/></a>}</div></div>
  <nav className="sections" aria-label={t.status}>{[t.lessons,t.reference,t.tasks].map((label,n)=><button className="section-card" key={n} onClick={()=>enter(n)}><Illustration kind={n}/><span className="card-title">{label}<ArrowUpRight size={20}/></span><span className="card-description">{[t.learn,t.quick,t.practice][n]}</span></button>)}</nav>

  </>:section===1&&(world.id==='html'||world.id==='css'||world.id==='oop'||world.id==='python'||world.id==='django'||world.id==='bulma')&&(!slug||slug===`${world.id}-reference`)?<ReferenceView key={world.id} subject={world.id} language={language} accessStatus={session.status} onBack={()=>navigate(world.id,null)} onLogin={open}/>:slug===INTRO_SLUG&&section===0&&world.id==='html'?<IntroLesson language={language} paused={paused||reduced} onBack={()=>navigate(world.id,0)}/>:slug&&section===0&&(world.id==='html'||world.id==='css'||world.id==='bulma')?<PresentationLesson key={slug} slug={slug} language={language} accessStatus={session.status} onBack={()=>navigate(world.id,section)} onLogin={open}/>:slug&&section===2&&(world.id==='html'||world.id==='css'||world.id==='bulma')?<TaskView key={slug} slug={slug} language={language} accessStatus={session.status} onBack={()=>navigate(world.id,section)} onLogin={open}/>:slug&&section===2&&(world.id==='oop'||world.id==='python')?<PythonTaskView key={slug} slug={slug} language={language} accessStatus={session.status} onBack={()=>navigate(world.id,section)} onLogin={open}/>:slug&&section===2&&world.id==='django'?<DjangoTaskView key={slug} slug={slug} language={language} accessStatus={session.status} onBack={()=>navigate(world.id,section)} onLogin={open}/>:slug&&section===0&&world.id==='django'&&djangoNotesLessons.has(slug)?<PresentationLesson key={slug} slug={slug} language={language} accessStatus={session.status} onBack={()=>navigate(world.id,section)} onLogin={open}/>:slug&&section===0&&world.id==='django'?<DjangoLessonView key={slug} slug={slug} language={language} accessStatus={session.status} onBack={()=>navigate(world.id,section)} onLogin={open} motionPaused={paused||reduced}/>:slug?<LessonView key={slug} slug={slug} language={language} accessStatus={session.status} onBack={()=>navigate(world.id,section)} onLogin={open}/>:<section className="content-page"><button className="text-button" onClick={()=>navigate(world.id,null)}><ArrowLeft size={18}/>{t.return}</button><p>{world.name[language]}</p><h1>{[t.lessons,t.reference,t.tasks][section]}</h1>{world.id==='html'&&section===0&&session.status!=='approved'&&<p className="intro-catalog-note">{language==='ru'?'Знакомство 0 открыто всем. Остальные материалы доступны по приглашению преподавателя.':'0-tanishuv hammaga ochiq. Qolgan materiallarga o‘qituvchi taklifi kerak.'}</p>}{contentError?<p role="alert">{t.error}</p>:listLoading?<p role="status">{t.loading}</p>:entries.length?<div className="lesson-list">{entries.map(e=><a className="lesson-list-entry" href={`#/${world.id}/${['lessons','reference','tasks'][section]}/${e.slug}`} key={e.slug}><h2>{displayTitle(world.id,e.title)}</h2><ArrowUpRight size={24}/></a>)}</div>:<p>{t.empty}</p>}</section>}


 </div>

 {section!==null&&<p className="footer-caption">{t.footer}</p>}
 <ScrollTop language={language}/>
 <dialog ref={dialog} onCancel={()=>trigger.current?.focus()} onClick={e=>{if(e.target===dialog.current)close()}}><button className="dialog-close" onClick={close} aria-label={t.close}><X/></button><span className="modal-star">✳</span><h2>{t.access}</h2>{error&&<p role="alert">{error}</p>}{session.status!=='guest'&&!accessLink?<><p className="status-message" role="status">{t[session.status]}</p><button className="primary-button" onClick={close}>{t.close}</button></>:<AccessForm key={accessLink?.token||'login'} language={language} link={accessLink} onSession={next=>{setSession(next);if(next.status!=='guest')setAccessLink(null);if(next.status==='approved')close()}}/>}</dialog>
 </main>
}
