import {useEffect,useRef,useState} from 'react';
import {Check,Copy} from 'lucide-react';
import {lessonText} from './learning';
import type {Language} from './worlds';

export function CopyButton({code,language,size=15}:{code:string;language:Language;size?:number}){
 const [status,setStatus]=useState<'copied'|'copyError'|null>(null);
 const timer=useRef<ReturnType<typeof setTimeout>|null>(null),active=useRef(true),t=lessonText[language];
 useEffect(()=>{active.current=true;setStatus(null);return()=>{active.current=false;if(timer.current)clearTimeout(timer.current)}},[code]);
 async function copy(){
  try{await navigator.clipboard.writeText(code);if(!active.current)return;setStatus('copied')}
  catch{if(!active.current)return;setStatus('copyError')}
  if(timer.current)clearTimeout(timer.current);
  timer.current=setTimeout(()=>setStatus(null),2000);
 }
 return <button type="button" onClick={copy} aria-live="polite" data-copy-state={status||'idle'}>{status==='copied'?<Check size={size}/>:<Copy size={size}/>} {status?t[status]:t.copy}</button>;
}
