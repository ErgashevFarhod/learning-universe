import {useEffect,useRef,useState} from 'react';
import {ArrowLeft,ArrowRight,MonitorPlay,BookOpen,Download} from 'lucide-react';
import {api} from './api';
import {Code,Practice} from './LessonView';
import {DjangoLab} from './DjangoLab';
import {lessonText,type Lesson} from './learning';
import type {Language} from './worlds';
import './django.css';
const stages=['goal','prerequisites','architecture','files','implementation','explanation','execution','result','practice','project'] as const;
const titles={ru:['Цель','Что уже знаем','Архитектура','Карта файлов','Реализация','Разбор кода','Запуск','Результат','Практика','Связь с проектом'],uz:['Maqsad','Biladiganlarimiz','Arxitektura','Fayllar xaritasi','Amalga oshirish','Kod tahlili','Ishga tushirish','Natija','Mashq','Loyiha bilan aloqa']};
export function DjangoLessonView({slug,language,accessStatus,onBack,onLogin,motionPaused=false}:{slug:string;language:Language;accessStatus:string;onBack:()=>void;onLogin:()=>void;motionPaused?:boolean}){
 const [data,setData]=useState<Lesson|null>(null),[error,setError]=useState(''),[retry,setRetry]=useState(0),[presentation,setPresentation]=useState(false),[index,setIndex]=useState(0);const t=lessonText[language],ru=language==='ru';
 const silent=useRef(false);
 useEffect(()=>{let active=true;const quiet=silent.current;silent.current=false;if(!quiet)setData(null);setError('');api<Lesson>(`content/${slug}/?lang=${language}`).then(value=>{if(active){setData(value);if(!quiet)setIndex(0)}}).catch(e=>{if(active){setData(null);setError(e.message)}});return()=>{active=false}},[slug,language,accessStatus,retry]);
 useEffect(()=>{const refresh=()=>{if(!document.hidden){silent.current=true;setRetry(n=>n+1)}};document.addEventListener('visibilitychange',refresh);return()=>document.removeEventListener('visibilitychange',refresh)},[]);
 useEffect(()=>{if(presentation||!data||typeof IntersectionObserver==='undefined')return;const observer=new IntersectionObserver(entries=>{const visible=entries.filter(e=>e.isIntersecting).sort((a,b)=>a.boundingClientRect.top-b.boundingClientRect.top)[0];if(visible){const n=data.blocks.findIndex(b=>'dj-'+b.key===visible.target.id);if(n>=0)setIndex(n)}},{rootMargin:'-10% 0px -65% 0px'});document.querySelectorAll('.dj-note-card').forEach(el=>observer.observe(el));return()=>observer.disconnect()},[data,presentation]);
 const back=<button className="text-button" onClick={onBack}><ArrowLeft size={17}/>{t.back}</button>;
 if(error)return <section className="lesson-shell django-lesson">{back}<p role="alert">{error==='access_required'?t.locked:t.error}</p><button onClick={error==='access_required'?onLogin:()=>setRetry(n=>n+1)}>{error==='access_required'?t.login:t.retry}</button></section>;
 if(!data||accessStatus!=='approved')return <section className="lesson-shell django-lesson">{back}<p role="status">{t.loading}</p></section>;
 const active=data.blocks[index]?.config.django_stage;
 const move=(n:number)=>{const next=Math.max(0,Math.min(n,data.blocks.length-1));setIndex(next);requestAnimationFrame(()=>document.getElementById('dj-'+data.blocks[next].key)?.focus({preventScroll:true}))};
 const shown=presentation?[data.blocks[index]]:data.blocks;
 return <section className={`lesson-shell django-lesson ${presentation?'dj-presentation':''}`} onKeyDown={e=>{if(!presentation||(e.target as HTMLElement).closest('input,textarea,button,select'))return;if(e.key==='ArrowRight'){e.preventDefault();move(index+1)}if(e.key==='ArrowLeft'){e.preventDefault();move(index-1)}}}>
  <div className="dj-lesson-top">{back}<button className="text-button dj-mode" aria-pressed={presentation} onClick={()=>setPresentation(v=>!v)}>{presentation?<BookOpen size={18}/>:<MonitorPlay size={18}/>} {presentation?(ru?'Конспект':'Konspekt'):(ru?'Режим преподавателя':'O‘qituvchi rejimi')}</button></div>
  <div className="dj-lesson-heading"><h1>{data.title}</h1><p>{data.summary}</p><details><summary>{t.before}</summary><p>{data.prerequisites}</p><p>{data.objectives}</p></details><a className="text-button dj-checkpoint" href={`/api/content/${encodeURIComponent(data.slug)}/checkpoint/`} download><Download size={17}/>{ru?'Скачать учебный проект':'O‘quv loyihasini yuklab olish'}</a></div>
  <div className="dj-course-layout"><nav className="dj-stage-nav" aria-label={ru?'Разделы урока':'Dars bo‘limlari'}>{stages.map((stage,i)=><button key={stage} aria-current={stage===active?'step':undefined} onClick={()=>{const n=data.blocks.findIndex(b=>b.config.django_stage===stage);if(n<0)return;move(n);if(!presentation)document.getElementById('dj-'+data.blocks[n].key)?.scrollIntoView({block:'start',behavior:motionPaused?'auto':'smooth'})}}>{titles[language][i]}</button>)}</nav>
  <div className="dj-lesson-body">{shown.map(block=>{const [title,...body]=block.text.split('\n\n');const stage=stages.indexOf(block.config.django_stage!);return <article key={block.key} id={'dj-'+block.key} tabIndex={-1} className="dj-note-card" data-stage={block.config.django_stage}><p className="dj-card-stage">{titles[language][stage]}</p>
   {block.kind==='practice'?<Practice headed block={block} slug={slug} language={language} preview={false}/>:<><h2>{title}</h2><div className={block.code?'dj-code-analysis':'dj-theory'}>{block.code&&<div className="dj-lesson-code"><Code label={block.config.file||'Python'} code={block.code} language={language} output={block.config.output} added={block.config.added}/></div>}<div className="dj-explanation">{body.map((paragraph,i)=><p key={i}>{paragraph}</p>)}</div></div>{block.config.django_lab&&<DjangoLab kind={block.config.django_lab} files={block.config.django_files} language={language} paused={motionPaused}/>}</>}
  </article>})}
  {presentation&&<div className="dj-teacher-controls"><button onClick={()=>move(index-1)} disabled={index===0}><ArrowLeft size={17}/>{ru?'Назад':'Orqaga'}</button><span>{index+1} / {data.blocks.length}</span><button onClick={()=>move(index+1)} disabled={index===data.blocks.length-1}>{ru?'Далее':'Keyingi'}<ArrowRight size={17}/></button></div>}
  <p className="dj-lesson-footer">{ru?'Код выполняем в своём учебном проекте. Схемы внутри урока помогают проследить происходящее.':'Kodni o‘z o‘quv loyihamizda bajaramiz. Darsdagi sxemalar jarayonni kuzatishga yordam beradi.'} <a href="https://docs.djangoproject.com/en/5.2/intro/tutorial01/" target="_blank" rel="noreferrer">Django 5.2</a></p>
  </div></div>
 </section>;
}
