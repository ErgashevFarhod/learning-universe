import {lazy,Suspense,useEffect,useRef,useState,useId} from 'react';
import {Play,Square,RotateCcw} from 'lucide-react';
import type {PythonFile} from './learning';
import type {Language} from './worlds';
const CodeEditor=lazy(()=>import('./CodeEditor').then(m=>({default:m.CodeEditor})));
const words={
 ru:{label:'Ваш Python',run:'Запустить Python',stop:'Остановить',reset:'Начать заново',confirm:'Удалить введённый код?',loading:'Загружаем Python…',running:'Выполняем…',done:'Выполнено.',empty:'Программа завершилась без вывода. Добавьте print(...), чтобы увидеть результат.',stopped:'Выполнение остановлено.',timeout:'Превышен лимит времени. Проверьте циклы и попробуйте снова.',loadError:'Не удалось загрузить Python. Проверьте подключение к локальному серверу и повторите.',note:'Python запускается в вашем браузере. Первое открытие загружает около 12 МБ. Для input() заранее раскройте блок входных данных и укажите по строке на каждый вызов. Код хранится, пока открыта задача. Результат выполнения — не оценка правильности решения.',input:'Входные данные (input)',inputHelp:'Каждый input() читает следующую строку. Вводите данные перед запуском; для пустого ответа добавьте пустую строку. Без оставшихся строк возникнет EOFError.',eof:'Закончились входные строки. Добавьте данные для каждого input() и запустите снова.',output:'Консоль Python'},
 uz:{label:'Sizning Python',run:'Pythonni bajarish',stop:'To‘xtatish',reset:'Boshidan boshlash',confirm:'Kiritilgan kod o‘chirilsinmi?',loading:'Python yuklanmoqda…',running:'Bajarilmoqda…',done:'Bajarildi.',empty:'Dastur chiqishsiz tugadi. Natija uchun print(...) qo‘shing.',stopped:'Bajarish to‘xtatildi.',timeout:'Vaqt chegarasidan oshdi. Sikllarni tekshirib qayta sinang.',loadError:'Python yuklanmadi. Mahalliy server ulanishini tekshirib qayta sinang.',note:'Python brauzeringizda bajariladi. Birinchi yuklash taxminan 12 MB. input() uchun kirish ma’lumotlarini oldindan oching: har chaqiruvga bitta qator. Kod masala ochiq turguncha saqlanadi. Bajarish natijasi yechim bahosi emas.',input:'Kirish ma’lumotlari (input)',inputHelp:'Har input() keyingi qatorni o‘qiydi. Ma’lumotni bajarishdan oldin yozing; bo‘sh javob uchun bo‘sh qator qo‘shing. Qator tugasa EOFError bo‘ladi.',eof:'Kirish qatorlari tugadi. Har input() uchun ma’lumot qo‘shib qayta bajaring.',output:'Python konsoli'}
};
export function PythonWorkspace({initial,language,onCodeChange,initialInput='',onInputChange,initialFiles=[],onFilesChange}:{initial:string;language:Language;onCodeChange?:(code:string)=>void;initialInput?:string;onInputChange?:(input:string)=>void;initialFiles?:PythonFile[];onFilesChange?:(files:PythonFile[])=>void}){
 const inputId=useId();
 const [input,setInput]=useState(initialInput);
 const [files,setFiles]=useState(initialFiles);
 const [code,setCode]=useState(initial),[output,setOutput]=useState(''),[state,setState]=useState<'idle'|'loading'|'running'>('idle'),[notice,setNotice]=useState('');
 const worker=useRef<Worker|null>(null),timer=useRef<ReturnType<typeof setTimeout>|null>(null),t=words[language];
 const updateCode=(value:string)=>{setCode(value);onCodeChange?.(value)};
 function dispose(){worker.current?.terminate();worker.current=null;if(timer.current)clearTimeout(timer.current);timer.current=null;}
 useEffect(()=>()=>dispose(),[]);
 function run(){
  dispose();setOutput('');setNotice('');setState('loading');
  const active=new Worker('/python-worker.js',{type:'module'});worker.current=active;
  timer.current=setTimeout(()=>{dispose();setState('idle');setNotice(t.loadError)},45000);
  active.onmessage=({data})=>{
   if(worker.current!==active)return;
   if(data.type==='ready'){if(timer.current)clearTimeout(timer.current);setState('running');timer.current=setTimeout(()=>{dispose();setState('idle');setNotice(t.timeout)},5000)}
   if(data.type==='stdout')setOutput(old=>(old+data.text).slice(0,20000));
   if(data.type==='done'||data.type==='error'){if(data.type==='error')setOutput(old=>(old+'\n'+data.text).slice(0,20000));setNotice(data.type==='done'?t.done:String(data.text).includes('EOFError')?t.eof:'');setState('idle');dispose();}
  };
  active.onerror=()=>{dispose();setState('idle');setNotice(t.loadError)};
  active.postMessage({code,stdin:input,...(files.length?{files}:{})});
 }
 return <section className="python-workspace"><p className="python-note">{t.note}</p>
 {files.length>0&&<div className="python-lesson-files"><p>{language==='ru'?'Вспомогательные файлы. При запуске создаются заново вместе с main.py в браузере; файлы компьютера не меняются.':'Yordamchi fayllar. Har bajarishda main.py bilan brauzerda qayta yaratiladi; kompyuter fayllari o‘zgarmaydi.'}</p>{files.map((file,i)=><details key={file.name}><summary>{file.name}</summary><Suspense fallback={<p>{t.loading}</p>}><CodeEditor label={file.name} mode="python" value={file.code} language={language} onChange={value=>{const next=files.map((f,j)=>j===i?{...f,code:value}:f);setFiles(next);onFilesChange?.(next)}}/></Suspense></details>)}<p>main.py</p></div>}
 <Suspense fallback={<p>{t.loading}</p>}><CodeEditor label={t.label} mode="python" value={code} onChange={updateCode} language={language}/></Suspense>
 <details className="python-input"><summary>{t.input}</summary><p id={inputId+"-help"}>{t.inputHelp}</p><label htmlFor={inputId}>{t.input}</label><textarea id={inputId} aria-describedby={inputId+"-help"} value={input} maxLength={8000} rows={4} spellCheck={false} onChange={e=>{setInput(e.target.value);onInputChange?.(e.target.value)}}/></details>
 <div className="python-actions"><button className="lesson-primary" disabled={state!=='idle'} onClick={run}><Play size={16}/>{t.run}</button>{state!=='idle'&&<button className="text-button" onClick={()=>{dispose();setState('idle');setNotice(t.stopped)}}><Square size={16}/>{t.stop}</button>}<button className="text-button" onClick={()=>{if(window.confirm(t.confirm)){dispose();updateCode(initial);setFiles(initialFiles);onFilesChange?.(initialFiles);setInput(initialInput);onInputChange?.(initialInput);setOutput('');setNotice('');setState('idle')}}}><RotateCcw size={16}/>{t.reset}</button></div>
 <p role="status">{state==='loading'?t.loading:state==='running'?t.running:notice}</p>
 <div className="python-console"><h3>{t.output}</h3><pre aria-live="polite">{output|| (notice===t.done?t.empty:'…')}</pre></div>
 </section>;
}
