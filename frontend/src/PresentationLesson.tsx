import {displayTitle} from './displayTitle';
import {useEffect,useRef,useState,type FormEvent} from 'react';
import {ArrowLeft,ArrowRight,BookOpen,Monitor,Maximize,Minimize} from 'lucide-react';
import {api} from './api';
import {lessonText,type Block,type Lesson} from './learning';
import type {Language} from './worlds';
import {WebExample} from './WebExample';
import {SlideLab} from './SlideLabs';
import {HtmlLessonText} from './HtmlLessonText';
import {TaskView} from './TaskView';
import {htmlPracticeByLesson} from './htmlCourse';
import {Code} from './LessonView';
import {DjangoVisual} from './DjangoVisuals';
import {DjangoPractice} from './DjangoPractice';
import {HtmlFileIconTip, HtmlFirstLessonGuide} from './HtmlFirstLessonGuide';
import './presentation.css';
const words={ru:{slides:'Презентация',notes:'Конспект',screens:'Экраны урока',back:'К урокам',fullscreen:'На весь экран',exit:'Выйти из полного экрана',reference:'Открыть в справочнике',review:'Урок для проверки преподавателем',count:'Экран',compareA:'Вариант A',compareB:'Вариант B',concept:'Идея',explanation:'Объяснение',code:'Код и результат',comparison:'Сравнение',visualization:'Лаборатория',practice:'Практика','guided-practice':'Практика',summary:'Итог',offline:'Вводите только ответ на вопрос. Проверка вашего файла выполняется с преподавателем.'},uz:{slides:'Taqdimot',notes:'Konspekt',screens:'Dars ekranlari',back:'Darslarga',fullscreen:'To‘liq ekran',exit:'To‘liq ekrandan chiqish',reference:'Qo‘llanmada ochish',review:'O‘qituvchi tekshiruvi uchun dars',count:'Ekran',compareA:'A varianti',compareB:'B varianti',concept:'G‘oya',explanation:'Tushuntirish',code:'Kod va natija',comparison:'Solishtirish',visualization:'Laboratoriya',practice:'Mashq','guided-practice':'Mashq',summary:'Yakun',offline:'Faqat savol javobini kiriting. Faylingiz o‘qituvchi bilan tekshiriladi.'}};
function PracticeSlide({block,language,slug,preview}:{block:Block;language:Language;slug:string;preview:boolean}){
 const t=lessonText[language],[answer,setAnswer]=useState(''),[result,setResult]=useState<boolean|null>(null),[hint,setHint]=useState(''),[error,setError]=useState(''),[busy,setBusy]=useState(false);
 async function check(e:FormEvent){e.preventDefault();setBusy(true);setError('');try{const data=await api<{correct:boolean;hint:string}>(`content/${slug}/answer/${block.key}/`,{answer,language,...(preview?{preview:'1'}:{})});setResult(data.correct);setHint(data.hint)}catch(e){setError(e instanceof Error&&e.message==='access_required'?t.locked:t.attemptError)}finally{setBusy(false)}}
 return <div className="slide-practice"><form onSubmit={check}><label>{t.answer}<input required inputMode="numeric" pattern="-?[0-9]{1,6}" value={answer} onChange={e=>{setAnswer(e.target.value);setResult(null);setHint('')}}/></label><button className="lesson-primary" disabled={busy}>{busy?t.checking:t.check}</button></form><div aria-live="polite">{result!==null&&<p className={result?'answer-correct':'answer-incorrect'}>{result?t.correct:t.incorrect}</p>}{hint&&<p>{hint}</p>}{error&&<p role="alert">{error}</p>}</div><small>{t.notSaved}</small></div>;
}
function Slide({block,language,slug,subject,preview}:{block:Block;language:Language;slug:string;subject:string;preview:boolean}){
 const [title,...paragraphs]=block.text.split('\n');const t=words[language],type=block.config.slide_type||'explanation';
 const bulma=subject==='bulma';
 const guide = slug === 'html-document' && (block.key === 'file' || block.key === 'live-server') ? block.key : null;
 const prose = <div className="slide-prose">{paragraphs.map((p,i)=><p key={i}>{subject==='html'||subject==='css'||subject==='bulma'||subject==='django'?<HtmlLessonText text={p}/>:p}</p>)}</div>;
 return <><div className="slide-eyebrow">{t[type]}</div><h2>{title}</h2>
 {guide ? <div className="html01-guide-layout">{prose}<HtmlFirstLessonGuide step={guide} language={language}/></div> : prose}
 {guide === 'live-server' && <HtmlFileIconTip language={language}/>}
 {subject==='django'?<>{block.code&&(block.config.alt_code?<div className="dj-code-pair"><Code code={block.code} label={block.config.file} output={block.config.output} added={block.config.added} language={language}/><Code code={block.config.alt_code} label={block.config.alt_file} output={block.config.alt_output} added={block.config.alt_added} language={language}/></div>:<div className="dj-code-single"><Code code={block.code} label={block.config.file} output={block.config.output} added={block.config.added} language={language}/></div>)}{block.config.visual&&<DjangoVisual kind={block.config.visual} language={language}/>}</>:type==='visualization'?<SlideLab block={block} language={language} bulma={bulma}/>:type==='comparison'?<div className="slide-comparison"><div><h3>{t.compareA}</h3><WebExample html={block.code} css={block.config.css} added={block.config.added} language={language} bulma={bulma} readable={!bulma}/></div><div><h3>{t.compareB}</h3><WebExample html={block.config.comparison_html||''} css={block.config.comparison_css} added={block.config.comparison_added} language={language} bulma={bulma} readable={!bulma}/></div></div>:block.code?<WebExample html={block.code} css={block.config.css} added={block.config.added} language={language} bulma={bulma} readable={!bulma}/>:null}
 {type==='practice'&&<PracticeSlide block={block} language={language} slug={slug} preview={preview}/>}
 {block.config.topics?.length&&(subject==='html'||bulma)?<nav className="slide-related" aria-label={t.reference}>{block.config.topics.map(topic=><a key={topic} href={`?screen=${slug}:${block.key}#/${subject}/reference/${subject}-reference/${topic}`}><BookOpen size={14}/>{t.reference} · {topic.replace(/^[^-]+-/,'')}</a>)}</nav>:null}</>;
}
export function PresentationLesson({slug,language,accessStatus,onBack,onLogin}:{slug:string;language:Language;accessStatus:string;onBack:()=>void;onLogin:()=>void}){
 const practiceSlug=htmlPracticeByLesson[slug];
 const [showPractice,setShowPractice]=useState(false);
 const [practiceOpened,setPracticeOpened]=useState(false);
 function openPractice(){setPracticeOpened(true);setShowPractice(true)}
 const [data,setData]=useState<{language:Language;lesson:Lesson}|null>(null),[error,setError]=useState(''),[retry,setRetry]=useState(0),[index,setIndex]=useState(0),[notes,setNotes]=useState(false),[fullscreen,setFullscreen]=useState(false);
 const silent=useRef(false),shell=useRef<HTMLElement>(null),t=words[language],common=lessonText[language],preview=new URLSearchParams(location.search).get('preview')==='1';
 useEffect(()=>{let active=true;const quiet=silent.current;silent.current=false;if(!quiet)setData(null);setError('');api<Lesson>(`content/${encodeURIComponent(slug)}/?lang=${language}${preview?'&preview=1':''}`).then(lesson=>{if(active){setData({language,lesson});if(quiet)return;const screen=new URLSearchParams(location.search).get('screen')?.split(':');if(screen?.[0]===slug){const found=lesson.blocks.findIndex(b=>b.key===screen[1]);if(found>=0)setIndex(found)}}}).catch(e=>{if(active)setError(e.message)});return()=>{active=false}},[slug,language,accessStatus,retry,preview]);
 useEffect(()=>{const refresh=()=>{if(!document.hidden){silent.current=true;setRetry(n=>n+1)}};document.addEventListener('visibilitychange',refresh);return()=>document.removeEventListener('visibilitychange',refresh)},[]);
 useEffect(()=>{const changed=()=>setFullscreen(document.fullscreenElement===shell.current);document.addEventListener('fullscreenchange',changed);return()=>document.removeEventListener('fullscreenchange',changed)},[]);
 async function toggleFullscreen(){try{if(document.fullscreenElement)await document.exitFullscreen();else await shell.current?.requestFullscreen()}catch{setFullscreen(false)}}
 function move(target:number){if(!data)return;const next=Math.max(0,Math.min(target,data.lesson.blocks.length-1));setIndex(next);const url=new URL(location.href);url.searchParams.set('screen',`${slug}:${data.lesson.blocks[next].key}`);history.replaceState(null,'',url);if(notes)document.getElementById(`screen-${data.lesson.blocks[next].key}`)?.scrollIntoView({block:'start',behavior:'smooth'})}
 const back=<button className="text-button" onClick={onBack}><ArrowLeft size={17}/>{t.back}</button>;
 if(error)return <section className="lesson-shell">{back}<p role="alert">{error==='access_required'?common.locked:error==='not_found'?common.missing:common.error}</p><button className="lesson-primary" onClick={error==='access_required'?onLogin:()=>setRetry(n=>n+1)}>{error==='access_required'?common.login:common.retry}</button></section>;
 if(!data||data.language!==language)return <section className="lesson-shell">{back}<p role="status">{common.loading}</p></section>;
 const lesson=data.lesson;
 return <section ref={shell} className={`presentation-shell ${notes?'is-notes':'is-slides'}`} onKeyDown={e=>{if(showPractice||notes||e.target instanceof HTMLInputElement||e.target instanceof HTMLSelectElement||e.target instanceof HTMLTextAreaElement||e.target instanceof HTMLButtonElement||e.target instanceof HTMLAnchorElement)return;if(e.key==='ArrowRight'){e.preventDefault();move(index+1)}if(e.key==='ArrowLeft'){e.preventDefault();move(index-1)}}}>
 <div className="presentation-toolbar">{back}<div className="presentation-actions"><button aria-pressed={!notes} onClick={()=>setNotes(false)}><Monitor size={16}/>{t.slides}</button><button aria-pressed={notes} onClick={()=>setNotes(true)}><BookOpen size={16}/>{t.notes}</button>{document.fullscreenEnabled&&<button aria-label={fullscreen?t.exit:t.fullscreen} title={fullscreen?t.exit:t.fullscreen} onClick={toggleFullscreen}>{fullscreen?<Minimize size={17}/>:<Maximize size={17}/>}</button>}</div></div>
 <div className="presentation-title"><h1>{displayTitle(lesson.subject,lesson.title)}</h1><p>{lesson.summary}</p></div>
 {practiceSlug&&!preview&&<nav className="presentation-actions html-lesson-tabs" aria-label={common.content}>
  <button aria-pressed={!showPractice} onClick={()=>setShowPractice(false)}>{common.theory}</button>
  <button aria-pressed={showPractice} onClick={openPractice}>{common.practice}</button>
 </nav>}
 {practiceSlug&&practiceOpened&&!preview&&<div hidden={!showPractice}>{slug.startsWith('django-')?<DjangoPractice slug={practiceSlug} language={language} accessStatus={accessStatus}/>:<TaskView slug={practiceSlug} language={language} accessStatus={accessStatus} onBack={()=>setShowPractice(false)} onLogin={onLogin} embedded/>}</div>}
 <div hidden={Boolean(practiceSlug&&showPractice&&!preview)}>
 <details className="presentation-objectives"><summary>{common.before} · {common.goal}</summary><p><strong>{common.before}:</strong> {lesson.prerequisites}</p><p><strong>{common.goal}:</strong> {lesson.objectives}</p></details>
 <nav className="screen-index" aria-label={t.screens}>{lesson.blocks.map((b,i)=><button key={b.key} aria-current={index===i?'step':undefined} aria-label={`${i+1}. ${b.text.split('\n')[0]}`} title={b.text.split('\n')[0]} onClick={()=>move(i)}>{String(i+1).padStart(2,'0')}</button>)}</nav>
 <div className="presentation-screens" tabIndex={0} aria-label={t.screens}>{lesson.blocks.map((block,i)=><article id={`screen-${block.key}`} key={block.key} hidden={!notes&&index!==i} className="presentation-slide"><span className="screen-number">{i+1} / {lesson.blocks.length}</span><Slide block={block} language={language} slug={slug} subject={lesson.subject} preview={preview}/></article>)}</div>
 <div className="screen-navigation"><button disabled={index===0} onClick={()=>move(index-1)}><ArrowLeft size={17}/>{common.previous}</button><span aria-live="polite">{t.count} {index+1} / {lesson.blocks.length}</span><button disabled={index===lesson.blocks.length-1} onClick={()=>move(index+1)}>{common.next}<ArrowRight size={17}/></button></div>
 {practiceSlug&&!preview&&<button className="lesson-primary html-lesson-practice-link" onClick={()=>{openPractice();shell.current?.scrollIntoView({block:'start'})}}>{language==='ru'?'Перейти к задачам практики':'Amaliyot masalalariga o‘tish'}</button>}
 </div>
 </section>;
}
