/** Small local HTML snippets, inspired by Emmet. No network or executable templates. */
export type CodeSuggestion={label:string;text:string;start:number;end:number;caret:number;selectionEnd?:number;detail?:string};
const tags=['html','head','meta','title','body','header','main','footer','section','article','aside','nav','h1','h2','h3','h4','h5','h6','p','div','span','strong','em','small','code','pre','a','img','link','ul','ol','li','table','caption','thead','tbody','tfoot','tr','th','td','form','fieldset','legend','label','input','select','option','textarea','button','br','hr'];
const voidTags=new Set(['meta','img','input','br','hr','link']);
const marker='\uE000';
const documentSnippet='<!DOCTYPE html>\n<html lang="en">\n<head>\n    <meta charset="UTF-8">\n    <meta name="viewport" content="width=device-width, initial-scale=1.0">\n    <title>Document</title>\n</head>\n<body>\n    '+marker+'\n</body>\n</html>';
const snippets:Record<string,string>={
 '!':documentSnippet,'html:5':documentSnippet,
 input:`<input type="text">${marker}`,
 a:`<a href="${marker}"></a>`,img:`<img src="${marker}" alt="">`,
 link:`<link rel="stylesheet" href="${marker}style.css">`,'link:css':`<link rel="stylesheet" href="${marker}style.css">`,
 form:`<form action="${marker}"></form>`,'form:get':`<form action="${marker}" method="get"></form>`,'form:post':`<form action="${marker}" method="post"></form>`,
 label:`<label for="${marker}"></label>`,textarea:`<textarea name="${marker}" id="" cols="30" rows="10"></textarea>`,
 button:`<button>${marker}</button>`,'button:submit':`<button type="submit">${marker}</button>`,'button:button':`<button type="button">${marker}</button>`,
 'meta:utf':`<meta charset="UTF-8">${marker}`,'meta:vp':`<meta name="viewport" content="width=device-width, initial-scale=1.0">${marker}`
};
for(const type of ['text','email','password','number','checkbox','radio','file','date','submit','reset','button','hidden','search','tel','url'])snippets['input:'+type]=`<input type="${type}">${marker}`;
const names=[...tags,...Object.keys(snippets).filter(key=>!tags.includes(key))];
const attributes:Record<string,string[]>={
 input:['type','name','id','value','placeholder','required','disabled','readonly','checked','min','max','step','accept','autocomplete'],
 a:['href','target','title'],img:['src','alt','width','height'],form:['action','method','enctype'],label:['for'],
 textarea:['name','id','rows','cols','placeholder','required'],select:['name','id','required','multiple'],option:['value','selected'],
 button:['type','disabled','name','value'],html:['lang'],meta:['charset','name','content'],link:['rel','href'],
 th:['scope','colspan','rowspan'],td:['colspan','rowspan'],ol:['start'],li:['value']
};
const booleanAttributes=new Set(['required','disabled','readonly','checked','selected','multiple']);
const attributeValues:Record<string,string[]>={
 'input:type':['text','email','password','number','checkbox','radio','file','date','submit','reset','button','hidden','search','tel','url'],
 'button:type':['button','submit','reset'],'form:method':['get','post'],'form:enctype':['application/x-www-form-urlencoded','multipart/form-data','text/plain'],
 'a:target':['_blank','_self','_parent','_top'],'th:scope':['col','row','colgroup','rowgroup'],'html:lang':['ru','uz','en'],
 'link:rel':['stylesheet'],'input:autocomplete':['on','off','name','email','username','current-password','new-password']
};

function template(abbreviation:string):string|null{
 if(snippets[abbreviation])return snippets[abbreviation];
 const match=abbreviation.match(/^([a-z][\w-]*)?((?:[.#][\w-]+)*)$/i);if(!match)return null;
 const tag=match[1]||(match[2]?'div':'');if(!tags.includes(tag))return null;
 let result=snippets[tag]||(voidTags.has(tag)?`<${tag}>${marker}`:`<${tag}>${marker}</${tag}>`);
 const id=match[2].match(/#([\w-]+)/)?.[1],classes=[...match[2].matchAll(/\.([\w-]+)/g)].map(x=>x[1]);
 const attrs=(id?` id="${id}"`:'')+(classes.length?` class="${classes.join(' ')}"`:'');
 if(attrs)result=result.replace(`<${tag}`,`<${tag}${attrs}`);
 return result;
}

function expand(abbreviation:string,indent:string){
 // A bounded subset of the familiar parent > child and *repeat notation.
 const parts=abbreviation.split('>');if(parts.length>6)return null;
 function node(index:number):string|null{
  const match=parts[index].match(/^(.*?)(?:\*(\d+))?$/);if(!match)return null;
  const count=match[2]?Number(match[2]):1;if(count<1||count>20)return null;
  const source=template(match[1]);if(!source)return null;
  if(index===parts.length-1)return (source.length+1)*count<=20000?Array(count).fill(source).join('\n'):null;
  const tag=source.match(/^<([a-z][\w-]*)/i)?.[1];if(!tag||voidTags.has(tag)||!source.endsWith(`</${tag}>`))return null;
  const children=node(index+1);if(children===null)return null;
  // Nest only into the content position, not an attribute placeholder.
  const opening=source.slice(0,source.indexOf('>')+1).replaceAll(marker,'');
  const nested=opening+'\n'+children.split('\n').map(line=>'    '+line).join('\n')+`\n</${tag}>`;
  return (nested.length+1)*count<=20000?Array(count).fill(nested).join('\n'):null;
 }
 const raw=node(0);if(raw===null)return null;
 const indented=raw.split('\n').map((line,n)=>n?indent+line:line).join('\n');
 const caret=indented.indexOf(marker),text=indented.replaceAll(marker,'');
 return {text,offset:caret<0?text.length:caret};
}

/** Finds an unfinished tag while respecting quoted > and HTML comments. */
function partialTag(before:string):{start:number;source:string}|null|'comment'{
 let start=-1,quote='',comment=false;
 for(let i=0;i<before.length;i++){
  if(comment){if(before.slice(i,i+3)==='-->'){comment=false;i+=2}continue}
  if(start>=0){if(quote){if(before[i]===quote)quote=''}else if(before[i]==='"'||before[i]==="'")quote=before[i];else if(before[i]==='>')start=-1;continue}
  if(before.slice(i,i+4)==='<!--'){comment=true;i+=3}else if(before[i]==='<')start=i;
 }
 if(comment)return 'comment';
 return start<0?null:{start,source:before.slice(start)};
}
function suggestion(label:string,start:number,end:number,text:string,caret:number):CodeSuggestion{
 return {label,start,end,text,caret,detail:text.length>180?text.slice(0,177)+'…':text};
}
export function htmlSuggestions(code:string,caret:number,explicit=false):CodeSuggestion[]{
 const before=code.slice(0,caret),partial=partialTag(before),suffix=code.slice(caret);
 if(partial==='comment')return [];
 if(partial){
  const tagMatch=partial.source.match(/^<(\/?)([a-zA-Z0-9]*)$/);
  if(tagMatch){
   const closing=tagMatch[1]==='/',prefix=tagMatch[2].toLowerCase();if(!explicit&&!prefix)return [];
   const candidates=tags.filter(tag=>tag.startsWith(prefix)&&(!closing||!voidTags.has(tag))).sort((a,b)=>Number(b===prefix)-Number(a===prefix));
   return candidates.slice(0,8).map(tag=>{
    if(closing||suffix.startsWith('>')){
     const text=`<${closing?'/':''}${tag}`+(suffix.startsWith('>')?'':'>');
     return suggestion(closing?`</${tag}>`:`<${tag}>`,partial.start,caret,text,partial.start+text.length+(suffix.startsWith('>')?1:0));
    }
    const expanded=expand(tag,'')!;return suggestion(`<${tag}>`,partial.start,caret,expanded.text,partial.start+expanded.offset);
   });
  }
  const opening=partial.source.match(/^<([a-z][\w-]*)\s/i);if(!opening)return [];
  const tag=opening[1].toLowerCase();
  const quoted=partial.source.match(/\b([\w-]+)\s*=\s*(["'])([^"']*)$/);
  if(quoted){const prefix=quoted[3],start=caret-prefix.length;return (attributeValues[tag+':'+quoted[1]]||[]).filter(v=>v.startsWith(prefix)).slice(0,8).map(v=>suggestion(v,start,caret,v,start+v.length))}
  const attr=partial.source.match(/\s([a-zA-Z-]*)$/);if(!attr)return [];
  const prefix=attr[1],start=caret-prefix.length;
  const existing=new Set([...partial.source.slice(0,-prefix.length||undefined).matchAll(/\s([\w-]+)(?:\s*=|(?=\s|$))/g)].map(x=>x[1]));
  return [...new Set([...(attributes[tag]||[]),'class','id','title'])].filter(name=>name.startsWith(prefix)&&!existing.has(name)).slice(0,10).map(name=>{
   const hasEquals=/^\s*=/.test(suffix),text=hasEquals||booleanAttributes.has(name)?name:name+'=""';
   return suggestion(name,start,caret,text,start+(text.endsWith('=""')?text.length-1:text.length));
  });
 }
 // Deliberately also suggest within ordinary text nodes, per the owner's request.
 // Space never accepts a completion: only explicit selection / Enter does.
 const word=before.match(/(?:^|[\s>])([!.#a-zA-Z][\w:!.#>*-]*)$/);if(!word)return [];
 const prefix=word[1],start=caret-prefix.length;
 const indent=before.slice(before.lastIndexOf('\n')+1).match(/^ */)?.[0]||'';
 const direct=expand(prefix,indent);
 const candidates=names.filter(name=>name.startsWith(prefix)).sort((a,b)=>Number(b===prefix)-Number(a===prefix));
 if(direct&&!candidates.includes(prefix))candidates.unshift(prefix);
 return candidates.slice(0,8).flatMap(name=>{const result=expand(name,indent);return result?[suggestion(name,start,caret,result.text,start+result.offset)]:[]});
}
