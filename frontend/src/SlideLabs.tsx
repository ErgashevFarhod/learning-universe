import {useState} from 'react';
import {WebExample} from './WebExample';
import {SemanticMap} from './SemanticMap';
import {lessonText,type Block} from './learning';
import type {Language} from './worlds';
const words={ru:{direction:'Направление',justify:'Главная ось',align:'Поперечная ось',gap:'Промежуток',wrap:'Перенос',head:'Служебная часть',body:'Видимое содержимое',axis:'При row главная ось идёт вдоль строки; при column — вдоль столбца.',reset:'Сбросить настройки'},uz:{direction:'Yo‘nalish',justify:'Asosiy o‘q',align:'Ko‘ndalang o‘q',gap:'Oraliq',wrap:'Yangi qator',head:'Xizmat qismi',body:'Ko‘rinadigan mazmun',axis:'rowda asosiy o‘q qator bo‘ylab, columnda ustun bo‘ylab o‘tadi.',reset:'Sozlamalarni tiklash'}};
function HtmlTree({block,language}:{block:Block;language:Language}){
 const [part,setPart]=useState<'head'|'body'>('body'),t=words[language];
 const code=part==='head'?(block.code.match(/<head>[\s\S]*?<\/head>/i)?.[0] ?? block.code):block.code;
 return <div className="slide-lab"><div className="lab-controls">{(['head','body'] as const).map(name=><button key={name} aria-pressed={part===name} onClick={()=>setPart(name)}>{name} · {t[name]}</button>)}</div><WebExample html={code} language={language}/></div>;
}
function FlexLab({block,language}:{block:Block;language:Language}){
 const [direction,setDirection]=useState('row'),[justify,setJustify]=useState('flex-start'),[align,setAlign]=useState('center'),[gap,setGap]=useState(12),[wrap,setWrap]=useState('nowrap');
 const t=words[language];
 const choices=[{name:t.direction,value:direction,set:setDirection,options:['row','column','row-reverse','column-reverse']},{name:t.justify,value:justify,set:setJustify,options:['flex-start','center','flex-end','space-between','space-around','space-evenly']},{name:t.align,value:align,set:setAlign,options:['stretch','flex-start','center','flex-end']},{name:t.wrap,value:wrap,set:setWrap,options:['nowrap','wrap']}];
 const css=buildFlexCss(direction,justify,align,gap,wrap);
 return <div className="slide-lab"><p className="lab-axis">{t.axis}</p><div className="lab-controls">{choices.map(c=><label key={c.name}>{c.name}<select value={c.value} onChange={e=>c.set(e.target.value)}>{c.options.map(x=><option key={x}>{x}</option>)}</select></label>)}<label>{t.gap}: {gap}px<input type="range" min="0" max="40" value={gap} onChange={e=>setGap(Number(e.target.value))}/></label><button onClick={()=>{setDirection('row');setJustify('flex-start');setAlign('center');setGap(12);setWrap('nowrap')}}>{t.reset}</button></div><WebExample html={block.code} css={css} language={language} previewHeight={460}/></div>;
}
export function buildFlexCss(direction:string,justify:string,align:string,gap:number,wrap:string){
 const width=direction.startsWith('column')&&align==='stretch'?'auto':'104px';
 return `.cards {
  box-sizing: border-box;
  display: flex;
  flex-direction: ${direction};
  justify-content: ${justify};
  align-items: ${align};
  flex-wrap: ${wrap};
  gap: ${gap}px;
  height: 420px;
  min-width: 0;
  padding: 12px;
  border: 2px dashed #7960a8;
}
.card {
  box-sizing: border-box;
  flex: 0 1 auto;
  width: ${width};
  min-width: 0;
  max-width: 100%;
  min-height: 96px;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 12px;
  text-align: center;
  font: 600 16px/1.4 system-ui, sans-serif;
  overflow-wrap: anywhere;
  background: #e8dbff;
  color: #392658;
  border: 1px solid #7960a8;
  border-radius: 8px;
}`;
}
const controlWords={ru:{value:'Значение',width:'Ширина результата',reset:'Сбросить пример',selector:'Выбранный селектор'},uz:{value:'Qiymat',width:'Natija kengligi',reset:'Namunani tiklash',selector:'Tanlangan selektor'}};
function ControlledLab({block,language}:{block:Block;language:Language}){
 const control=block.config.control,first=control?.values[0]||'';
 const [value,setValue]=useState(first);const t=controlWords[language];
 if(!control)return <p>{lessonText[language].missing}</p>;
 let html=block.code,css=block.config.css||'';
 if(block.config.lab==='html-attribute'){
  const document=new DOMParser().parseFromString(html,'text/html'),element=document.body.querySelector(control.selector);
  if(element){
   if(control.property==='tag'){
    const replacement=document.createElement(value);
    for(const attr of Array.from(element.attributes))replacement.setAttribute(attr.name,attr.value);
    replacement.innerHTML=element.innerHTML;element.replaceWith(replacement);
   }else element.setAttribute(control.property,value);
  }
  html=document.body.innerHTML;
 }else if(block.config.lab==='css-selector')css+=`\n${value} { outline: 3px solid #aa85ff; background-color: #f3ebff; }`;
 else css+=`\n${control.selector} { ${control.property}: ${value}; }`;
 return <div className="slide-lab"><div className="lab-controls"><label>{block.config.lab==='css-selector'?t.selector:`${control.property} · ${t.value}`}<select value={value} onChange={e=>setValue(e.target.value)}>{control.values.map(v=><option key={v}>{v}</option>)}</select></label><button onClick={()=>setValue(first)}>{t.reset}</button></div><WebExample html={html} css={css} language={language}/></div>;
}
function ViewportLab({block,language,bulma=false}:{block:Block;language:Language;bulma?:boolean}){
 const [width,setWidth]=useState(320),t=controlWords[language];
 return <div className="slide-lab viewport-lab"><div className="lab-controls"><label>{t.width}<select value={width} onChange={e=>setWidth(Number(e.target.value))}>{(bulma?[320,768,769,1024]:[320,480,640]).map(v=><option value={v} key={v}>{v}px</option>)}</select></label><button onClick={()=>setWidth(320)}>{t.reset}</button></div><WebExample html={block.code} css={block.config.css} language={language} previewWidth={width} bulma={bulma} readable={!bulma}/></div>;
}
// IDs come from validated content metadata, never dynamic code from the DB.
export const slideLabs={ 'html-tree':HtmlTree, 'flexbox':FlexLab, 'html-attribute':ControlledLab, 'css-property':ControlledLab, 'css-selector':ControlledLab, 'viewport':ViewportLab, 'semantic-map':SemanticMap };
export function SlideLab({block,language,bulma=false}:{block:Block;language:Language;bulma?:boolean}){
 const id=block.config.lab;
 if(id==='viewport')return <ViewportLab block={block} language={language} bulma={bulma}/>;
 if(id&&id in slideLabs){const Component=slideLabs[id as keyof typeof slideLabs];return <Component block={block} language={language}/>}
 return <p>{lessonText[language].missing}</p>;
}
