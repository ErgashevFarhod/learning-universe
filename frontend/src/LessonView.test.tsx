// @vitest-environment jsdom
import React from 'react';
import {afterEach,describe,it,expect,vi} from 'vitest';
import {render,screen,cleanup,waitFor} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {LessonView,ListExplorer} from './LessonView';
import {api} from './api';
import type {Lesson} from './learning';
vi.mock('./api',()=>({api:vi.fn()}));
const mockedApi=vi.mocked(api);
const sample:Lesson={slug:'python-list-index',subject:'python',kind:'lesson',is_example:true,title:'Индексы списка',summary:'Учебный пример',prerequisites:'Переменные',objectives:'Находить элементы',blocks:[
 {key:'a',kind:'theory',text:'Первый блок',hint:'',code:'',visualization:'',config:{}},
 {key:'b',kind:'theory',text:'Второй блок',hint:'',code:'',visualization:'',config:{}},
 {key:'v',kind:'visualization',text:'Выберите индекс',hint:'',code:'',visualization:'list-index',config:{items:['Ali','Malika','Aziz','Lola']}},
 {key:'p',kind:'practice',text:'Получите Malika',hint:'Начните с нуля.',code:'names[___]',visualization:'',config:{}}
]};
afterEach(()=>{cleanup();vi.resetAllMocks()});
describe('learning interactions',()=>{
 it('steps through negative indices, boundary error and reset',async()=>{
  const user=userEvent.setup();render(<ListExplorer items={['Ali','Malika','Aziz','Lola']} language="ru"/>);
  const input=screen.getByLabelText('Индекс');await user.clear(input);await user.type(input,'-2');
  await user.click(screen.getByRole('button',{name:'Следующий шаг'}));await user.click(screen.getByRole('button',{name:'Следующий шаг'}));
  expect(screen.getByText('"Aziz"')).toBeTruthy();
  await user.clear(input);await user.type(input,'4');await user.click(screen.getByRole('button',{name:'Следующий шаг'}));
  expect(screen.getByText('IndexError')).toBeTruthy();
  await user.click(screen.getByRole('button',{name:'Сброс'}));expect((input as HTMLInputElement).value).toBe('0');
  expect((screen.getByRole('button',{name:'Назад'}) as HTMLButtonElement).disabled).toBe(true);
 });
 it('keeps the active tab while changing language and supports keyboard tabs',async()=>{
  mockedApi.mockResolvedValue(sample);const user=userEvent.setup();
  const props={slug:sample.slug,accessStatus:'approved',onBack:vi.fn(),onLogin:vi.fn()};
  const view=render(<LessonView {...props} language="ru"/>);await screen.findByRole('heading',{name:sample.title});
  await user.click(screen.getByRole('tab',{name:/Визуализация/}));
  view.rerender(<LessonView {...props} language="uz"/>);
  await screen.findByRole('tab',{name:/Vizualizatsiya/});
  expect(screen.getByRole('tab',{name:/Vizualizatsiya/}).getAttribute('aria-selected')).toBe('true');
  const active=screen.getByRole('tab',{name:/Vizualizatsiya/});active.focus();await user.keyboard('{ArrowLeft}');
  expect(screen.getByRole('tab',{name:/Kodlar/}).getAttribute('aria-selected')).toBe('true');
 });
 it('reveals the same blocks progressively in presentation mode',async()=>{
  mockedApi.mockResolvedValue(sample);const user=userEvent.setup();render(<LessonView slug={sample.slug} language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
  await screen.findByText('Второй блок');await user.click(screen.getByRole('button',{name:'Режим преподавателя'}));
  expect(screen.queryByText('Второй блок')).toBeNull();await user.click(screen.getByRole('button',{name:'Показать следующий блок'}));
  expect(screen.getByText('Второй блок')).toBeTruthy();
 });
 it('checks practice using the API and exposes feedback, not an embedded answer',async()=>{
  mockedApi.mockImplementation(async(path)=>path.includes('/answer/')?{correct:false,hint:'Начните с нуля.'}:sample);
  const user=userEvent.setup();render(<LessonView slug={sample.slug} language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
  await screen.findByRole('tab',{name:/Практика/});await user.click(screen.getByRole('tab',{name:/Практика/}));
  await user.type(screen.getByLabelText('Ваш ответ'),'2');await user.click(screen.getByRole('button',{name:'Проверить'}));
  await screen.findByText(/Пока неверно/);expect(screen.getByText('Начните с нуля.')).toBeTruthy();
  expect(mockedApi).toHaveBeenCalledWith('content/python-list-index/answer/p/',{answer:'2',language:'ru'});
 });
 it('shows a denied state without rendering lesson content',async()=>{
  mockedApi.mockRejectedValue(new Error('access_required'));const login=vi.fn();const user=userEvent.setup();
  render(<LessonView slug={sample.slug} language="ru" accessStatus="guest" onBack={()=>{}} onLogin={login}/>);
  await screen.findByRole('alert');expect(screen.queryByText(sample.title)).toBeNull();
  await user.click(screen.getByRole('button',{name:'Открыть окно входа'}));expect(login).toHaveBeenCalledOnce();
 });
});
