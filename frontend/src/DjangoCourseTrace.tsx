import {useState} from 'react';
import {ArrowRight, Database} from 'lucide-react';
import type {Language} from './worlds';

export type DjangoTraceKind = 'table-keys' | 'migration' | 'ownership' | 'pages';
type TraceStep = readonly [string, string, string, string];

const traces: Record<DjangoTraceKind, readonly TraceStep[]> = {
 'table-keys': [
  ['Category', 'Category', 'Category: id=2, name="Guides"', 'Сначала выберите строку категории. | Avval kategoriya qatorini tanlang.'],
  ['Сравнить ключи', 'Kalitlarni solishtirish', 'Post.category_id = 2 → Category.id = 2', 'Сопоставляем ключи, а не названия. | Nomlarni emas, kalitlarni moslaymiz.'],
  ['Результат JOIN', 'JOIN natijasi', 'Learn SQL · Guides', 'Результат берёт значения из двух таблиц. Сами таблицы не меняются. | Natija ikki jadvaldan qiymat oladi. Jadvallarning o‘zi o‘zgarmaydi.'],
 ],
 migration: [
  ['До миграции', 'Migratsiyadan oldin', 'id=7 · body="Hello"', 'В таблице уже есть запись. | Jadvalda yozuv bor.'],
  ['AddField', 'AddField', 'id=7 · body="Hello" · summary=""', 'Добавляем поле с временным пустым значением. | Vaqtincha bo‘sh qiymat bilan maydon qo‘shamiz.'],
  ['RunPython', 'RunPython', 'id=7 · body="Hello" · summary="Hello"', 'Заполняем новое поле. id и body остаются прежними. | Yangi maydonni to‘ldiramiz. id va body o‘zgarmaydi.'],
 ],
 ownership: [
  ['Гость', 'Mehmon', 'GET /press/stories/first-draft/ → 404', 'Сессия гостя не связана с владельцем. | Mehmon sessiyasi egaga bog‘lanmagan.'],
  ['Владелец', 'Egasi', 'Alex → 200', 'У Alex совпадают request.user.pk и story.author_id. | Alex uchun request.user.pk va story.author_id mos keladi.'],
  ['Другой аккаунт', 'Boshqa akkaunt', 'Sam → 404', 'Sam вошёл, но проверка владельца не прошла. | Sam kirgan, ammo egalik tekshiruvidan o‘tmadi.'],
 ],
 pages: [
  ['Выборка', 'Tanlov', 'q=Guide · category=news · 6 matches', 'Фильтры применяются к опубликованным историям. | Filtrlar e’lon qilingan hikoyalarga qo‘llanadi.'],
  ['Страница 1', '1-sahifa', '?q=Guide&category=news&page=1 → 5', 'Paginator выбирает первые пять строк. | Paginator birinchi besh qatorni tanlaydi.'],
  ['Страница 2', '2-sahifa', '?q=Guide&category=news&page=2 → 1', 'Меняется только page. Оба фильтра остаются. | Faqat page o‘zgaradi. Ikkala filtr saqlanadi.'],
 ],
};

export function DjangoCourseTrace({kind,language}:{kind:DjangoTraceKind;language:Language}) {
 const [index,setIndex]=useState(0);
 const ru=language==='ru';
 const steps=traces[kind];
 const active=steps[index];
 return <section className="dj-lab">
  <div className="dj-lab-heading"><Database size={20}/>{ru?'Пошаговая схема':'Qadam-baqadam sxema'}</div>
  <div className="dj-phase-tabs">{steps.map((step,i)=>
   <button key={step[0]} aria-pressed={i===index} onClick={()=>setIndex(i)}>{step[ru?0:1]}</button>
  )}</div>
  <div className="dj-trace" aria-live="polite" key={index}>
   <p>{active[3].split(' | ')[ru?0:1]}</p>
   <div className="dj-browser-result"><strong>{active[2]}</strong></div>
  </div>
  <div className="dj-lab-controls">
   <button disabled={index===0} onClick={()=>setIndex(0)}>{ru?'Сначала':'Boshidan'}</button>
   <button disabled={index===steps.length-1} onClick={()=>setIndex(index+1)}>{ru?'Следующий шаг':'Keyingi qadam'}<ArrowRight size={16}/></button>
  </div>
 </section>;
}
