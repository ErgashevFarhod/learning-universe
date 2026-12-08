import {useState} from 'react';
import type {InlineExercise} from './learning';
import type {Language} from './worlds';
import {PythonWorkspace} from './PythonWorkspace';

export function PythonInlinePractice({items,language,scope,drafts,onChange}:{items:InlineExercise[];language:Language;scope:string;drafts:Record<string,string>;onChange:(key:string,value:string)=>void}){
 const [open,setOpen]=useState(false),[visited,setVisited]=useState(false);
 const ru=language==='ru';
 return <details className="python-inline-practice" open={open} onToggle={e=>{setOpen(e.currentTarget.open);if(e.currentTarget.open)setVisited(true)}}>
  <summary>{ru?'Закрепить · 2 задания':'Mustahkamlash · 2 ta mashq'}</summary>
  {visited&&<div className="python-inline-body"><p className="python-inline-note">{ru?'Необязательная практика этого раздела. Можно выполнить сейчас или продолжить чтение. Сравните свой вывод с ожидаемым: запуск сам по себе не проверяет решение.':'Bu bo‘limning ixtiyoriy mashqlari. Hozir bajaring yoki o‘qishni davom ettiring. Chiqishingizni kutilgan natijaga solishtiring: bajarishning o‘zi yechimni tekshirmaydi.'}</p>
  {items.map((task,i)=>{const key=scope+':'+task.id;return <section className="python-inline-task" key={key} aria-label={`${ru?'Задание':'Mashq'} ${i+1}`}>
   <h4>{ru?'Задание':'Mashq'} {i+1}</h4><p>{ru?task.prompt_ru:task.prompt_uz}</p>
   <div className="python-expected"><span>{ru?'Ожидаемый вывод':'Kutilgan natija'}</span><pre>{task.expected_output}</pre></div>
   {task.sample_input!==undefined&&<div className="python-expected"><span>{ru?'Пример входных данных':'Kirish ma’lumoti namunasi'}</span><pre>{task.sample_input}</pre></div>}
   <PythonWorkspace initialFiles={drafts[key+':files']?JSON.parse(drafts[key+':files']):task.files??[]} onFilesChange={files=>onChange(key+':files',JSON.stringify(files))} initialInput={drafts[key+':stdin']??task.sample_input??''} onInputChange={value=>onChange(key+':stdin',value)} initial={drafts[key]??task.starter} language={language} onCodeChange={value=>onChange(key,value)}/>
  </section>})}</div>}
 </details>;
}
