// @vitest-environment jsdom
import {useState} from 'react';
import {describe,it,expect,vi,afterEach} from 'vitest';
import {render,screen,cleanup,fireEvent} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {LessonView} from './LessonView';
import {api} from './api';
vi.mock('./api',()=>({api:vi.fn()}));
vi.mock('./PythonWorkspace',()=>({PythonWorkspace:({initial,language,onCodeChange}:{initial:string;language:string;onCodeChange:(s:string)=>void})=>{const [value,setValue]=useState(initial);return <textarea aria-label={language==='ru'?'Ваш Python':'Sizning Python'} value={value} onChange={e=>{setValue(e.target.value);onCodeChange(e.target.value)}}/>}}));
afterEach(()=>{cleanup();vi.resetAllMocks()});
const tasks=[{id:'a',prompt_ru:'Выведите Ali',prompt_uz:'Ali ni chiqaring',starter:'',expected_output:'Ali\n'},{id:'b',prompt_ru:'Выведите Python',prompt_uz:'Python ni chiqaring',starter:'',expected_output:'Python\n'}];
const data={slug:'python-01-first-program',subject:'python',title:'Первая программа',summary:'Начинаем',prerequisites:'Нет',objectives:'print',blocks:[{key:'first',kind:'theory',text:'Показать текст\n\n1. Вызов выводит значение.',hint:'',code:'print("Ali")',visualization:'',config:{lesson_format:'python-notes',output:'Ali\n',inline_practice:tasks}},{key:'second',kind:'theory',text:'Продолжение\n\nСледующая тема.',hint:'',code:'',visualization:'',config:{lesson_format:'python-notes'}}]};
const props={slug:data.slug,language:'ru' as const,accessStatus:'approved',onBack:()=>{},onLogin:()=>{}};
describe('Python notes and optional local practice',()=>{
 it('keeps two exercises collapsed without editors; opens in place and retains independent drafts on collapse',async()=>{
  vi.mocked(api).mockResolvedValue(data);render(<LessonView {...props}/>);
  await screen.findByRole('heading',{name:data.title});expect(screen.getAllByRole('tab')).toHaveLength(2);
  const details=document.querySelector('.python-inline-practice') as HTMLDetailsElement;
  expect(details.open).toBe(false);expect(screen.queryAllByRole('textbox')).toHaveLength(0);
  details.open=true;fireEvent(details,new Event('toggle'));const editors=await screen.findAllByRole('textbox',{name:'Ваш Python'});expect(editors).toHaveLength(2);
  fireEvent.change(editors[0],{target:{value:'print("First")'}});expect((editors[1] as HTMLTextAreaElement).value).toBe('');
  details.open=false;fireEvent(details,new Event('toggle'));details.open=true;fireEvent(details,new Event('toggle'));
  expect((screen.getAllByRole('textbox')[0] as HTMLTextAreaElement).value).toBe('print("First")');
  expect(screen.getByRole('heading',{name:'Продолжение'})).toBeTruthy();
 });
 it('retains code on RU/UZ refetch and removes it on revocation',async()=>{
  vi.mocked(api).mockResolvedValue(data);const view=render(<LessonView {...props}/>);await screen.findByRole('heading',{name:data.title});
  let details=document.querySelector('.python-inline-practice') as HTMLDetailsElement;details.open=true;fireEvent(details,new Event('toggle'));
  fireEvent.change((await screen.findAllByRole('textbox'))[0],{target:{value:'print("Saved")'}});
  view.rerender(<LessonView {...props} language="uz"/>);await screen.findByText('Mustahkamlash · 2 ta mashq');
  details=document.querySelector('.python-inline-practice') as HTMLDetailsElement;details.open=true;fireEvent(details,new Event('toggle'));
  expect((await screen.findAllByRole('textbox',{name:'Sizning Python'}))[0]).toHaveProperty('value','print("Saved")');expect(screen.getByText('Ali ni chiqaring')).toBeTruthy();
  vi.mocked(api).mockRejectedValue(new Error('access_required'));view.rerender(<LessonView {...props} language="uz" accessStatus="revoked"/>);
  await screen.findByRole('alert');expect(screen.queryAllByRole('textbox')).toHaveLength(0);
 });
 it('teacher mode reveals the same sections without requiring the exercises',async()=>{
  vi.mocked(api).mockResolvedValue(data);render(<LessonView {...props}/>);await screen.findByRole('heading',{name:data.title});
  await userEvent.click(screen.getByRole('button',{name:'Режим преподавателя'}));expect(screen.queryByRole('heading',{name:'Продолжение'})).toBeNull();
  await userEvent.click(screen.getByRole('button',{name:'Показать следующий блок'}));expect(screen.getByRole('heading',{name:'Продолжение'})).toBeTruthy();
  expect(screen.queryAllByRole('textbox')).toHaveLength(0);
 });
});
