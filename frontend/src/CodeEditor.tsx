import {useEffect,useId,useRef,useState} from 'react';
import {EditorState} from '@codemirror/state';
import {EditorView} from '@codemirror/view';
import {startCompletion} from '@codemirror/autocomplete';
import {editorExtensions} from './editorEngine';
import type {Language} from './worlds';
export {codeSuggestions,indentCode} from './editorSuggestions';
const words={
 ru:{help:'Tab — подсказка или 4 пробела · Shift+Tab — убрать отступ · Enter — принять подсказку · h1, input, ! — сокращения · Esc, затем Tab — выйти из редактора',keys:'Ctrl/Cmd+Z — отмена · Ctrl/Cmd+Shift+Z — возврат · Ctrl/Cmd+Shift+↑/↓ — копия строки · Alt/Option+клик — добавить курсор · Esc — один курсор',suggest:'Подсказки',cursors:'Курсоров'},
 uz:{help:'Tab — maslahat yoki 4 bo‘sh joy · Shift+Tab — chekinishni kamaytirish · Enter — maslahatni qabul qilish · h1, input, ! — qisqartmalar · Esc, keyin Tab — muharrirdan chiqish',keys:'Ctrl/Cmd+Z — bekor qilish · Ctrl/Cmd+Shift+Z — qaytarish · Ctrl/Cmd+Shift+↑/↓ — satr nusxasi · Alt/Option+bosish — kursor qo‘shish · Esc — bitta kursor',suggest:'Maslahatlar',cursors:'Kursorlar'}
};
export function CodeEditor({label,value,onChange,mode,language}:{label:string;value:string;onChange:(value:string)=>void;mode:'html'|'css'|'python';language:Language}){
 const id=useId(),host=useRef<HTMLDivElement>(null),editor=useRef<EditorView|null>(null),change=useRef(onChange),initial=useRef(value),exitTab=useRef(false);
 const [cursors,setCursors]=useState(1),t=words[language];change.current=onChange;
 useEffect(()=>{
  if(!host.current)return;
  const view=new EditorView({parent:host.current,state:EditorState.create({doc:initial.current,extensions:editorExtensions(mode,label,`${id}-help`,exitTab,next=>change.current(next),setCursors)})});
  editor.current=view;
  return()=>{editor.current=null;view.destroy()};
 },[mode,label,id]);
 useEffect(()=>{initial.current=value;const view=editor.current;if(view&&view.state.doc.toString()!==value)view.dispatch({changes:{from:0,to:view.state.doc.length,insert:value},selection:{anchor:0},userEvent:'input.reset'})},[value]);
 return <div className="code-editor"><div className="code-editor-heading"><label id={`${id}-label`} onClick={()=>editor.current?.focus()}>{label}</label><button type="button" onClick={()=>{const view=editor.current;if(view){view.focus();startCompletion(view)}}}>{t.suggest} <kbd>Ctrl+Space</kbd></button></div>
  <div className="code-editor-surface" ref={host}/>
  <div id={`${id}-help`} className="code-editor-help"><p>{mode==='python'?(language==='ru'?'Tab — подсказка или 4 пробела · Shift+Tab — убрать отступ · Enter — новая строка или подсказка · Esc, затем Tab — выйти':'Tab — maslahat yoki 4 bo‘sh joy · Shift+Tab — chekinishni kamaytirish · Enter — yangi satr yoki maslahat · Esc, keyin Tab — chiqish'):t.help}</p><p>{t.keys}</p>{cursors>1&&<p role="status">{t.cursors}: {cursors}</p>}</div>
 </div>;
}
