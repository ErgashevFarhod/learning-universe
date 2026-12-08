import {useState} from 'react';
import {ArrowLeft,ArrowRight,RotateCcw} from 'lucide-react';
import {lessonText,type OopStep} from './learning';
import type {Language} from './worlds';

/** A trace of an authored Python example, never a Python interpreter. */
export function OopExplorer({steps,language}:{steps:OopStep[];language:Language}){
 const [index,setIndex]=useState(0);
 const t=lessonText[language],step=steps[Math.min(index,steps.length-1)];
 if(!step)return null;
 return <div className="oop-explorer">
  <p className="oop-model-note">{language==='ru'?'Пошаговая модель · Python выполняйте локально':'Qadamli model · Pythonni mahalliy bajaring'}</p>
  <div aria-live="polite" aria-atomic="true">
   <small>{t.step} {index+1} {t.of} {steps.length}</small>
   <h3>{step[`label_${language}`]}</h3>
   <p>{step[`detail_${language}`]}</p>
   <div className="oop-objects">{step.objects.map((object,i)=><section className="oop-object" key={`${index}-${i}`}>
    <h4><code>{object.name}</code></h4>
    <dl>{Object.entries(object.fields).map(([key,value])=><div key={key}><dt><code>{key}</code></dt><dd><code>{value}</code></dd></div>)}</dl>
   </section>)}</div>
  </div>
  <div className="step-controls"><button disabled={index===0} onClick={()=>setIndex(index-1)}><ArrowLeft size={16}/>{t.previous}</button><button onClick={()=>setIndex(0)}><RotateCcw size={16}/>{t.reset}</button><button disabled={index>=steps.length-1} onClick={()=>setIndex(index+1)}>{t.next}<ArrowRight size={16}/></button></div>
 </div>;
}
