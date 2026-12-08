import {useEffect,useState} from 'react';
import {api} from './api';
import {Code} from './LessonView';
import {TaskText} from './TaskText';
import {lessonText,type Lesson} from './learning';
import type {Language} from './worlds';
import './djangoVisuals.css';

/** «Практика» tab of a Django notes lesson: tasks done on the student's own computer. */
export function DjangoPractice({slug,language,accessStatus}:{slug:string;language:Language;accessStatus:string}){
 const [lesson,setLesson]=useState<Lesson|null>(null),[error,setError]=useState(''),t=lessonText[language],ru=language==='ru';
 useEffect(()=>{let active=true;setError('');api<Lesson>(`content/${encodeURIComponent(slug)}/?lang=${language}`).then(v=>{if(active)setLesson(v)}).catch(e=>{if(active)setError(e.message)});return()=>{active=false}},[slug,language,accessStatus]);
 if(error)return <p role="alert">{error==='access_required'?t.locked:t.error}</p>;
 if(!lesson)return <p role="status">{t.loading}</p>;
 const tasks=lesson.blocks.filter(b=>b.key.endsWith('-instructions'));
 const firstWork=tasks.findIndex(b=>b.key.startsWith('work-'));
 return <section className="dj-practice">
  <h2>{lesson.title}</h2><p>{lesson.summary}</p>
  {firstWork>0&&<h3 className="dj-practice-part">{ru?'Занятие 1 · вместе с учителем':'1-mashg‘ulot · o‘qituvchi bilan'}</h3>}
  {tasks.map((task,i)=>{const [title,...steps]=task.text.split('\n');const prefix=task.key.replace('-instructions','-solution');
   // several solution files: task-01-solution, task-01-solution-2, ...
   const solutions=lesson.blocks.filter(b=>b.key===prefix||b.key.startsWith(prefix+'-'));
   const terminal=solutions.every(b=>(b.config.file||'Терминал').startsWith('Терминал'));
   const number=firstWork>=0&&i>=firstWork?i-firstWork+1:i+1;
   return <div key={task.key}>{i===firstWork&&<h3 className="dj-practice-part">{ru?'Занятие 2 · практикум — сами, в новом проекте':'2-mashg‘ulot · praktikum — mustaqil, yangi loyihada'}</h3>}
   <article className="dj-practice-task"><h3>{number}. {title}</h3><ol>{steps.map(step=><li key={step}><TaskText text={step}/></li>)}</ol>
    {task.hint&&<p className="dj-practice-check"><strong>{ru?'Проверка: ':'Tekshiruv: '}</strong><TaskText text={task.hint}/></p>}
    {solutions.length>0&&<details><summary>{terminal?(ru?'Показать команды':'Buyruqlarni ko‘rsatish'):(ru?'Показать решение':'Yechimni ko‘rsatish')}</summary>{solutions.map(b=><Code key={b.key} code={b.code} label={b.config.file||'Терминал'} language={language}/>)}</details>}
   </article></div>})}
 </section>;
}
