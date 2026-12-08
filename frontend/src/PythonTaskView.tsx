import {TaskText} from './TaskText';
import {displayTitle} from './displayTitle';
import {useEffect,useRef,useState} from 'react';
import {ArrowLeft} from 'lucide-react';
import {api} from './api';
import {lessonText,type Lesson} from './learning';
import type {Language} from './worlds';
import {PythonWorkspace} from './PythonWorkspace';
import {TeacherSolution} from './TeacherSolution';
import {Code} from './LessonView';
import {OopInlineText} from './OopText';
import {TaskExportButtons} from './TaskExportButtons';
const taskLessons:Record<string,string>={'oop-practice-01':'oop-class-instance','oop-practice-02':'oop-methods-state','oop-practice-03':'oop-encapsulation-composition','oop-practice-04':'oop-inheritance','oop-practice-05':'oop-shop-project','oop-lesson-41-tasks':'oop-class-instance','oop-lesson-42-tasks':'oop-methods-state','oop-lesson-43-tasks':'oop-encapsulation-composition','oop-lesson-44-tasks':'oop-inheritance','oop-lesson-45-tasks':'oop-shop-project'};
const legacySlugs=new Set(['oop-task-book','oop-task-phone','oop-task-errors']);
export function PythonTaskView({slug,language,accessStatus,onBack,onLogin}:{slug:string;language:Language;accessStatus:string;onBack:()=>void;onLogin:()=>void}){
 const [lesson,setLesson]=useState<Lesson|null>(null),[error,setError]=useState(''),[retry,setRetry]=useState(0);const t=lessonText[language];
 const requestSlug=legacySlugs.has(slug)?'oop-lesson-41-tasks':slug;
 const allowed=useRef(accessStatus);const [generation,setGeneration]=useState(0);
 useEffect(()=>{if(allowed.current!==accessStatus){allowed.current=accessStatus;setGeneration(n=>n+1)}},[accessStatus]);
 useEffect(()=>{let active=true;setError('');api<Lesson>(`content/${requestSlug}/?lang=${language}`).then(data=>{if(active)setLesson(data)}).catch(e=>{if(active){setLesson(null);setError(e.message)}});return()=>{active=false}},[requestSlug,language,accessStatus,retry]);
 useEffect(()=>{const refresh=()=>{if(!document.hidden)setRetry(n=>n+1)};document.addEventListener('visibilitychange',refresh);return()=>document.removeEventListener('visibilitychange',refresh)},[]);
 const instructions=lesson?.blocks.filter(b=>b.key.endsWith('-instructions'))||[];
 return <section className="lesson-shell lesson-oop python-task"><button className="text-button" onClick={onBack}><ArrowLeft size={18}/>{language==='ru'?'К задачам':'Masalalarga'}</button>
 {error?<><p role="alert">{error==='access_required'?t.locked:t.error}</p><button onClick={error==='access_required'?onLogin:()=>setRetry(n=>n+1)}>{error==='access_required'?t.login:t.retry}</button></>:lesson&&accessStatus==='approved'?<>
 <h1>{displayTitle(lesson.subject,lesson.title)}</h1><p className="python-task-summary">{lesson.summary}</p><a className="python-theory-link" href={`#/${lesson.subject}/lessons/${lesson.related?.[0]?.slug||taskLessons[requestSlug]||'oop-class-instance'}`}>{language==='ru'?'Повторить теорию':'Nazariyani takrorlash'}</a>
 {lesson.can_view_teacher_answers&&instructions.length>0&&<TaskExportButtons lesson={lesson} language={language}/>}
 {instructions.map((instruction)=>{
  const key=instruction.key.replace(/-instructions$/,''),[title,...paragraphs]=instruction.text.split('\n\n');
  const starter=lesson.blocks.find(b=>b.key===key+'-starter'),source=lesson.blocks.find(b=>b.key===key+'-source'),check=lesson.blocks.find(b=>b.key===key+'-check');
  return <section className="python-task-item" key={key} aria-labelledby={`task-title-${key}`} data-task={key}>
   <div className="python-task-title"><h2 id={`task-title-${key}`}>{title}</h2></div>
   <div className="python-task-instructions"><small>{language==='ru'?'Условие задачи':'Masala sharti'}</small>{paragraphs.map((paragraph,i)=><p key={i}>{paragraph.includes('`')?<TaskText text={paragraph}/>:<OopInlineText text={paragraph}/>}</p>)}</div>
   {source&&<div className="python-task-source"><h3>{source.text}</h3><Code code={source.code} language={language}/></div>}
   {instruction.hint&&<details className="python-hint"><summary>{t.hint}</summary><p>{instruction.hint}</p></details>}
   {check&&<div className="python-task-check"><h3>{check.text}</h3><Code code={check.code} language={language}/><p>{language==='ru'?'Вставьте этот фрагмент после своего класса в редакторе ниже и запустите код, чтобы проверить свой класс.':'Bu parchani pastdagi muharrirda o‘z klassingizdan keyin joylashtiring va klassingizni tekshirish uchun kodni bajaring.'}</p></div>}
   {instruction.config.output!==undefined&&<div className="python-expected"><span>{language==='ru'?'Пример вывода':'Chiqish namunasi'}</span><pre>{instruction.config.output}</pre></div>}
   {instruction.config.stdin!==undefined&&<div className="python-expected"><span>{language==='ru'?'Пример входных данных':'Kirish namunasi'}</span><pre>{instruction.config.stdin}</pre></div>}
   <PythonWorkspace key={`${requestSlug}-${key}-${generation}`} initial={starter?.code||''} initialInput={instruction.config.stdin||''} initialFiles={instruction.config.files||[]} language={language}/>
   {lesson.can_view_teacher_answers&&<TeacherSolution key={`${requestSlug}-${key}-${language}-${generation}`} slug={requestSlug} taskKey={key} language={language}/>}
  </section>;
 })}
 </>:<p role="status">{t.loading}</p>}</section>;
}
