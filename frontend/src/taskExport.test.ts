import {describe,expect,it} from 'vitest';
import {buildDocx,exportFileName,piecesToHtml,pythonTokens,taskPieces} from './taskExport';
import type {Lesson} from './learning';

const block=(key:string,text:string,extra:Record<string,unknown>={})=>({key,kind:'theory',text,hint:'',code:'',visualization:'',config:{},...extra});
const lesson={slug:'oop-lesson-41-tasks',subject:'oop',kind:'exercise',is_example:false,title:'41 урок — задачи',summary:'',prerequisites:'',objectives:'',
 blocks:[
  block('task-01-instructions','Машины\n\nСоздайте класс `Car`.\n\nУ обеих **четыре** колеса.',{hint:'Помощь: count += 1',config:{output:'Chevrolet 4\n'}}),
  block('task-01-check','Проверьте себя:',{code:'c1 = Car("Chevrolet", "white")\nprint(c1.brand)   # Chevrolet'}),
  block('task-02-instructions','Список покупок\n\nПрочитайте 3 товара.',{config:{stdin:'milk\nbread\n',output:"['milk', 'bread']\n"}}),
 ]} as unknown as Lesson;

describe('task export',()=>{
 it('numbers tasks by the shown lesson number and keeps the site order',()=>{
  const pieces=taskPieces(lesson,'ru');
  expect(pieces.filter(p=>p.kind==='title').map(p=>p.kind==='title'&&p.text)).toEqual(['1.1. Машины','1.2. Список покупок']);
  expect(pieces.map(p=>p.kind)).toEqual(['title','label','text','text','hint','code','code','title','label','text','code','code']);
  expect(exportFileName(lesson,'ru')).toBe('OOP-01-задачи.docx');
 });
 it('highlights Python code and never includes solutions',()=>{
  expect(pythonTokens('print(x)   # ok').filter(t=>t.color).map(t=>t.text)).toEqual(['print','# ok']);
  const html=piecesToHtml(lesson,taskPieces(lesson,'ru'));
  expect(html).toContain('Проверьте себя:');expect(html).toContain('Пример входных данных');expect(html).not.toContain('solution');
 });
 it('builds a zip that starts and ends like a .docx',async()=>{
  const bytes=buildDocx(lesson,'ru');
  expect([...bytes.slice(0,4)]).toEqual([0x50,0x4b,0x03,0x04]);
  expect(new TextDecoder().decode(bytes)).toContain('word/document.xml');
  const out=(globalThis as {process?:{env:Record<string,string|undefined>}}).process?.env.DOCX_OUT;if(out){const fs=await import('node:'+'fs') as {writeFileSync:(p:string,d:Uint8Array)=>void};fs.writeFileSync(out,bytes)}
 });
 it('HTML/CSS: steps, tags, picture, given HTML only for CSS',()=>{
  const web=(subject:string,slug:string,title:string)=>({...lesson,subject,slug,title,blocks:[
   block('task-01-target','Три тарифа',{kind:'code',code:'<div class="free">Free</div>',config:{css:'.free{color:red}'}}),
   block('task-01-instructions','Шаг один `lightgray`.\nШаг два.',{hint:'background-color padding'})]}) as unknown as Lesson;
  const pictures=new Map([['task-01',{png:new Uint8Array([1]),width:640,height:100}]]);
  const css=taskPieces(web('css','css-homework-03','09 · Домашнее задание. Цвета'),'ru',pictures);
  expect(css.map(p=>p.kind)).toEqual(['title','label','text','text','hint','image','code']);
  expect(css[0]).toEqual({kind:'title',text:'3.1. Три тарифа'});
  expect(exportFileName(web('css','css-homework-03','09 · Домашнее задание. Цвета'),'ru')).toBe('CSS-03-домашнее-задание.docx');
  const html=taskPieces(web('html','html-task-form','05 · Практика. Формы'),'ru');
  expect(html.map(p=>p.kind)).toEqual(['title','label','text','text','hint']);
  expect(new TextDecoder().decode(buildDocx(web('css','css-homework-03','09 · Д'),'ru',pictures))).toContain('word/media/sample1.png');
 });
});
