import {referenceScore} from './referenceSearch';
import {displayTitle} from './displayTitle';
import {useEffect, useRef, useState} from 'react';
import {ArrowLeft, ChevronDown, Search} from 'lucide-react';
import {api} from './api';
import type {Language} from './worlds';
import type {Block, Lesson} from './learning';
import {lessonText} from './learning';
import './reference.css';
import {WebExample} from './WebExample';
import {Code} from './LessonView';
export {previewDocument} from './HtmlPreview';

const labels = {
 ru: {back:'К мирам',search:'Найти тег или атрибут',all:'Все темы',document:'Документ',text:'Текст',links:'Списки и ссылки',media:'Пути и изображения',table:'Таблицы',form:'Формы',result:'Результат',note:'Обратите внимание',empty:'Ничего не найдено. Попробуйте название тега.',loading:'Загружаем справочник…',reset:'Сбросить пример',count:'Примеры',preview:'Учебная демонстрация: внешние переходы и отправка форм отключены.',hint:'Выберите тему или раскройте нужный тег.',review:'Версия для проверки · RU / UZ'},
 uz: {back:'Olamlarga',search:'Teg yoki atributni qidirish',all:'Barcha mavzular',document:'Hujjat',text:'Matn',links:'Roʻyxatlar va havolalar',media:'Yoʻllar va rasmlar',table:'Jadvallar',form:'Formalar',result:'Natija',note:'Eʼtibor bering',empty:'Hech narsa topilmadi. Teg nomini yozib ko‘ring.',loading:'Qoʻllanma yuklanmoqda…',reset:'Namunani tiklash',count:'ta namuna',preview:'Oʻquv namunasi: tashqi o‘tishlar va forma yuborish o‘chirilgan.',hint:'Mavzuni tanlang yoki kerakli tegni oching.',review:'Tekshirish uchun versiya · RU / UZ'}
};
const htmlGroups = ['document','text','links','media','table','form'] as const;
const cssGroups = ['basics','color','text','box','layout','flex','states','responsive'] as const;
const oopGroups=['basics','attributes','methods','composition','rules','inheritance','errors'] as const;
const pythonGroups=['basics','numbers','branches','loops','strings','lists','functions','dicts','sets','args','modules','errors','files'] as const;
const djangoGroups=['web','templates','data','forms','accounts','project','quality'] as const;
const djangoLabels={
 ru:{search:'Найти команду, метод или понятие',hint:'Выберите тему или найдите термин внутри примеров.',empty:'Ничего не найдено. Попробуйте ForeignKey, CSRF или migrate.',web:'HTTP и маршруты',templates:'Шаблоны и static',data:'База и ORM',forms:'Формы и файлы',accounts:'Вход и права',project:'Публикации и поиск',quality:'Тесты и ошибки'},
 uz:{search:'Buyruq, metod yoki tushunchani qidirish',hint:'Mavzuni tanlang yoki atamani misollar ichidan qidiring.',empty:'Hech narsa topilmadi. ForeignKey, CSRF yoki migrate ni sinang.',web:'HTTP va marshrutlar',templates:'Shablonlar va static',data:'Baza va ORM',forms:'Formalar va fayllar',accounts:'Kirish va huquqlar',project:'Nashrlar va qidiruv',quality:'Test va xatolar'}
};
const bulmaGroups=['layout','elements','navigation','forms'] as const;
const bulmaLabels={
 ru:{search:'Найти класс Bulma',hint:'Выберите тему или найдите класс внутри примеров.',empty:'Ничего не найдено. Попробуйте column, button или is-active.',layout:'Раскладка',elements:'Элементы',navigation:'Меню и карточки',forms:'Формы'},
 uz:{search:'Bulma klassini qidirish',hint:'Mavzuni tanlang yoki klassni namunalardan qidiring.',empty:'Hech narsa topilmadi. column, button yoki is-active ni sinang.',layout:'Joylashuv',elements:'Elementlar',navigation:'Menyu va kartalar',forms:'Formalar'}
};
type Subject = 'html'|'css'|'oop'|'python'|'django'|'bulma';
type Group = typeof bulmaGroups[number] | typeof djangoGroups[number] | typeof htmlGroups[number] | typeof cssGroups[number] | typeof oopGroups[number] | typeof pythonGroups[number];
const oopLabels={ru:{search:'Найти понятие, метод или ошибку',hint:'Выберите раздел или раскройте нужное понятие.',empty:'Ничего не найдено. Попробуйте self, super или атрибут.',basics:'Класс и объект',attributes:'Атрибуты',methods:'Методы и результат',composition:'Объект внутри объекта',rules:'Проверка перед записью',inheritance:'Наследование и полиморфизм',shop:'Корзина',errors:'Частые ошибки'},uz:{search:'Tushuncha, metod yoki xatoni qidirish',hint:'Bo‘limni tanlang yoki kerakli tushunchani oching.',empty:'Hech narsa topilmadi. self, super yoki atributni sinang.',basics:'Klass va obyekt',attributes:'Atributlar',methods:'Metodlar va natija',composition:'Obyekt ichida obyekt',rules:'Yozishdan oldin tekshirish',inheritance:'Vorislik va polimorfizm',shop:'Savat',errors:'Ko‘p uchraydigan xatolar'}};
const cssLabels={ru:{search:'Найти свойство или селектор',hint:'Выберите тему или раскройте нужное свойство.',empty:'Ничего не найдено. Попробуйте название свойства.',basics:'Правила и селекторы',color:'Цвет и фон',text:'Текст и шрифты',box:'Блочная модель',layout:'Раскладка',flex:'Flexbox',states:'Состояния и движение',responsive:'Адаптивность'},uz:{search:'Xossa yoki selektorni qidirish',hint:'Mavzuni tanlang yoki kerakli xossani oching.',empty:'Hech narsa topilmadi. Xossa nomini yozib ko‘ring.',basics:'Qoidalar va selektorlar',color:'Rang va fon',text:'Matn va shriftlar',box:'Blok modeli',layout:'Joylashuv',flex:'Flexbox',states:'Holatlar va harakat',responsive:'Moslashuvchanlik'}};
const pythonLabels={ru:{search:'Найти понятие, функцию или метод',hint:'Выберите тему или найдите нужное понятие.',empty:'Ничего не найдено. Попробуйте split, return или import.',basics:'Первые команды и типы',numbers:'Числа и ввод',branches:'Условия',loops:'Циклы',strings:'Строки и методы',lists:'Списки и кортежи',functions:'Функции',dicts:'Словари',sets:'Множества',args:'args и kwargs',modules:'Модули',errors:'Исключения',files:'Файлы и JSON'},uz:{search:'Tushuncha, funksiya yoki metodni qidirish',hint:'Bo‘limni tanlang yoki kerakli tushunchani qidiring.',empty:'Hech narsa topilmadi. split, return yoki import ni sinang.',basics:'Birinchi buyruqlar va turlar',numbers:'Sonlar va kiritish',branches:'Shartlar',loops:'Sikllar',strings:'Satrlar va metodlar',lists:'Ro‘yxat va kortejlar',functions:'Funksiyalar',dicts:'Lug‘atlar',sets:'To‘plamlar',args:'args va kwargs',modules:'Modullar',errors:'Istisnolar',files:'Fayllar va JSON'}};
function Entry({block,language,initialOpen,focused,related,subject}:{block:Block;language:Language;initialOpen:boolean;focused?:boolean;related?:Lesson['related'];subject:Subject}) {
 const [opened,setOpened]=useState(initialOpen);
 useEffect(()=>{if(focused)setOpened(true)},[focused]);
 const t=labels[language];
 const web=subject==='html'||subject==='css'||subject==='bulma';
 const [title,...body]=block.text.split('\n');
 const trace=subject==='oop'?block.config.trace:undefined,[step,setStep]=useState(0);
 return <article id={`ref-${block.key}`} className="ref-entry">
  <button className="ref-summary" onClick={()=>setOpened(!opened)} aria-expanded={opened} aria-controls={`entry-${block.key}`}>
   {subject==='oop'&&block.config.tag?<span className="ref-term"><strong>{title}</strong><code>{block.config.tag}</code></span>:<code>{title}</code>}<ChevronDown size={20} className={opened?'ref-expanded':''}/>
  </button>
  {opened&&<div className="ref-detail" id={`entry-${block.key}`}>
   <div className="ref-reading-grid"><div className="ref-reading-code">{block.config?.stdin!==undefined&&<div className="ref-stdin"><small>{language==='ru'?'Входные данные':'Kirish ma’lumotlari'}</small><pre>{block.config.stdin}</pre></div>}
   {!web?<>{block.config.files?.map(file=><Code key={file.name} label={file.name} code={file.code} language={language}/>)}<Code label={subject==='django'?'Django':undefined} code={block.code} language={language} output={block.config.output} added={trace?.[step]?.target} calls={trace?.[step]?.call}/></>:<WebExample readable={subject!=='bulma'} bulma={subject==='bulma'} html={block.code} css={block.config?.css} language={language} title={title} />}
   {block.config?.expected_error&&<p className="ref-note">{language==='ru'?'Ожидаемая ошибка':'Kutilgan xato'}: <code>{block.config.expected_error}</code></p>}</div><div className="ref-explanation"><h3>{language==='ru'?'Объяснение':'Tushuntirish'}</h3>{body.join('\n').split(/\n\s*\n/).filter(Boolean).map((paragraph,i)=><p key={i}>{paragraph}</p>)}
   {trace&&<div className="ref-trace" aria-live="polite"><div className="ref-trace-legend"><span className="is-call">{language==='ru'?'вызов':'chaqiruv'}</span><span className="is-target">{language==='ru'?'куда попадает':'qayerga tushadi'}</span></div><p><small>{language==='ru'?`Шаг ${step+1} из ${trace.length}`:`${step+1}-qadam / ${trace.length}`}</small>{trace[step][language]}</p>{trace.length>1&&<div className="ref-trace-nav"><button disabled={step===0} onClick={()=>setStep(step-1)}>{language==='ru'?'Назад':'Orqaga'}</button><button disabled={step===trace.length-1} onClick={()=>setStep(step+1)}>{language==='ru'?'Далее':'Keyingi'}</button></div>}</div>}
   {block.hint&&<p className="ref-note"><strong>{t.note}.</strong> {block.hint}</p>}</div></div>
   {web&&<p className="ref-preview-note">{t.preview}</p>}
   {related?.filter(r=>!web?r.slug===block.config.lesson_slug:r.topics[block.key]).map(r=><a className="ref-lesson-link" key={r.slug} href={!web?`#/${r.subject}/lessons/${r.slug}`:`?screen=${r.slug}:${r.topics[block.key]}#/${r.subject}/lessons/${r.slug}`}>{language==='ru'?'Связанный урок':'Bog‘langan dars'} · {displayTitle(r.subject,r.title)}</a>)}
  </div>}
 </article>;
}
export function ReferenceView({subject='html',language,accessStatus,onBack,onLogin}:{subject?:Subject;language:Language;accessStatus:string;onBack:()=>void;onLogin:()=>void}) {
 const [data,setData]=useState<{language:Language;lesson:Lesson}|null>(null),[error,setError]=useState(''),[retry,setRetry]=useState(0),[query,setQuery]=useState(''),[group,setGroup]=useState<Group|'all'>('all');
 const [topic,setTopic]=useState(location.hash.split('/')[4]||'');
 const t={...labels[language],...cssLabels[language],...oopLabels[language],...pythonLabels[language],...djangoLabels[language],...bulmaLabels[language],...(subject==='html'?labels[language]:subject==='css'?cssLabels[language]:subject==='python'?pythonLabels[language]:subject==='django'?djangoLabels[language]:subject==='bulma'?bulmaLabels[language]:oopLabels[language])},common=lessonText[language];
 const groups=subject==='html'?htmlGroups:subject==='css'?cssGroups:subject==='python'?pythonGroups:subject==='django'?djangoGroups:subject==='bulma'?bulmaGroups:oopGroups;
 useEffect(()=>{const sync=()=>setTopic(location.hash.split('/')[4]||'');window.addEventListener('hashchange',sync);return()=>window.removeEventListener('hashchange',sync)},[]);
 useEffect(()=>{if(data&&topic)document.getElementById(`ref-${topic}`)?.scrollIntoView({block:'start'})},[data,topic]);
 const silent=useRef(false);
 useEffect(()=>{let active=true;const quiet=silent.current;silent.current=false;if(!quiet)setData(null);setError('');api<Lesson>(`content/${subject}-reference/?lang=${language}`).then(lesson=>{if(active)setData({language,lesson})}).catch(e=>{if(active)setError(e.message)});return()=>{active=false}},[subject,language,accessStatus,retry]);
 useEffect(()=>{const refresh=()=>{if(!document.hidden){silent.current=true;setRetry(n=>n+1)}};document.addEventListener('visibilitychange',refresh);return()=>document.removeEventListener('visibilitychange',refresh)},[]);
 const back=<button className="text-button" onClick={onBack}><ArrowLeft size={18}/>{t.back}</button>;
 if(error)return <section className="reference-shell">{back}<p role="alert">{error==='access_required'?common.locked:error==='not_found'?common.missing:common.error}</p><button className="lesson-primary" onClick={error==='access_required'?onLogin:()=>setRetry(n=>n+1)}>{error==='access_required'?common.login:common.retry}</button></section>;
 if(!data||data.language!==language||accessStatus!=='approved')return <section className="reference-shell">{back}<p role="status">{t.loading}</p></section>;
 const matches=data.lesson.blocks.map(block=>({block,score:referenceScore(block,query,data.lesson.related)})).filter(({block,score})=>score>0&&(group==='all'||block.key.startsWith(group+'-'))).sort((a,b)=>b.score-a.score);
 const blocks=matches.map(m=>m.block);
 const orderedGroups=query.trim()?[...groups].sort((a,b)=>Math.max(0,...matches.filter(m=>m.block.key.startsWith(b+'-')).map(m=>m.score))-Math.max(0,...matches.filter(m=>m.block.key.startsWith(a+'-')).map(m=>m.score))):groups;
 return <section className="reference-shell" data-subject={subject}>
  {back}<div className="ref-heading"><div><h1>{data.lesson.title}</h1><p>{data.lesson.summary}</p></div><span className="ref-count">{data.lesson.blocks.length}<small>{t.count}</small></span></div>
  <div className="ref-controls"><label className="ref-search"><Search size={19}/><input aria-label={t.search} placeholder={t.search} value={query} onChange={e=>{setQuery(e.target.value);if(e.target.value.trim())setGroup('all')}}/></label><nav className="ref-groups" aria-label={common.content}>{(['all',...groups] as const).map(g=><button key={g} aria-pressed={group===g} onClick={()=>setGroup(g)}>{t[g]}</button>)}</nav></div>
  {query.trim()&&<div className="ref-meta"><span>{language==='ru'?`Найдено: ${blocks.length}`:`Topildi: ${blocks.length}`}</span></div>}
  <div className="ref-entries">{blocks.length?orderedGroups.map(name=>{const entries=blocks.filter(b=>b.key.startsWith(name+'-'));return entries.length?<section className="ref-category" key={name} aria-labelledby={`ref-group-${name}`}><div className="ref-category-title"><h2 id={`ref-group-${name}`}>{t[name]}</h2><span>{entries.length}</span></div><div className="ref-category-entries">{entries.map(b=><Entry key={`${subject}-${language}-${b.key}`} subject={subject} block={b} language={language} initialOpen={b.key===topic} focused={b.key===topic} related={data.lesson.related}/>)}</div></section>:null}):<p role="status">{t.empty}</p>}</div>
 </section>;
}
