import {useEffect,useState,type FormEvent} from 'react';
import {api,type Session} from './api';
import type {Language} from './worlds';
export const accessText={
 ru:{invite:'Регистрация по приглашению',reset:'Новый пароль',login:'Войти',only:'Регистрация только по приглашению. Попросите преподавателя прислать личную ссылку.',nickname:'Никнейм',password:'Пароль',confirmation:'Повторите пароль',create:'Создать аккаунт',save:'Сохранить пароль',forgot:'Забыли пароль? Попросите преподавателя выдать одноразовую ссылку для сброса.',invalid:'Ссылка недействительна, истекла или уже использована. Попросите преподавателя прислать новую.',validation:'Никнейм может быть занят. Пароль должен содержать минимум 10 символов, не быть слишком простым или похожим на никнейм. Оба пароля должны совпадать.',credentials:'Проверьте никнейм и пароль.',error:'Не удалось выполнить запрос. Повторите попытку.',rate:'Слишком много попыток. Попробуйте через 10 минут.',loading:'Проверяем…',done:'Пароль изменён. Теперь войдите с новым паролем.',retry:'Повторить',hint:'Придумайте личный пароль: минимум 10 символов.',mismatch:'Пароли не совпадают.'},
 uz:{invite:'Taklif orqali roʻyxatdan oʻtish',reset:'Yangi parol',login:'Kirish',only:'Roʻyxatdan oʻtish faqat taklif orqali. Oʻqituvchidan shaxsiy havola soʻrang.',nickname:'Taxallus',password:'Parol',confirmation:'Parolni takrorlang',create:'Hisob yaratish',save:'Parolni saqlash',forgot:'Parolni unutdingizmi? Oʻqituvchidan parolni tiklash uchun bir martalik havola soʻrang.',invalid:'Havola yaroqsiz, muddati tugagan yoki ishlatilgan. Oʻqituvchidan yangisini soʻrang.',validation:'Taxallus band boʻlishi mumkin. Parol kamida 10 belgidan iborat boʻlsin, juda oddiy yoki taxallusga oʻxshash boʻlmasin. Ikkala parol mos kelishi kerak.',credentials:'Taxallus va parolni tekshiring.',error:'Soʻrov bajarilmadi. Qayta urinib koʻring.',rate:'Urinishlar juda koʻp. 10 daqiqadan keyin qayta urinib koʻring.',loading:'Tekshirilmoqda…',done:'Parol oʻzgartirildi. Yangi parol bilan kiring.',retry:'Qayta urinish',hint:'Shaxsiy parol yarating: kamida 10 belgi.',mismatch:'Parollar mos emas.'}
};
export type AccessRoute={kind:'invite'|'reset';token:string};
export function AccessForm({language,link,onSession}:{language:Language;link:AccessRoute|null;onSession:(session:Session)=>void}){
 const t=accessText[language];
 const [checked,setChecked]=useState(!link),[error,setError]=useState(''),[busy,setBusy]=useState(false),[done,setDone]=useState(false),[retry,setRetry]=useState(0);
 const active=done?null:link;
 useEffect(()=>{let current=true;setError('');setChecked(!link);if(link){api<Session>('session/').then(()=>api('access-links/inspect/',link)).then(()=>{if(current)setChecked(true)}).catch(e=>{if(current)setError(e.message)})}return()=>{current=false}},[link,retry]);
 async function submit(event:FormEvent<HTMLFormElement>){
  event.preventDefault();const data=Object.fromEntries(new FormData(event.currentTarget));
  if(active&&data.password!==data.confirmation){setError('mismatch');return}
  setBusy(true);setError('');
  try{await api<Session>('session/');const next=await api<Session>(active?'access-links/redeem/':'login/',active?{...data,...active}:data);
   if(active){window.history.replaceState(null,'',window.location.pathname+window.location.search);setDone(true)}
   onSession(next);
  }catch(e){setError(e instanceof Error?e.message:'error')}finally{setBusy(false)}
 }
 const message=error==='link_invalid'?t.invalid:error==='validation'?t.validation:error==='invalid'?t.credentials:error==='rate_limited'?t.rate:error==='mismatch'?t.mismatch:t.error;
 return <section className="access-form"><h3>{active?t[active.kind]:t.login}</h3>{done&&<p role="status">{t.done}</p>}
 {!active&&<p>{t.only}</p>}
 {active&&!checked&&!error&&<p role="status">{t.loading}</p>}
 {error&&<p role="alert">{message}</p>}
 {active&&!checked&&error&&error!=='link_invalid'&&<button className="text-button" onClick={()=>setRetry(retry+1)}>{t.retry}</button>}
 {(checked||!active)&&error!=='link_invalid'&&<form onSubmit={submit}>
 {active?.kind!=='reset'&&<label>{t.nickname}<input name="username" required maxLength={150} autoComplete="username" disabled={busy}/></label>}
 <label>{t.password}<input name="password" type="password" required minLength={active?10:1} maxLength={256} autoComplete={active?'new-password':'current-password'} disabled={busy}/></label>
 {active&&<><p>{t.hint}</p><label>{t.confirmation}<input name="confirmation" type="password" required minLength={10} maxLength={256} autoComplete="new-password" disabled={busy}/></label></>}
 <button className="primary-button" disabled={busy}>{busy?t.loading:active?.kind==='invite'?t.create:active?.kind==='reset'?t.save:t.login}</button>
 {!active&&<p>{t.forgot}</p>}
 </form>}</section>
}
