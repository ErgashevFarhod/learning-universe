import {useEffect, useRef, useState} from 'react';
import {ArrowLeft, Download} from 'lucide-react';
import {api} from './api';
import {lessonText, type Lesson} from './learning';
import {TeacherSolution} from './TeacherSolution';
import {TaskText} from './TaskText';
import type {Language} from './worlds';

export function DjangoTaskView({slug, language, accessStatus, onBack, onLogin}:{
 slug:string;language:Language;accessStatus:string;onBack:()=>void;onLogin:()=>void
}) {
 const [data,setData]=useState<Lesson|null>(null);
 const [error,setError]=useState('');
 const [reload,setReload]=useState(0);
 const ru=language==='ru';
 const t=lessonText[language];
 const silent=useRef(false);
 useEffect(()=>{
  let active=true;
  const quiet=silent.current;silent.current=false;
  if(!quiet)setData(null);
  setError('');
  api<Lesson>(`content/${slug}/?lang=${language}`).then(value=>{
   if(active)setData(value);
  }).catch(e=>{
   if(active)setError(e.message);
  });
  return ()=>{active=false};
 },[slug,language,accessStatus,reload]);
 useEffect(()=>{
  const refresh=()=>{if(!document.hidden){silent.current=true;setReload(n=>n+1)}};
  document.addEventListener('visibilitychange',refresh);
  return ()=>document.removeEventListener('visibilitychange',refresh);
 },[]);
 const back=<button className="text-button" onClick={onBack}><ArrowLeft size={18}/>{ru?'К задачам':'Masalalarga'}</button>;
 if(error)return <section className="lesson-shell django-lesson">{back}<p role="alert">{error==='access_required'?t.locked:t.error}</p><button onClick={error==='access_required'?onLogin:()=>setReload(n=>n+1)}>{error==='access_required'?t.login:t.retry}</button></section>;
 if(!data||accessStatus!=='approved')return <section className="lesson-shell django-lesson">{back}<p role="status">{t.loading}</p></section>;
 const lesson=data.related?.[0];
 return <section className="lesson-shell django-lesson django-tasks">
  {back}
  <div className="dj-lesson-heading">
   
   <h1>{data.title}</h1><p>{data.summary}</p>
   {lesson&&<div className="dj-task-links">
    <a className="text-button" href={`#/django/lessons/${lesson.slug}`}>{ru?'Открыть урок':'Darsni ochish'}</a>
    <a className="text-button" download href={`/api/content/${lesson.slug}/checkpoint/`}><Download size={17}/>{ru?'Скачать исходный проект':'Boshlang‘ich loyihani yuklash'}</a>
   </div>}
  </div>
  {data.blocks.filter(block=>block.key.endsWith('-instructions')).map(block=>{
   const [title,...paragraphs]=block.text.split('\n\n');
   return <article className="dj-note-card" key={block.key}>
    <h2>{title}</h2>
    <div className="dj-explanation">{paragraphs.map((paragraph,i)=><p key={i}><TaskText text={paragraph}/></p>)}</div>
    {data.can_view_teacher_answers&&<TeacherSolution key={language} slug={slug} taskKey={block.key.replace(/-instructions$/,'')} language={language} primaryLabel={block.config.file}/>}
   </article>;
  })}
 </section>;
}
