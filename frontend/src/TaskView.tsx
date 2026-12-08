import {TaskText} from './TaskText';
import {displayTitle} from './displayTitle';
import {lazy,Suspense,useEffect,useMemo,useRef,useState} from 'react';
import {ArrowLeft,Play,RotateCcw,BookOpen,ChevronDown} from 'lucide-react';
import {api} from './api';
import {lessonText,type Lesson} from './learning';
import type {Language} from './worlds';
import {previewDocument} from './HtmlPreview';
import {WebExample} from './WebExample';
import {TeacherSolution} from './TeacherSolution';
import {TaskExportButtons} from './TaskExportButtons';
import {readableHTML,readableCSS} from './readableCode';
import './tasks.css';
const CodeEditor=lazy(()=>import('./CodeEditor').then(module=>({default:module.CodeEditor})));

const words={
 ru:{back:'К задачам',target:'Образец',targetHint:'Повторите этот результат своим кодом. Решение раскрывается отдельно.',editor:'Ваша работа',html:'Ваш HTML',css:'Ваш CSS',run:'Показать результат',reset:'Начать заново',resetQuestion:'Сбросить введённый код и отметки самопроверки?',result:'Ваш результат',help:'Подсказка и справочник',solution:'Показать пример решения',criteria:'Самопроверка',manual:'Отметки ставите вы. Код и внешний вид автоматически не оцениваются; итог проверьте с преподавателем.',temporary:'Работа и отметки хранятся только пока открыта эта задача. Перед уходом скопируйте код в свои файлы.',preview:'Preview изолирован: JavaScript, внешние ресурсы, переходы и отправка формы отключены. Пути файлов и отправку проверяйте в своём локальном проекте.',loading:'Загружаем задачу…',ready:'Предпросмотр обновлён.',reference:'Открыть справочник',lesson:'Повторить урок',count:'Отмечено',dirty:'Код изменён. Нажмите «Показать результат».',unavailable:'Не удалось получить все части задачи. Сообщите преподавателю.',codeLimit:'Достигнут предел редактора: 20 000 символов на поле.'},
 uz:{back:'Masalalarga',target:'Namuna',targetHint:'Shu natijani o‘z kodingiz bilan takrorlang. Yechim alohida ochiladi.',editor:'Sizning ishingiz',html:'Sizning HTML',css:'Sizning CSS',run:'Natijani ko‘rsatish',reset:'Boshidan boshlash',resetQuestion:'Kiritilgan kod va o‘zini tekshirish belgilarini tiklaysizmi?',result:'Sizning natijangiz',help:'Maslahat va qo‘llanma',solution:'Yechim namunasini ko‘rsatish',criteria:'O‘zini tekshirish',manual:'Belgilarni o‘zingiz qo‘yasiz. Kod va ko‘rinish avtomatik baholanmaydi; yakunni o‘qituvchi bilan tekshiring.',temporary:'Ish va belgilar faqat shu masala ochiq turganda saqlanadi. Ketishdan oldin kodni fayllaringizga nusxalang.',preview:'Preview ajratilgan: JavaScript, tashqi resurslar, o‘tishlar va forma yuborish o‘chirilgan. Fayl yo‘llari va yuborishni mahalliy loyihangizda tekshiring.',loading:'Masala yuklanmoqda…',ready:'Natija yangilandi.',reference:'Qo‘llanmani ochish',lesson:'Darsni takrorlash',count:'Belgilandi',dirty:'Kod o‘zgardi. «Natijani ko‘rsatish»ni bosing.',unavailable:'Masalaning barcha qismlari olinmadi. O‘qituvchiga xabar bering.',codeLimit:'Muharrir chegarasiga yetildi: har maydonda 20 000 belgi.'}
};

type Draft={html:string;css:string;checked:number[]};
type PracticeState={index:number;drafts:Map<string,Draft>};
function Workspace({lesson,language,draft,onDraft,exercise}:{lesson:Lesson;language:Language;draft:Draft|null;onDraft:(draft:Draft)=>void;exercise?:string}){
 const t=words[language],common=lessonText[language];
 const bulma=lesson.subject==='bulma';
 const target=lesson.blocks.find(b=>b.key===(exercise?exercise+'-target':'target'));
 const starter=lesson.blocks.find(b=>b.key==='starter');
 const instructions=lesson.blocks.find(b=>b.key===(exercise?exercise+'-instructions':bulma?'task-01-instructions':'instructions'));
 const criteria=exercise?instructions:lesson.blocks.find(b=>b.key==='criteria');
 const cssTask=Boolean(exercise)&&lesson.subject==='css';
 const bulmaTask=Boolean(exercise)&&bulma;
 const initialHTML=cssTask?target?.code||'':bulmaTask?String(target?.config.starter_html||''):starter?.code.includes('\n')?starter.code:readableHTML(starter?.code||'');
 const initialCSS=cssTask?String(target?.config.starter_css||''):readableCSS(starter?.config.css||'');
 const [html,setHtml]=useState(draft?.html??initialHTML),[css,setCss]=useState(draft?.css??initialCSS);
 const [shown,setShown]=useState({html:draft?.html??initialHTML,css:draft?.css??initialCSS,version:0});
 const [width,setWidth]=useState(0);
 const resultPanel=useRef<HTMLDivElement>(null);
 const [checked,setChecked]=useState<number[]>(draft?.checked||[]),[notice,setNotice]=useState('');
 useEffect(()=>{onDraft({html,css,checked})},[html,css,checked,onDraft]);
 const previewCSS=exercise&&!cssTask?target?.config.css:shown.css;
 const src=useMemo(()=>previewDocument(shown.html,previewCSS,bulma),[shown.html,previewCSS,bulma]);
 if((!target&&!bulma)||(!starter&&!exercise)||!instructions||!criteria)return <p role="alert">{t.unavailable}</p>;
 const checks=criteria.text.split('\n').filter(Boolean);
 const dirty=html!==shown.html||css!==shown.css;
 const hasCSS=(bulma&&!exercise)||lesson.subject==='css'||Boolean(starter?.config.css);
 function reset(){if(!window.confirm(t.resetQuestion))return;setHtml(initialHTML);setCss(initialCSS);setShown(v=>({html:initialHTML,css:initialCSS,version:v.version+1}));setChecked([]);setNotice('')}
 const sample=target&&<section className="task-target" aria-label={t.target}><h2>{t.target}</h2>
  {!exercise&&<p>{t.targetHint}</p>}
  <iframe title={t.target} sandbox="" referrerPolicy="no-referrer" srcDoc={previewDocument(target.code,target.config.css,bulma)}/>
 </section>;
 const output=<div className="ref-output task-output" ref={resultPanel}>
  <div className="ref-toolbar"><span>{exercise?t.result:common.result}</span></div>
  <iframe key={shown.version} title={t.result} style={width?{width:`${width}px`,maxWidth:'100%'}:undefined}
   sandbox="" referrerPolicy="no-referrer" srcDoc={src}/>
 </div>;
 function run(){
  setShown(v=>({html,css,version:v.version+1}));
  setNotice(t.ready);
  if(exercise)resultPanel.current?.scrollIntoView?.({block:'nearest'});
 }
 return <>
  {exercise?<div className="task-intro html-exercise-intro"><h2>{target?.text}</h2><ol>{checks.map(text=><li key={text}><TaskText text={text}/></li>)}</ol>{instructions.hint&&<p className="html-task-tags"><strong>{cssTask?(language==='ru'?'Помощь: понадобятся свойства':'Yordam: kerakli xususiyatlar'):bulmaTask?(language==='ru'?'Помощь: понадобятся классы':'Yordam: kerakli klasslar'):(language==='ru'?'Помощь: понадобятся теги':'Yordam: kerakli teglar')}</strong>{instructions.hint.split(/\s+/).filter(Boolean).map(tag=><code key={tag}>{tag}</code>)}</p>}</div>:<div className="task-intro"><h1>{displayTitle(lesson.subject,lesson.title)}</h1><p><TaskText text={instructions.text}/></p></div>}
  {!exercise&&sample}
  {!exercise&&<details className="task-help"><summary>{t.help}<ChevronDown size={18}/></summary>{bulma&&instructions.hint?<p className="html-task-tags"><strong>{language==='ru'?'Помощь: понадобятся классы':'Yordam: kerakli klasslar'}</strong>{instructions.hint.split(/\s+/).filter(Boolean).map(tag=><code key={tag}>{tag}</code>)}</p>:<p>{instructions.hint}</p>}<a href={`#/${lesson.subject}/reference/${lesson.subject}-reference`}><BookOpen size={16}/>{t.reference}</a>{lesson.related?.map(item=><a key={item.slug} href={`#/${item.subject}/lessons/${item.slug}`}>{t.lesson} · {displayTitle(item.subject,item.title)}</a>)}</details>}
  <section className="task-workspace" aria-label={t.editor}><h2>{t.editor}</h2><p className="task-notice">{t.temporary}</p>
   {exercise&&<div className="html-exercise-previews">{sample}{output}</div>}
   <div className="task-editors"><Suspense fallback={<p role="status">{t.loading}</p>}><CodeEditor label={t.html} value={html} mode="html" language={language} onChange={next=>{setHtml(next);setNotice('')}}/>{hasCSS&&<CodeEditor label={t.css} value={css} mode="css" language={language} onChange={next=>{setCss(next);setNotice('')}}/>}</Suspense></div>
   {(html.length>=20000||css.length>=20000)&&<p role="status">{t.codeLimit}</p>}
   <div className="task-actions"><button className="lesson-primary" onClick={run}><Play size={16}/>{t.run}</button><button className="text-button" onClick={reset}><RotateCcw size={16}/>{t.reset}</button><span role="status">{dirty?t.dirty:notice}</span></div>
   {(bulma||cssTask)&&<label className="task-viewport">{language==='ru'?'Ширина результата':'Natija kengligi'} <select value={width} onChange={e=>setWidth(Number(e.target.value))}>
    <option value={0}>{language==='ru'?'По размеру окна':'Oyna bo‘yicha'}</option>
    {[320,769,900].map(size=><option key={size} value={size}>{size}px</option>)}
   </select></label>}
   {!exercise&&output}<p className="task-notice">{t.preview}</p>
  </section>
  <section className="task-checks" aria-label={t.criteria}><h2>{t.criteria}</h2><p>{t.manual}</p>{checks.map((text,index)=><label key={index}><input type="checkbox" checked={checked.includes(index)} onChange={e=>setChecked(list=>e.target.checked?[...list,index]:list.filter(n=>n!==index))}/><span><TaskText text={text}/></span></label>)}<output>{t.count}: {checked.length} / {checks.length}</output></section>
  {target&&!exercise&&<details className="task-solution"><summary>{t.solution}<ChevronDown size={18}/></summary><WebExample html={target.code} css={target.config.css} language={language}/></details>}
  {bulma&&!exercise&&lesson.can_view_teacher_answers&&<TeacherSolution slug={lesson.slug} taskKey="task-01" language={language} primaryLabel="index.html"/>}
 </>;
}

function HtmlPractice({lesson, language, embedded, state}: {lesson:Lesson;language:Language;embedded:boolean;state:PracticeState}){
 const [index,setIndex]=useState(state.index);
 function select(next:number){state.index=next;setIndex(next)}
 const t=words[language];
 const targets=lesson.blocks.filter(block=>/^task-\d{2}-target$/.test(block.key));
 const current=targets[index]?.key.replace(/-target$/,'');
 return <>
  {embedded?<h2>{displayTitle(lesson.subject,lesson.title)}</h2>:<h1>{displayTitle(lesson.subject,lesson.title)}</h1>}
  <p>{lesson.summary}</p>
  {lesson.can_view_teacher_answers&&(lesson.subject==='html'||lesson.subject==='css')&&targets.length>0&&<TaskExportButtons lesson={lesson} language={language}/>}
  {!embedded&&lesson.related?.map(item=><a className="text-button" key={item.slug} href={`#/${item.subject}/lessons/${item.slug}`}><BookOpen size={16}/>{t.lesson}</a>)}
  <nav className="screen-index html-task-index" aria-label={language==='ru'?'Задачи урока':'Dars masalalari'}>
   {targets.map((target,i)=><button key={target.key} aria-pressed={index===i} onClick={()=>select(i)}>{i+1}. {target.text}</button>)}
  </nav>
  {current&&<Workspace key={current} lesson={lesson} language={language} exercise={current}
   draft={state.drafts.get(current)||null} onDraft={draft=>state.drafts.set(current,draft)}/>}
 </>;
}

export function TaskView({slug,language,accessStatus,onBack,onLogin,embedded=false}:{slug:string;language:Language;accessStatus:string;onBack:()=>void;onLogin:()=>void;embedded?:boolean}){
 const [data,setData]=useState<{slug:string;lesson:Lesson;language:Language}|null>(null),[error,setError]=useState(''),[retry,setRetry]=useState(0);
 const draft=useRef<Draft|null>(null);
 const practice=useRef<PracticeState>({index:0,drafts:new Map()});
 const t=words[language],common=lessonText[language];
 const silent=useRef(false);
 useEffect(()=>{let active=true;const quiet=silent.current;silent.current=false;if(!quiet)setData(null);setError('');api<Lesson>(`content/${encodeURIComponent(slug)}/?lang=${language}`).then(lesson=>{if(active)setData({slug,lesson,language})}).catch(e=>{if(active){draft.current=null;practice.current={index:0,drafts:new Map()};setError(e.message)}});return()=>{active=false}},[slug,language,accessStatus,retry]);
 useEffect(()=>{const refresh=()=>{if(!document.hidden){silent.current=true;setRetry(v=>v+1)}};document.addEventListener('visibilitychange',refresh);return()=>document.removeEventListener('visibilitychange',refresh)},[]);
 return <section className={embedded?"task-shell html-practice-inline":"reference-shell task-shell"}>{!embedded&&<button className="text-button" onClick={onBack}><ArrowLeft size={18}/>{t.back}</button>}{error?<><p role="alert">{error==='access_required'?common.locked:error==='not_found'?common.missing:common.error}</p><button className="lesson-primary" onClick={error==='access_required'?onLogin:()=>setRetry(n=>n+1)}>{error==='access_required'?common.login:common.retry}</button></>:data?.slug===slug&&data.language===language?(data.lesson.blocks.some(block=>block.key==='task-01-target')?<HtmlPractice key={slug} lesson={data.lesson} language={language} embedded={embedded} state={practice.current}/>:<Workspace key={slug} lesson={data.lesson} language={language} draft={draft.current} onDraft={next=>{draft.current=next}}/>):<p role="status">{t.loading}</p>}</section>;
}
