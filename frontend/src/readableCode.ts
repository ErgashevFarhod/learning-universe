/** Display formatting only: preview always renders the original source. */
export function readableHTML(code:string){
 // Sources written by the author on several lines are already readable: keep their lines and indentation.
 if(code.replace(/<(pre|textarea|script|style)\b[\s\S]*?<\/\1\s*>/gi,'').includes('\n'))return code.replace(/\s+$/,'');
 const blocks=new Set('html head body header main footer nav section article aside div h1 h2 h3 h4 h5 h6 p ul ol li table caption thead tbody tfoot tr th td form fieldset legend select option'.split(' '));
 const voids=new Set('area base br col embed hr img input link meta param source track wbr'.split(' '));
 const tokens=code.match(/<(pre|textarea|script|style)\b[^>]*>[\s\S]*?<\/\1\s*>|<!--[\s\S]*?-->|<[^>"']*(?:(?:"[^"]*"|'[^']*')[^>"']*)*>|[^<]+|</gi)||[code];
 const lines:string[]=[];let depth=0,current='',lineDepth=0,inLine=false;
 const flush=()=>{if(current.trim()){lines.push('    '.repeat(Math.max(0,lineDepth))+current.trim());current=''}};
 for(let i=0;i<tokens.length;i++){
  const token=tokens[i],match=token.match(/^<(\/)?([a-z][\w-]*)\b/i),tag=match?.[2].toLowerCase();
  const closing=Boolean(match?.[1]),block=tag&&blocks.has(tag),atomic=/^<(pre|textarea|script|style)\b/i.test(token);
  if(atomic){flush();lines.push('    '.repeat(depth)+token);continue}
  if(block){
   if(closing){depth=Math.max(0,depth-1);if(current.trim()){current+=token;flush()}else{lineDepth=depth;current=token;flush()}}
   else{flush();lineDepth=depth;current=token;if(!voids.has(tag!)&&!token.endsWith('/>'))depth++;const next=tokens.slice(i+1).find(x=>!/^\s+$/.test(x));const nextTag=next?.match(/^<([a-z][\w-]*)/i)?.[1].toLowerCase();if(nextTag&&(blocks.has(nextTag)||['label','button','input','textarea','img'].includes(nextTag)))flush()}
  }else if(tag==='label'||tag==='button'){
   if(closing){current+=token;flush();inLine=false}else{flush();lineDepth=depth;current=token;inLine=true}
  }else if(tag&&voids.has(tag)&&!inLine&&['meta','link','hr','img','input'].includes(tag)){
   flush();lineDepth=depth;current=token;flush();
  }else if(/^\s+$/.test(token)){if(current)current+=' '}
  else{if(!current)lineDepth=depth;current+=token}
 }
 flush();return lines.join('\n');
}
export function readableCSS(code:string){
 const lines:string[]=[];let current='',depth=0,paren=0,quote='',comment=false,escape=false;
 const flush=()=>{if(current.trim())lines.push('    '.repeat(Math.max(0,depth))+current.trim());current=''};
 for(let i=0;i<code.length;i++){
  const char=code[i],next=code[i+1];
  if(comment){current+=char;if(char==='*'&&next==='/'){current+=next;i++;comment=false}continue}
  if(quote){current+=char;if(escape){escape=false;continue}if(char==='\\')escape=true;else if(char===quote)quote='';continue}
  if(char==='/'&&next==='*'){current+='/*';i++;comment=true;continue}
  if(char==='"'||char==="'"){quote=char;current+=char;continue}
  if(char==='('||char==='['){paren++;current+=char;continue}
  if(char===')'||char===']'){paren=Math.max(0,paren-1);current+=char;continue}
  if(!paren&&char==='{'){current=current.trimEnd()+' {';flush();depth++;continue}
  if(!paren&&char==='}'){flush();depth=Math.max(0,depth-1);current='}';flush();continue}
  if(!paren&&char===';'){current+=';';flush();continue}
  if(/\s/.test(char)){if(current&&!current.endsWith(' '))current+=' ';continue}
  current+=char;
 }
 flush();return lines.join('\n');
}
