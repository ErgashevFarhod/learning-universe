// @vitest-environment jsdom
import {afterEach,it,expect,vi} from 'vitest';
import {render,screen,cleanup,fireEvent} from '@testing-library/react';
import {IntroLesson,INTRO_SLUG,INTRO_CHAPTERS} from './IntroLesson';
import {api} from './api';
import type {Lesson} from './learning';
vi.mock('./api',()=>({api:vi.fn()}));
vi.mock('./IntroLab',()=>({IntroLab:({blockKey}:{blockKey:string})=><div data-lab={blockKey}/> }));
const lesson={slug:INTRO_SLUG,title:'00',subject:'html',kind:'lesson',blocks:[{key:'welcome',kind:'theory',text:'Знакомство\n\nПервый рассказ.',code:'',hint:'',visualization:'',config:{intro_chapter:'hello',intro_scene:'portal'}},{key:'first-page',kind:'theory',text:'Первая страница\n\nВторой рассказ.',code:'<h1>Hello!</h1>',hint:'',visualization:'',config:{intro_chapter:'first-page',intro_scene:'workshop'}}]} as Lesson;
afterEach(()=>{cleanup();vi.resetAllMocks();history.replaceState(null,'','/')});
it('opens without a user prop, navigates the same source in slides and notes, and budgets 120 minutes',async()=>{
 HTMLElement.prototype.scrollIntoView=vi.fn();vi.mocked(api).mockResolvedValue(lesson);render(<IntroLesson language="ru" paused={false} onBack={()=>{}}/>);await screen.findByRole('heading',{name:'Знакомство'});expect(api).toHaveBeenCalledWith(`content/${INTRO_SLUG}/?lang=ru`);expect(INTRO_CHAPTERS.reduce((n,c)=>n+c.minutes,0)).toBe(120);expect(document.querySelectorAll('[data-intro-key]')).toHaveLength(1);fireEvent.click(screen.getByRole('button',{name:'Следующий экран'}));expect(screen.getByRole('heading',{name:'Первая страница'})).toBeTruthy();expect(location.search).toContain('first-page');fireEvent.click(screen.getByRole('button',{name:'Конспект'}));expect(document.querySelectorAll('[data-intro-key]')).toHaveLength(2);fireEvent.click(screen.getByRole('button',{name:'Презентация'}));expect(document.querySelectorAll('[data-intro-key]')).toHaveLength(1);
});
it('reloads RU/UZ from the public endpoint and reports a retryable network error',async()=>{
 vi.mocked(api).mockResolvedValue(lesson);const view=render(<IntroLesson language="ru" paused onBack={()=>{}}/>);await screen.findByRole('heading',{name:'Знакомство'});vi.mocked(api).mockResolvedValue({...lesson,blocks:lesson.blocks.map(b=>({...b,text:'Tanishuv\n\nIzoh.'}))});view.rerender(<IntroLesson language="uz" paused onBack={()=>{}}/>);await screen.findByRole('heading',{name:'Tanishuv'});expect(api).toHaveBeenLastCalledWith(`content/${INTRO_SLUG}/?lang=uz`);vi.mocked(api).mockRejectedValue(new Error('offline'));view.rerender(<IntroLesson language="ru" paused onBack={()=>{}}/>);await screen.findByRole('alert');expect(document.querySelector('[data-intro-key]')).toBeNull();vi.mocked(api).mockResolvedValue(lesson);fireEvent.click(screen.getByRole('button',{name:'Повторить'}));await screen.findByRole('heading',{name:'Знакомство'});
});
