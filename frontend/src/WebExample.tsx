import {useEffect,useMemo,useRef,useState} from 'react';
import {RotateCcw} from 'lucide-react';
import {HtmlCode,previewDocument} from './HtmlPreview';
import {readableHTML,readableCSS} from './readableCode';
import {lessonText} from './learning';
import type {Language} from './worlds';
import {CopyButton} from './CopyButton';
export function WebExample({html,css='',language,title='HTML',previewWidth,previewHeight,readable=true,bulma=false,added}:{html:string;added?:number[];css?:string;language:Language;title?:string;previewWidth?:number;previewHeight?:number;readable?:boolean;bulma?:boolean}){
 const t=lessonText[language],[version,setVersion]=useState(0);
 const frame=useRef<HTMLIFrameElement>(null),[actualWidth,setActualWidth]=useState(0);
 useEffect(()=>{if(!previewWidth||!frame.current)return;const element=frame.current;const measure=()=>setActualWidth(Math.round(element.getBoundingClientRect().width));measure();if(typeof ResizeObserver==='undefined')return;const observer=new ResizeObserver(measure);observer.observe(element);return()=>observer.disconnect()},[previewWidth,version]);
 const page=/^<!DOCTYPE/i.test(html);
 const src=useMemo(()=>previewDocument(html,css,bulma),[html,css,bulma]);
 return <div className={`web-example ${previewWidth?"web-viewport":""}`}><div className="web-sources">{[[page?'index.html':'HTML',readable?readableHTML(html):html],...(css?[[page?'style.css':'CSS',readable?readableCSS(css):css]]:[])].map(([label,code],box)=><div className="ref-code" key={label}><div className="ref-toolbar"><span>{label}</span><CopyButton code={code} language={language}/></div><HtmlCode code={code} added={box===0?added:undefined}/>{box===0&&added?.length?<p className="code-added-note">{language==='ru'?'Зелёным — строки, которые добавляем':'Yashil — qo‘shiladigan qatorlar'}</p>:null}</div>)}</div><div className="ref-output"><div className="ref-toolbar"><span>{t.result}{previewWidth&&actualWidth>0?` · ${actualWidth}px`:''}</span><button aria-label={t.reset} onClick={()=>setVersion(n=>n+1)}><RotateCcw size={15}/></button></div><iframe ref={frame} style={{...(previewWidth?{width:`${previewWidth}px`,maxWidth:"100%"}:{}),...(previewHeight?{minHeight:`${previewHeight}px`}:{})}} key={version} title={`${t.result}: ${title}`} sandbox="" referrerPolicy="no-referrer" srcDoc={src}/></div></div>
}
