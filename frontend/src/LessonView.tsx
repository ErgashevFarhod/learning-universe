import {displayTitle} from './displayTitle';
import {useEffect,useRef,useState,useId,type FormEvent} from 'react';
import {ArrowLeft,ArrowRight,RotateCcw,Monitor,Check} from 'lucide-react';
import {api} from './api';
import {OopExplorer} from './OopExplorer';
import {OopIllustration,OopConceptTable} from './OopIllustration';
import {OopVisual} from './OopVisuals';
import {LessonParagraph} from './OopText';
import {CopyButton} from './CopyButton';
import {PythonIllustration} from './PythonIllustration';
import {PythonInlinePractice} from './PythonInlinePractice';
import type {Language} from './worlds';
import {lessonText,tabs,resolveIndex,type Lesson,type Block,type LessonTab} from './learning';

function Paragraphs({text,headed=false}:{text:string;headed?:boolean}){return <>{text.split('\n\n').map((p,i)=>headed&&i===0?<h3 key={i}>{p}</h3>:<LessonParagraph key={i} text={p} oop={headed}/>)}</>}
export function Code({code,language,output,label='Python',added,calls}:{code:string;language:Language;output?:string;label?:string;added?:number[];calls?:number[]}){
 return <div className="code-example"><div className="code-toolbar"><span>{label}</span><CopyButton code={code} language={language} size={14}/></div><pre><code>{code.split('\n').map((line,i)=><span className={calls?.includes(i+1)?'code-line is-call':added?.includes(i+1)?'code-line is-added':'code-line'} key={i}><span className="line-number" aria-hidden="true">{i+1}</span><span>{line.split(/("[^"\n]*"|\b(?:print|len)\b|\b\d+\b)/g).map((token,j)=><span key={j} className={token.startsWith('"')?'token-string':/^(print|len)$/.test(token)?'token-function':/^\d+$/.test(token)?'token-number':undefined}>{token}</span>)}</span></span>)}</code></pre>{added?.length&&!calls?<p className="code-added-note">{language==='ru'?'Зелёным — строки, которые добавляем':'Yashil — qo‘shiladigan qatorlar'}</p>:null}{output!==undefined&&<div className="oop-output"><strong>{language==='ru'?'Проверенный вывод':'Tekshirilgan natija'}</strong><pre>{output}</pre></div>}</div>;
}
function TheoryContent({block,language,headed}:{block:Block;language:Language;headed:boolean}){
 if(!headed||!block.code)return <><Paragraphs text={block.text} headed={headed}/>{block.code&&<Code code={block.code} language={language} output={block.config.output}/>}</>;
 const [heading,...paragraphs]=block.text.split('\n\n');
 const split=block.config.code_after??0;
 const analysis=paragraphs.slice(split);
 return <><h3>{heading}</h3>{paragraphs.slice(0,split).map((text,i)=><LessonParagraph text={text} oop key={`before-${i}`}/>)}<div className={`oop-code-discussion${analysis.length?'':' code-only'}`}><div className="oop-code-column">{block.config.stdin!==undefined&&<div className="python-expected"><span>{language==='ru'?'Входные данные примера':'Misolning kirish ma’lumoti'}</span><pre>{block.config.stdin}</pre></div>}{block.config.files?.map(file=><Code key={file.name} label={file.name} code={file.code} language={language}/>)}<Code label={block.config.files?.length?'main.py':'Python'} code={block.code} language={language} output={block.config.output}/></div>{analysis.length>0&&<div className="oop-code-analysis" aria-label={language==='ru'?'Разбор кода':'Kod tahlili'}>{analysis.map((text,i)=><LessonParagraph text={text} oop key={i}/>)}</div>}</div></>;

}
export function ListExplorer({items,language}:{items:string[];language:Language}){
 const [input,setInput]=useState('0'),[step,setStep]=useState(0),t=lessonText[language],id=useId();
 const resolved=resolveIndex(items.length,input);
 const description=!resolved.validInput?t.integer:step===0?t.start:!resolved.valueExists?t.bounds:step===1?t.locate:t.finish;
 return <div className="list-explorer"><div className="explorer-controls"><label htmlFor={id}>{t.index}<input id={id} value={input} inputMode="text" maxLength={7} onChange={e=>{setInput(e.target.value);setStep(0)}}/></label><span className="expression">names[{input||'?'}]</span><span>{t.counter}: {items.length}</span></div>
 <div className="list-cells">{items.map((value,i)=><div key={i} className={`list-cell ${step>0&&resolved.valueExists&&resolved.position===i?'selected':''}`}><span>{i}</span><strong>{value}</strong><span>{i-items.length}</span></div>)}</div>
 <div className="step-description" aria-live="polite"><small>{t.step} {step+1} {t.of} 3</small><p>{description}</p>{step===2&&resolved.valueExists&&<output>{t.result}: <code>"{items[resolved.position!]}"</code></output>}{step>0&&resolved.validInput&&!resolved.valueExists&&<code>IndexError</code>}</div>
 <div className="step-controls"><button disabled={step===0} onClick={()=>setStep(step-1)}><ArrowLeft size={16}/>{t.previous}</button><button onClick={()=>{setStep(0);setInput('0')}}><RotateCcw size={16}/>{t.reset}</button><button disabled={step===2||!resolved.validInput} onClick={()=>setStep(step+1)}>{t.next}<ArrowRight size={16}/></button></div></div>;
}
export function Practice({block,slug,language,preview,headed}:{headed?:boolean;preview:boolean;block:Block;slug:string;language:Language}){
 const [answer,setAnswer]=useState(''),[result,setResult]=useState<boolean|null>(null),[hint,setHint]=useState(false),[busy,setBusy]=useState(false),[error,setError]=useState('');
 const t=lessonText[language],id=useId();
 async function check(e:FormEvent){e.preventDefault();setBusy(true);setError('');try{const r=await api<{correct:boolean}>(`content/${slug}/answer/${block.key}/`,{answer,language,...(preview?{preview:'1'}:{})});setResult(r.correct);if(!r.correct)setHint(true)}catch(e){setError(e instanceof Error&&e.message==='access_required'?'locked':'attemptError')}finally{setBusy(false)}}
 return <div><TheoryContent block={block} language={language} headed={!!headed}/><form className="practice-form" onSubmit={check}><label htmlFor={id}>{t.answer}<input id={id} value={answer} disabled={busy} required pattern="-?[0-9]{1,6}" maxLength={7} onChange={e=>{setAnswer(e.target.value);setResult(null);setError('')}}/></label><button disabled={busy} className="lesson-primary">{busy?t.checking:t.check}<Check size={16}/></button></form><div aria-live="polite">{result!==null&&<p className={result?'answer-correct':'answer-incorrect'}>{result?t.correct:t.incorrect}</p>}{error&&<p role="alert">{error==='locked'?t.locked:t.attemptError}</p>}</div>{block.hint&&<><button className="hint-toggle" onClick={()=>setHint(!hint)} aria-expanded={hint}>{t.hint}</button>{hint&&<p className="hint-body">{block.hint}</p>}</>}</div>;
}
export function LessonView({slug,language,onBack,onLogin,accessStatus}:{accessStatus:string;slug:string;language:Language;onBack:()=>void;onLogin:()=>void}){
 const [data,setData]=useState<{language:Language;lesson:Lesson}|null>(null),[error,setError]=useState(''),[retry,setRetry]=useState(0),[tab,setTab]=useState<LessonTab>('theory'),[presentation,setPresentation]=useState(false),[revealed,setRevealed]=useState(1);
 const [drafts,setDrafts]=useState<Record<string,string>>({});
 const silent=useRef(false);
 useEffect(()=>setDrafts({}),[slug,accessStatus]);
 const t=lessonText[language];
 const preview=new URLSearchParams(window.location.search).get('preview')==='1';
 useEffect(()=>{let active=true;const quiet=silent.current;silent.current=false;setError('');if(!quiet)setData(null);api<Lesson>(`content/${encodeURIComponent(slug)}/?lang=${language}${preview?'&preview=1':''}`).then(lesson=>{if(active)setData({lesson,language})}).catch(e=>{if(active){setError(e.message);if(e.message==='access_required')setDrafts({})}});return()=>{active=false}},[slug,language,retry,accessStatus,preview]);
 // When returning to a hidden tab, re-check authorization before showing cached content.
 useEffect(()=>{const refresh=()=>{if(!document.hidden){silent.current=true;setRetry(n=>n+1)}};document.addEventListener('visibilitychange',refresh);return()=>document.removeEventListener('visibilitychange',refresh)},[]);
 const back=<button className="text-button" onClick={onBack}><ArrowLeft size={18}/>{t.back}</button>;
 if(error)return <section className="lesson-shell">{back}<p role="alert">{error==='access_required'?t.locked:error==='not_found'?t.missing:t.error}</p><button className="lesson-primary" onClick={error==='access_required'?onLogin:()=>setRetry(n=>n+1)}>{error==='access_required'?t.login:t.retry}</button></section>;
 if(!data||data.language!==language)return <section className="lesson-shell">{back}<p role="status">{t.loading}</p></section>;
 const lesson=data.lesson,pythonNotes=lesson.subject==='python'&&lesson.blocks.some(b=>b.config.lesson_format==='python-notes'),notes=lesson.subject==='oop'||pythonNotes,visibleTabs:readonly LessonTab[]=notes?['theory','practice']:tabs;
 const activeTab=visibleTabs.includes(tab)?tab:'theory';
 const inPractice=(b:Block)=>b.kind==='practice'||!!b.config.practice_tab;
 const blocks=lesson.blocks.filter(b=>notes?(activeTab==='theory'?!inPractice(b):inPractice(b)):b.kind===activeTab),shown=presentation?blocks.slice(0,revealed):blocks;
 return <section className={`lesson-shell ${notes?'lesson-oop':''} ${pythonNotes?'lesson-python':''} ${presentation?'presentation-mode':''}`}>
 <div className="lesson-topline">{back}<button className="presentation-toggle" aria-pressed={presentation} onClick={()=>{setPresentation(!presentation);setRevealed(1)}}><Monitor size={17}/>{presentation?t.exit:t.present}</button></div>
 <div className="lesson-heading"><h1>{displayTitle(lesson.subject,lesson.title)}</h1><p>{lesson.summary}</p></div>
 {!presentation&&<div className="lesson-context"><div><h2>{t.before}</h2><p>{lesson.prerequisites}</p></div><div><h2>{t.goal}</h2><p>{lesson.objectives}</p></div></div>}
 {pythonNotes&&!presentation&&<details className="python-outline"><summary>{language==='ru'?'Разделы урока':'Dars bo‘limlari'}</summary><nav aria-label={t.content}>{lesson.blocks.filter(b=>b.kind==='theory').map(b=><button className="text-button" key={b.key} onClick={()=>{setTab('theory');requestAnimationFrame(()=>document.getElementById(`lesson-block-${b.key}`)?.scrollIntoView({block:'start'}))}}>{b.text.split('\n\n')[0]}</button>)}</nav></details>}
 <div className={`lesson-tabs ${notes?'oop-tabs':''}`} role="tablist" aria-label={t.content}>{visibleTabs.map((name,i)=><button key={name} role="tab" id={`tab-${name}`} aria-controls={`panel-${name}`} aria-selected={activeTab===name} tabIndex={activeTab===name?0:-1} onKeyDown={e=>{const next=e.key==='ArrowRight'?visibleTabs[(i+1)%visibleTabs.length]:e.key==='ArrowLeft'?visibleTabs[(i+visibleTabs.length-1)%visibleTabs.length]:e.key==='Home'?visibleTabs[0]:e.key==='End'?visibleTabs[visibleTabs.length-1]:null;if(next){e.preventDefault();setTab(next);setRevealed(1);document.getElementById(`tab-${next}`)?.focus()}}} onClick={()=>{setTab(name);setRevealed(1)}}>{t[name]}</button>)}</div>
 <div role="tabpanel" id={`panel-${activeTab}`} aria-labelledby={`tab-${activeTab}`} tabIndex={0} className="lesson-panel">{shown.length===0?<p>{t.empty}</p>:shown.map(block=><article id={`lesson-block-${block.key}`} key={block.key} className="learning-block" data-block-key={block.key}>{block.kind==='practice'?<Practice headed={notes} preview={preview} block={block} slug={slug} language={language}/>:<>{block.config.pdf_page&&<small className="oop-source-page">{language==='ru'?'Документ · страница':'Hujjat · bet'} {block.config.pdf_page}</small>}<TheoryContent block={block} language={language} headed={notes}/>{pythonNotes&&block.config.expected_error&&<p className="python-expected-error">{language==='ru'?'Намеренная ошибка в примере':'Misoldagi ataylab qoldirilgan xato'}: <code>{block.config.expected_error}</code></p>}{block.config.oop_visual&&<OopVisual kind={block.config.oop_visual} language={language}/>}{block.config.diagram&&<OopIllustration variant={block.config.diagram} language={language}/>} {block.config.table==='objects'&&<OopConceptTable language={language}/>} {block.config.task_slug&&<a className="oop-task-link" href={`#/oop/tasks/${block.config.task_slug}`}>{block.config.practice_tab?(language==='ru'?'Открыть задачи урока':'Dars masalalarini ochish'):(language==='ru'?'Открыть задачу с Python':'Pythonli masalani ochish')}<ArrowRight size={16}/></a>} {block.visualization==='oop-state'&&block.config.steps&&<OopExplorer steps={block.config.steps} language={language}/>} {block.visualization==='list-index'&&block.config.items&&<ListExplorer items={block.config.items} language={language}/>}{pythonNotes&&block.config.python_visual&&<PythonIllustration variant={block.config.python_visual} language={language}/>} {pythonNotes&&block.config.inline_practice&&<PythonInlinePractice items={block.config.inline_practice} language={language} scope={slug+':'+block.key} drafts={drafts} onChange={(key,value)=>setDrafts(old=>({...old,[key]:value}))}/>} </>}</article>)}{activeTab==='practice'&&<p className="session-note">{t.notSaved}</p>}</div>
 {presentation&&<div className="presentation-controls"><span>{Math.min(revealed,blocks.length)} / {blocks.length}</span><button onClick={()=>setRevealed(1)}>{t.reset}</button><button disabled={revealed>=blocks.length} onClick={()=>setRevealed(revealed+1)}>{revealed>=blocks.length?t.allShown:t.show}<ArrowRight size={16}/></button></div>}
 </section>;
}
