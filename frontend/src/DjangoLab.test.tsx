// @vitest-environment jsdom
import {it,expect,afterEach,vi} from 'vitest';
import {render,screen,cleanup,fireEvent,act} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {DjangoLab} from './DjangoLab';
import {resolveTutorialPath} from './djangoLabModel';
afterEach(()=>{cleanup();vi.useRealTimers()});
it('matches routes, converters, absent data and slash redirects',()=>{
 for(const path of ['/blog/','/blog/about/','/blog/1/','/blog/02/?x=1'])expect(resolveTutorialPath(path).status).toBe(200);
 expect(resolveTutorialPath('/blog/999/')).toMatchObject({status:404,view:'detail',id:999,reason:'data'});
 for(const path of ['/blog/hello/','/blog/-1/','/missing/'])expect(resolveTutorialPath(path)).toMatchObject({status:404,view:null,reason:'route'});
 expect(resolveTutorialPath('/blog/1')).toMatchObject({status:301,reason:'redirect',body:'/blog/1/'});
});
it('lets a teacher compare route failure against missing article data',async()=>{
 const user=userEvent.setup();render(<DjangoLab kind="routing" language="ru"/>);
 await user.click(screen.getByRole('button',{name:'/blog/999/'}));await user.click(screen.getByRole('button',{name:/View/}));expect(screen.getByText(/Номер подходит, но статьи/)).toBeTruthy();
 await user.click(screen.getByRole('button',{name:'/blog/hello/'}));await user.click(screen.getByRole('button',{name:/View/}));expect(screen.getByText(/view не вызывается/)).toBeTruthy();
});
it('shows file creation phases without executing terminal commands',async()=>{
 const user=userEvent.setup();render(<DjangoLab kind="workspace" language="ru" files={[{name:'manage.py',code:'print(1)',initial_code:'print(0)',ru:'Команды проекта',uz:'Loyiha buyruqlari'}]}/>);
 expect(screen.queryByRole('button',{name:'manage.py'})).toBeNull();await user.click(screen.getByRole('button',{name:'Проект'}));expect(screen.getByRole('button',{name:'manage.py'})).toBeTruthy();expect(screen.getByText('Команды проекта')).toBeTruthy();
});
it('links rows by foreign-key equality and changes the derived cards',async()=>{
 const user=userEvent.setup();render(<DjangoLab kind="relations" language="ru"/>);
 expect(screen.getByText('Routes',{selector:'.dj-matched-cards strong'})).toBeTruthy();await user.click(screen.getByRole('button',{name:'Python'}));expect(screen.queryByText('Routes',{selector:'.dj-matched-cards strong'})).toBeNull();expect(screen.getByText('Classes',{selector:'.dj-matched-cards strong'})).toBeTruthy();
});
it('advances playback and stops when motion is paused',async()=>{
 vi.useFakeTimers();const view=render(<DjangoLab kind="request" language="ru"/>);fireEvent.click(screen.getByRole('button',{name:'Проиграть'}));await act(()=>vi.advanceTimersByTimeAsync(1650));expect(document.querySelector('.dj-flow')?.getAttribute('data-step')).toBe('1');
 view.rerender(<DjangoLab kind="request" language="ru" paused/>);await act(()=>vi.advanceTimersByTimeAsync(4000));expect(document.querySelector('.dj-flow')?.getAttribute('data-step')).toBe('1');
});
it('explains the optional model/template path in the introductory preview',async()=>{
 const user=userEvent.setup();render(<DjangoLab kind="mtv" language="uz"/>);await user.click(screen.getByRole('button',{name:'Model'}));expect(screen.getByText(/har javobga baza shart emas/)).toBeTruthy();
});
