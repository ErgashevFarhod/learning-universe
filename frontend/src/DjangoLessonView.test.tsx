// @vitest-environment jsdom
import {it,expect,afterEach,vi} from 'vitest';
import {render,screen,cleanup,waitFor} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {DjangoLessonView} from './DjangoLessonView';
import {api} from './api';
import type {Lesson} from './learning';
vi.mock('./api',()=>({api:vi.fn()}));
const lesson:Lesson={slug:'django-01-request',subject:'django',kind:'lesson',is_example:false,title:'01 · Введение',summary:'Первые шаги',prerequisites:'Python',objectives:'Запустить',blocks:[{key:'a',kind:'goal',text:'Цель\n\nПонять запрос',code:'',hint:'',visualization:'',config:{django_stage:'goal'}},{key:'b',kind:'architecture',text:'Схема\n\nПроследим маршрут',code:'',hint:'',visualization:'',config:{django_stage:'architecture',django_lab:'request'}}]};
afterEach(()=>{cleanup();vi.resetAllMocks()});
it('uses the same content for notes and teacher mode, with ten navigation stages',async()=>{
 vi.mocked(api).mockResolvedValue(lesson);const user=userEvent.setup();render(<DjangoLessonView slug={lesson.slug} language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);await screen.findByRole('heading',{name:lesson.title});expect(document.querySelectorAll('.dj-note-card')).toHaveLength(2);expect(screen.getByRole('navigation',{name:'Разделы урока'}).querySelectorAll('button')).toHaveLength(10);
 await user.click(screen.getByRole('button',{name:'Режим преподавателя'}));expect(document.querySelectorAll('.dj-note-card')).toHaveLength(1);await user.click(screen.getByRole('button',{name:'Далее'}));expect(screen.getByRole('heading',{name:'Схема'})).toBeTruthy();await user.click(screen.getByRole('button',{name:'Конспект'}));expect(document.querySelectorAll('.dj-note-card')).toHaveLength(2);
});
it('removes content on revoked access and reloads the translated source',async()=>{
 vi.mocked(api).mockResolvedValue(lesson);const view=render(<DjangoLessonView slug={lesson.slug} language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);await screen.findByRole('heading',{name:lesson.title});vi.mocked(api).mockResolvedValue({...lesson,title:'01 · Kirish'});view.rerender(<DjangoLessonView slug={lesson.slug} language="uz" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);await screen.findByRole('heading',{name:'01 · Kirish'});
 vi.mocked(api).mockRejectedValue(new Error('access_required'));view.rerender(<DjangoLessonView slug={lesson.slug} language="uz" accessStatus="revoked" onBack={()=>{}} onLogin={()=>{}}/>);await screen.findByRole('alert');await waitFor(()=>expect(document.querySelector('.dj-note-card')).toBeNull());
});
