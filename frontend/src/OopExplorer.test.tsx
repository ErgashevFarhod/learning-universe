// @vitest-environment jsdom
import React from 'react';
import {afterEach,it,expect,vi} from 'vitest';
import {render,screen,cleanup} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {OopExplorer} from './OopExplorer';
import {LessonView} from './LessonView';
import {api} from './api';
import type {OopStep,Lesson} from './learning';
vi.mock('./api',()=>({api:vi.fn()}));
const steps:OopStep[]=[
 {label_ru:'Товар создан',label_uz:'Mahsulot yaratildi',detail_ru:'Начальная цена',detail_uz:'Dastlabki narx',objects:[{name:'book',fields:{price:'15000'}}]},
 {label_ru:'Цена изменена',label_uz:'Narx o‘zgardi',detail_ru:'Та же ссылка',detail_uz:'O‘sha havola',objects:[{name:'book',fields:{price:'17000'}},{name:'order',fields:{total:'15000'}}]},
];
afterEach(()=>{cleanup();vi.resetAllMocks()});
it('shows object state transitions, retains step across language and resets',async()=>{
 const user=userEvent.setup();const view=render(<OopExplorer steps={steps} language="ru"/>);
 expect((screen.getByRole('button',{name:'Назад'}) as HTMLButtonElement).disabled).toBe(true);
 await user.click(screen.getByRole('button',{name:'Следующий шаг'}));
 expect(screen.getByText('17000')).toBeTruthy();expect(screen.getByText('order')).toBeTruthy();
 expect((screen.getByRole('button',{name:'Следующий шаг'}) as HTMLButtonElement).disabled).toBe(true);
 view.rerender(<OopExplorer steps={steps} language="uz"/>);
 expect(screen.getByRole('heading',{name:'Narx o‘zgardi'})).toBeTruthy();
 await user.click(screen.getByRole('button',{name:'Tiklash'}));
 expect(screen.queryByText('17000')).toBeNull();expect(screen.getByRole('heading',{name:'Mahsulot yaratildi'})).toBeTruthy();
});
it('renders Python outputs and the OOP trace inline with theory in the shared OOP lesson',async()=>{
 const lesson:Lesson={slug:'oop-test',subject:'oop',kind:'lesson',is_example:true,title:'ООП',summary:'Товар',prerequisites:'Функции',objectives:'Классы',blocks:[
 {key:'intro',kind:'theory',text:'Заголовок\n\nОбъяснение',hint:'',code:'',visualization:'',config:{}},
 {key:'code',kind:'code',text:'Создание\n\nПример',hint:'',code:'print(15000)',visualization:'',config:{output:'15000\n'}},
 {key:'trace',kind:'visualization',text:'Состояние\n\nНаблюдайте',hint:'',code:'',visualization:'oop-state',config:{steps}},
 ]};
 vi.mocked(api).mockResolvedValue(lesson);const user=userEvent.setup();
 render(<LessonView slug="oop-test" language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
 await screen.findByRole('heading',{name:'Заголовок'});
 expect(screen.getAllByRole('tab')).toHaveLength(2);
 expect(screen.getByText('Проверенный вывод')).toBeTruthy();
 expect(document.querySelector('.oop-output pre')?.textContent).toBe('15000\n');
 expect(screen.queryByRole('tab',{name:/Визуализация/})).toBeNull();
 await user.click(screen.getByRole('button',{name:'Следующий шаг'}));
 expect(screen.getByText('17000')).toBeTruthy();
});
it('places analysis after code while keeping introductions before examples',async()=>{
 const makeBlock=(key:string,text:string,code_after?:number)=>({key,kind:'theory',text,hint:'',code:'print(1)',visualization:'',config:{code_after}});
 const lesson:Lesson={slug:'oop-order',subject:'oop',kind:'lesson',is_example:false,title:'Порядок',summary:'',prerequisites:'',objectives:'',blocks:[
  makeBlock('intro','Введение\n\nОбъясним задачу'),
  makeBlock('analysis','Словари\n\nСтало лучше. Но проблемы остались.',0),
  makeBlock('mixed','Значения по умолчанию\n\nОбщее правило\n\nРезультат примера',1)
 ]};
 vi.mocked(api).mockResolvedValue(lesson);
 render(<LessonView slug={lesson.slug} language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
 await screen.findByRole('heading',{name:'Порядок'});
 const article=(key:string)=>document.querySelector(`[data-block-key="${key}"]`)!;
 // Shared layout: code precedes analysis in DOM (also the narrow-screen reading order).
 const intro=article('intro');
 expect(intro.querySelector('.oop-code-analysis')?.textContent).toContain('Объясним задачу');
 const analysis=article('analysis');
 expect(analysis.querySelector('.oop-code-column .code-example')).toBeTruthy();
 expect(analysis.querySelector('.oop-code-analysis')?.textContent).toBe('Стало лучше. Но проблемы остались.');
 const mixed=article('mixed');
 expect(mixed.children[1].textContent).toBe('Общее правило');
 expect(mixed.querySelector('.oop-code-analysis')?.textContent).toBe('Результат примера');
 expect(mixed.querySelector('.oop-code-discussion')?.firstElementChild?.className).toBe('oop-code-column');
});
