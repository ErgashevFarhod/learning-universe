import {displayTitle} from './displayTitle';
// @vitest-environment jsdom
import {useState} from 'react';
import {afterEach,it,expect,vi} from 'vitest';
import {render,screen,cleanup} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {PythonTaskView} from './PythonTaskView';
import {api} from './api';
import type {Lesson} from './learning';
vi.mock('./api',()=>({api:vi.fn()}));
vi.mock('./PythonWorkspace',()=>({PythonWorkspace:({initial}:{initial:string})=>{const [code,setCode]=useState(initial);return <textarea aria-label="Python" value={code} onChange={e=>setCode(e.target.value)}/>}}));
const data:Lesson={slug:'oop-lesson-41-tasks',subject:'oop',kind:'exercise',is_example:true,title:'41 урок — задачи',summary:'Три задания',prerequisites:'',objectives:'',blocks:['book','phone','errors'].flatMap((key,i)=>[
 {key:key+'-instructions',kind:'theory',text:`Задача ${i+1}\n\nУсловие ${i+1}`,hint:i===0?'Вспомните структуру класса':'',code:'',visualization:'',config:{}},
 {key:key+'-starter',kind:'code',text:'Python',hint:'',code:i===0?'class Book: pass':'',visualization:'',config:{}}
])};
afterEach(()=>{cleanup();vi.resetAllMocks()});
it('shows three tasks on one page, one hint and independent blank editors after the first',async()=>{
 vi.mocked(api).mockResolvedValue({...data,blocks:[...data.blocks,{key:'book-check',kind:'code',text:'Проверь себя',hint:'',code:'b1 = Book("Title", "Author", 10)',visualization:'',config:{}}]});const user=userEvent.setup();
 const props={slug:data.slug,accessStatus:'approved',onBack:()=>{},onLogin:()=>{}};
 const view=render(<PythonTaskView {...props} language="ru"/>);await screen.findByRole('heading',{name:displayTitle(data.subject,data.title)});
 expect(screen.getByRole('heading',{name:'Проверь себя'})).toBeTruthy();
 expect(screen.getByText(/Вставьте этот фрагмент после своего класса/)).toBeTruthy();
 expect(screen.getAllByRole('heading',{level:2})).toHaveLength(3);expect(document.querySelectorAll('.python-hint')).toHaveLength(1);
 const editors=screen.getAllByRole('textbox') as HTMLTextAreaElement[];expect(editors.map(e=>e.value)).toEqual(['class Book: pass','','']);
 await user.type(editors[1],'print(2)');expect(editors[2].value).toBe('');
 vi.mocked(api).mockResolvedValue({...data,title:'41-dars — masalalar'});view.rerender(<PythonTaskView {...props} language="uz"/>);
 await screen.findByRole('heading',{name:'01 · masalalar'});expect((screen.getAllByRole('textbox')[1] as HTMLTextAreaElement).value).toBe('print(2)');
});
it('opens a legacy individual link as the collection and removes editors on access loss',async()=>{
 vi.mocked(api).mockResolvedValue(data);const props={slug:'oop-task-book',onBack:()=>{},onLogin:()=>{}};
 const view=render(<PythonTaskView {...props} accessStatus="approved" language="ru"/>);await screen.findByRole('heading',{name:displayTitle(data.subject,data.title)});
 expect(api).toHaveBeenCalledWith('content/oop-lesson-41-tasks/?lang=ru');
 vi.mocked(api).mockRejectedValue(new Error('access_required'));view.rerender(<PythonTaskView {...props} accessStatus="revoked" language="ru"/>);
 await screen.findByRole('alert');expect(screen.queryByRole('textbox')).toBeNull();
});
it('links every new task collection to its own lesson',async()=>{
 for(const [number,lessonSlug] of [[43,'oop-encapsulation-composition'],[44,'oop-inheritance'],[45,'oop-shop-project']] as const){
  const slug=`oop-lesson-${number}-tasks`;
  vi.mocked(api).mockResolvedValue({...data,slug,title:`${number} урок — задачи`});
  const view=render(<PythonTaskView slug={slug} language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
  await screen.findByRole('heading',{name:displayTitle('oop',`${number} урок — задачи`)});
  expect(screen.getByRole('link',{name:'Повторить теорию'}).getAttribute('href')).toBe(`#/oop/lessons/${lessonSlug}`);
  view.unmount();
 }
});
it('hides teacher solutions for student and links a Python collection to its related lesson',async()=>{
 const python={...data,slug:'python-lesson-01-tasks',subject:'python',title:'01 · Задачи — Python',can_view_teacher_answers:false,related:[{slug:'python-01-first-program',subject:'python',title:'Урок',topics:{}}]};
 vi.mocked(api).mockResolvedValue(python);render(<PythonTaskView slug={python.slug} language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);await screen.findByRole('heading',{name:python.title});
 expect(document.querySelector('.teacher-task-solution')).toBeNull();expect(screen.getByText('Повторить теорию').getAttribute('href')).toBe('#/python/lessons/python-01-first-program');
});
