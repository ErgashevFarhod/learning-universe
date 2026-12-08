import {useEffect,useState} from 'react';
import {api} from './api';
import type {Language} from './worlds';
import type {PythonFile} from './learning';
import {Code} from './LessonView';
type Solution={code:string;files:PythonFile[]};
export function TeacherSolution({slug,taskKey,language,primaryLabel}:{slug:string;taskKey:string;language:Language;primaryLabel?:string}){
 const [open,setOpen]=useState(false),[value,setValue]=useState<Solution|null>(null),[error,setError]=useState(false);
 useEffect(()=>{let active=true;setValue(null);setError(false);if(open)api<Solution>(`content/${slug}/teacher-solution/${taskKey}/`).then(data=>{if(active)setValue(data)}).catch(()=>{if(active){setError(true);setValue(null)}});return()=>{active=false}},[open,slug,taskKey]);
 useEffect(()=>{const clear=()=>{setOpen(false);setValue(null)};document.addEventListener('visibilitychange',clear);return()=>document.removeEventListener('visibilitychange',clear)},[]);
 const ru=language==='ru';
 return <details className="teacher-task-solution" open={open} onToggle={e=>setOpen(e.currentTarget.open)}>
  <summary>{primaryLabel?(ru?'Решение':'Yechim'):(ru?'Решение · только для учителя':'Yechim · faqat o‘qituvchi uchun')}</summary>
  {open&&(error?<p role="alert">{ru?'Нет доступа к решению или оно недоступно. Закройте и откройте блок для повторной проверки.':'Yechimga ruxsat yo‘q yoki u mavjud emas. Qayta tekshirish uchun blokni yopib oching.'}</p>:value?<div><p>{ru?'Один из вариантов решения. Ученикам этот код не передаётся.':'Yechim variantlaridan biri. Bu kod o‘quvchilarga yuborilmaydi.'}</p>{primaryLabel&&<Code label={primaryLabel} code={value.code} language={language}/>}
   {value.files.map(file=><Code key={file.name} label={file.name} code={file.code} language={language}/>)}
   {!primaryLabel&&<Code label={value.files.length?'main.py':'Python'} code={value.code} language={language}/>}</div>:<p role="status">{ru?'Проверяем доступ…':'Ruxsat tekshirilmoqda…'}</p>)}
 </details>;
}
