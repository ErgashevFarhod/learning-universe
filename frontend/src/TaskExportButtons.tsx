import {useState} from 'react';
import {ClipboardCopy,FileDown} from 'lucide-react';
import type {Lesson} from './learning';
import type {Language} from './worlds';
import {copyRich,downloadDocx} from './taskExport';

/** Teacher-only: download the homework as .docx or copy it with formatting for Google Docs. */
export function TaskExportButtons({lesson,language}:{lesson:Lesson;language:Language}){
 const [status,setStatus]=useState('');
 const ru=language==='ru';
 async function download(){
  setStatus(ru?'Готовим файл…':'Fayl tayyorlanmoqda…');
  try{await downloadDocx(lesson,language);setStatus('')}catch{setStatus(ru?'Не удалось скачать':'Yuklab bo‘lmadi')}
 }
 async function copy(){
  try{setStatus(ru?'Копируем…':'Nusxalanmoqda…');await copyRich(lesson,language);setStatus(ru?'Скопировано — вставьте в Google Docs (Cmd+V)':'Nusxalandi — Google Docs ga joylang (Cmd+V)')}
  catch{setStatus(ru?'Не удалось скопировать':'Nusxalab bo‘lmadi')}
 }
 return <div className="task-export" role="group" aria-label={ru?'Экспорт задач':'Masalalarni eksport qilish'}>
  <button type="button" onClick={download}><FileDown size={16}/>{ru?'Скачать задачи (Word)':'Masalalarni yuklab olish (Word)'}</button>
  <button type="button" onClick={copy}><ClipboardCopy size={16}/>{ru?'Копировать для Google Docs':'Google Docs uchun nusxalash'}</button>
  <span aria-live="polite">{status}</span>
 </div>;
}
