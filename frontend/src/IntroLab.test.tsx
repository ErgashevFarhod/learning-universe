// @vitest-environment jsdom
import {afterEach,it,expect,vi} from 'vitest';
import {render,screen,cleanup,fireEvent,act} from '@testing-library/react';
import {IntroLab,type IntroScene} from './IntroLab';
vi.mock('./CodeEditor',()=>({CodeEditor:({label,value,onChange}:{label:string;value:string;onChange:(v:string)=>void})=><textarea aria-label={label} value={value} onChange={e=>onChange(e.target.value)}/>}));
afterEach(()=>{cleanup();vi.useRealTimers()});
function show(scene:IntroScene,blockKey:string=scene){return render(<IntroLab scene={scene} blockKey={blockKey} language="ru" paused={false}/>)}
function click(name:string){fireEvent.click(screen.getByRole('button',{name}))}
it('requires ordered instructions, allows correction and does not advance on a wrong step',()=>{
 show('recipe');click('＋Закрыть коробку');expect(screen.getByRole('status').textContent).toContain('предыдущий шаг');click('＋Открыть коробку');click('＋Положить книгу');click('＋Закрыть коробку');expect(screen.getByRole('status').textContent).toContain('Готово');click('Сначала');expect(screen.getByRole('status').textContent).toContain('С чего начнём');
});
it('distinguishes saved files from temporary RAM and can reopen a saved file',()=>{
 const {container}=show('memory');click('Написать');expect(container.querySelector('.zero-memory .zero-note')?.textContent).toBe('Hello!');click('Перезапустить');expect(screen.getByRole('status').textContent).toContain('больше нет');click('Написать');click('Сохранить');click('Перезапустить');expect(container.querySelectorAll('.zero-memory .zero-note')).toHaveLength(1);click('Открыть файл');expect(container.querySelectorAll('.zero-memory .zero-note')).toHaveLength(2);
});
it('adds three bit weights and assembles message packets without dropping data',()=>{
 const view=show('bits');click('Переключить бит 1');click('Переключить бит 3');expect(screen.getByRole('status').textContent).toBe('5');view.unmount();show('packets');click('03!');expect(screen.getByRole('status').textContent).toContain('не по порядку');click('01Hello,');click('02world');click('03!');expect(screen.getByRole('status').textContent).toBe('Hello, world!');
});
it('lets the CSS introduction toggle its appearance and JS change the visible counter',()=>{
 const view=show('layers','css');expect(view.container.querySelector('.zero-shop.styled')).toBeTruthy();click('CSS');expect(view.container.querySelector('.zero-shop.styled')).toBeNull();view.unmount();const js=show('layers','javascript');click('JavaScript');fireEvent.click(screen.getByRole('button',{name:/Add/}));expect(js.container.querySelector('.zero-shop button')?.textContent).toContain('1');
});
it('plays a single bounded sequence, pauses globally and can still step manually',()=>{
 vi.useFakeTimers();const view=show('computer');click('Проиграть');act(()=>vi.advanceTimersByTime(1500));expect(view.container.querySelectorAll('.zero-machine button')[1].getAttribute('aria-pressed')).toBe('true');view.rerender(<IntroLab scene="computer" blockKey="computer" language="ru" paused/>);act(()=>vi.advanceTimersByTime(9000));expect(view.container.querySelectorAll('.zero-machine button')[1].getAttribute('aria-pressed')).toBe('true');click('Следующий шаг');expect(view.container.querySelectorAll('.zero-machine button')[2].getAttribute('aria-pressed')).toBe('true');
});
it('has separate OS instructions and clears the checklist when switching OS',()=>{
 show('install');fireEvent.click(screen.getAllByRole('checkbox')[0]);expect(screen.getByRole('status').textContent).toContain('1 / 4');click('macOS');expect(screen.getByRole('status').textContent).toContain('0 / 4');expect(screen.getByText(/Открыть .dmg/)).toBeTruthy();expect(screen.getByRole('link').getAttribute('href')).toBe('https://code.visualstudio.com/download');
});
it('runs edited HTML in an isolated preview, preserving an intentionally empty draft',async()=>{
 render(<IntroLab scene="workshop" blockKey="first-page" language="ru" paused={false} initialCode="<h1>Start</h1>" draft=""/>);const editor=await screen.findByRole('textbox');expect((editor as HTMLTextAreaElement).value).toBe('');fireEvent.change(editor,{target:{value:'<h1>Hello!</h1><script>alert(1)</script>'}});click('Показать страницу');const frame=document.querySelector('iframe')!;expect(frame.getAttribute('sandbox')).toBe('');expect(frame.srcdoc).toContain('Hello!');expect(frame.srcdoc).not.toContain('<script>');expect(screen.getByRole('status').textContent).toContain('обновлена');click('Сначала');expect((editor as HTMLTextAreaElement).value).toBe('<h1>Start</h1>');
});
