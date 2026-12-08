import {displayTitle} from '../src/displayTitle';
// @vitest-environment jsdom
import {execFileSync} from 'node:child_process';
import {resolve} from 'node:path';
import {afterEach,expect,it,vi} from 'vitest';
import {render,screen,cleanup} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {SlideLab} from '../src/SlideLabs';
import {PresentationLesson} from '../src/PresentationLesson';
import {previewDocument} from '../src/HtmlPreview';
import {api} from '../src/api';
import type {Block} from '../src/learning';
vi.mock('../src/api',()=>({api:vi.fn()}));
const course=JSON.parse(execFileSync('python3',[resolve(process.cwd(),'../scripts/export_web_course.py')],{encoding:'utf8'})) as {slug:string;subject:string;ru:{title:string;summary:string;prerequisites:string;objectives:string};uz:{title:string;summary:string;prerequisites:string;objectives:string};blocks:(Omit<Block,'text'|'hint'>&{ru:string;uz:string;hint_ru:string;hint_uz:string})[]}[];
afterEach(()=>{cleanup();vi.resetAllMocks();history.replaceState(null,'','/')});
function localize(lesson:typeof course[number],language:'ru'|'uz'){
 return {...lesson,...lesson[language],blocks:lesson.blocks.map(b=>({...b,text:b[language],hint:b[`hint_${language}`]}))};
}
it('renders and navigates all sixteen lessons in RU/UZ and shows the same screens in notes',async()=>{
 for(const lesson of course)for(const language of ['ru','uz'] as const){
  const data=localize(lesson,language);vi.mocked(api).mockResolvedValue(data);
  render(<PresentationLesson slug={lesson.slug} language={language} accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
  await screen.findByRole('heading',{level:1,name:displayTitle(data.subject,data.title)});
  const index=document.querySelector('.screen-index')!;
  for(let i=0;i<data.blocks.length;i++){
   await userEvent.click(index.querySelectorAll('button')[i]);
   expect(screen.getByRole('heading',{level:2,name:data.blocks[i].text.split('\n')[0]})).toBeTruthy();
   expect(document.querySelectorAll('.presentation-slide:not([hidden])').length).toBe(1);
  }
  await userEvent.click(screen.getByRole('button',{name:language==='ru'?'Конспект':'Konspekt'}));
  expect(document.querySelectorAll('.presentation-slide:not([hidden])').length).toBe(data.blocks.length);
  cleanup();vi.mocked(api).mockReset();history.replaceState(null,'','/');
 }
},30000);
it('all registered controlled labs change the source/result and reset',async()=>{
 for(const lesson of course){
  for(const data of localize(lesson,'ru').blocks.filter(b=>b.config.control)){
   render(<SlideLab block={data} language="ru"/>);
   const select=screen.getByRole('combobox');const iframe=screen.getByTitle('Результат: HTML');
   const before=iframe.getAttribute('srcdoc');const control=data.config.control!;
   await userEvent.selectOptions(select,control.values.at(-1)!);
   expect(iframe.getAttribute('srcdoc')).not.toBe(before);
   await userEvent.click(screen.getByRole('button',{name:'Сбросить пример'}));expect(iframe.getAttribute('srcdoc')).toBe(before);
   cleanup();
  }
 }
});
it('keeps semantic project HTML and applies CSS without enabling scripts or requests',()=>{
 for(const lesson of course)for(const block of lesson.blocks){
  if(!block.code)continue;
  const html=previewDocument(block.code,block.config.css||'');
  const doc=new DOMParser().parseFromString(html,'text/html');
  expect(doc.querySelector('script')).toBeNull();
  expect(doc.querySelector('meta[http-equiv]')?.getAttribute('content')).toContain("default-src 'none'");
  expect(doc.body.children.length).toBeGreaterThan(0);
 }
 const final=course.find(l=>l.slug==='html-css-project')!.blocks.find(b=>b.key==='complete')!;
 const doc=new DOMParser().parseFromString(previewDocument(final.code,final.config.css),'text/html');
 expect(doc.querySelector('header')).toBeTruthy();expect(doc.querySelector('main')).toBeTruthy();expect(doc.querySelector('footer')).toBeTruthy();expect(doc.querySelectorAll('nav').length).toBe(2);
});
