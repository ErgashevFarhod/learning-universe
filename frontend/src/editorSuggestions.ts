import {htmlSuggestions,type CodeSuggestion} from './htmlSuggestions';
const INDENT='    ';
export function indentCode(value:string,start:number,end:number,remove=false){
 if(start===end){
  if(!remove)return {value:value.slice(0,start)+INDENT+value.slice(end),start:start+4,end:start+4};
  const lineStart=(start===0?0:value.lastIndexOf('\n',start-1)+1);
  const spaces=value.slice(lineStart).match(/^ {1,4}/)?.[0].length||0;
  const caret=start-Math.min(spaces,start-lineStart);
  return {value:value.slice(0,lineStart)+value.slice(lineStart+spaces),start:caret,end:caret};
 }
 const lineStart=(start===0?0:value.lastIndexOf('\n',start-1)+1);
 const last=end>start&&value[end-1]==='\n'?end-1:end;
 const newline=value.indexOf('\n',last),lineEnd=newline<0?value.length:newline;
 const block=value.slice(lineStart,lineEnd).split('\n').map(line=>remove?line.replace(/^ {1,4}/,''):INDENT+line).join('\n');
 return {value:value.slice(0,lineStart)+block+value.slice(lineEnd),start:lineStart,end:lineStart+block.length};
}
const properties=['color','background-color','background-image','font-family','font-size','font-weight','line-height','text-align','text-decoration','width','max-width','min-width','height','min-height','padding','margin','border','border-radius','box-sizing','display','position','top','right','bottom','left','z-index','overflow','opacity','box-shadow','flex-direction','flex-wrap','justify-content','align-items','align-content','align-self','flex','gap','grid-template-columns','transition'];
const values:Record<string,string[]>={'display':['block','inline','inline-block','flex','grid','none'],'position':['static','relative','absolute','fixed','sticky'],'flex-direction':['row','column','row-reverse','column-reverse'],'justify-content':['flex-start','center','flex-end','space-between','space-around','space-evenly'],'align-items':['stretch','flex-start','center','flex-end','baseline'],'flex-wrap':['nowrap','wrap','wrap-reverse'],'box-sizing':['border-box','content-box'],'text-align':['left','center','right','justify'],'overflow':['visible','hidden','auto','scroll']};
type Suggestion=CodeSuggestion;
export function codeSuggestions(code:string,caret:number,mode:'html'|'css',explicit=false):Suggestion[]{
 const before=code.slice(0,caret);
 if(mode==='html')return htmlSuggestions(code,caret,explicit);
 const valueMatch=before.match(/(?:^|[;{])\s*([a-z-]+)\s*:\s*([a-z-]*)$/i);
 if(valueMatch){const prefix=valueMatch[2];if(!explicit&&!prefix)return [];return (values[valueMatch[1]]||[]).filter(v=>v.startsWith(prefix)).map(v=>({label:v,text:v,start:caret-prefix.length,end:caret,caret:caret-prefix.length+v.length})).slice(0,8)}
 const match=before.match(/(?:^|[;{])\s*([a-z-]*)$/i);if(!match||(!explicit&&!match[1]))return [];
 const prefix=match[1],start=caret-prefix.length,hasColon=/^\s*:/.test(code.slice(caret));
 return properties.filter(p=>p.startsWith(prefix)).slice(0,8).map(p=>({label:p,text:p+(hasColon?'':': '),start,end:caret,caret:start+p.length+(hasColon?0:2)}));
}
