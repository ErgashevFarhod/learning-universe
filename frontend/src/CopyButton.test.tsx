// @vitest-environment jsdom
import {afterEach,it,expect,vi} from 'vitest';
import {render,screen,cleanup,act,fireEvent} from '@testing-library/react';
import {CopyButton} from './CopyButton';
afterEach(()=>{cleanup();vi.useRealTimers();vi.unstubAllGlobals()});
it('shows a check only on the copied button and resets after two seconds',async()=>{
 vi.useFakeTimers();Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:vi.fn().mockResolvedValue(undefined)}});
 const {container}=render(<><CopyButton code="first" language="ru"/><CopyButton code="second" language="uz"/></>);
 await act(async()=>{fireEvent.click(screen.getByRole('button',{name:'Nusxalash'}))});
 expect(navigator.clipboard.writeText).toHaveBeenCalledWith('second');
 expect(screen.getByRole('button',{name:'Nusxalandi'}).querySelector('.lucide-check')).toBeTruthy();
 expect(screen.getByRole('button',{name:'Копировать'}).querySelector('.lucide-copy')).toBeTruthy();
 act(()=>vi.advanceTimersByTime(2000));expect(container.querySelector('.lucide-check')).toBeNull();
});
it('does not display success when clipboard access fails',async()=>{
 Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:vi.fn().mockRejectedValue(new Error('denied'))}});
 render(<CopyButton code="print(1)" language="ru"/>);
 await act(async()=>{fireEvent.click(screen.getByRole('button',{name:'Копировать'}))});
 expect(screen.getByRole('button',{name:'Не удалось скопировать'}).querySelector('.lucide-check')).toBeNull();
});
