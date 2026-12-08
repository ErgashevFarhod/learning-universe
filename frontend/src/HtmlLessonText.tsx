import {Fragment} from 'react';

export function HtmlLessonText({text}:{text:string}){
 return <>{text.split(/(\*\*[^*\n]+\*\*|`[^`\n]+`)/u).map((part,index)=>{
  if(index%2===0)return <Fragment key={index}>{part}</Fragment>;
  if(part.startsWith('**'))return <strong key={index}>{part.slice(2,-2)}</strong>;
  return <code className="html-inline-code" key={index}>{part.slice(1,-1)}</code>;
 })}</>;
}
