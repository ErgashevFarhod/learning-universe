// @vitest-environment jsdom
import React from 'react';
import {afterEach,it,expect,vi} from 'vitest';
import {render,screen,cleanup,waitFor,act} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {PythonWorkspace} from './PythonWorkspace';
import {OopIllustration,OopConceptTable} from './OopIllustration';
vi.mock('./CodeEditor',()=>({CodeEditor:({label,value,onChange}:{label:string;value:string;onChange:(v:string)=>void})=><textarea aria-label={label} value={value} onChange={e=>onChange(e.target.value)}/>}));
class FakeWorker {
 static workers:FakeWorker[]=[];
 onmessage:((event:{data:unknown})=>void)|null=null;onerror:(()=>void)|null=null;
 terminate=vi.fn();postMessage=vi.fn();constructor(){FakeWorker.workers.push(this)}
 emit(data:unknown){this.onmessage?.({data})}
}
afterEach(()=>{cleanup();vi.unstubAllGlobals();FakeWorker.workers=[]});
it('runs code in a worker, shows output and terminates after completion',async()=>{
 vi.stubGlobal('Worker',FakeWorker);const user=userEvent.setup();render(<PythonWorkspace initial="print(2)" language="ru"/>);
 await screen.findByRole('textbox',{name:'Ваш Python'});await user.click(screen.getByRole('button',{name:'Запустить Python'}));
 const worker=FakeWorker.workers[0];expect(worker.postMessage).toHaveBeenCalledWith({code:'print(2)',stdin:''});
 await act(async()=>{worker.emit({type:'ready'});worker.emit({type:'stdout',text:'2\n'});worker.emit({type:'done'});});
 await waitFor(()=>expect(document.querySelector('.python-console pre')?.textContent).toBe('2\n'));
 expect(worker.terminate).toHaveBeenCalled();
});
it('stops a run and destroys an active worker when leaving the task',async()=>{
 vi.stubGlobal('Worker',FakeWorker);const user=userEvent.setup();const view=render(<PythonWorkspace initial="while True: pass" language="ru"/>);
 await screen.findByRole('textbox',{name:'Ваш Python'});await user.click(screen.getByRole('button',{name:'Запустить Python'}));
 await user.click(screen.getByRole('button',{name:'Остановить'}));expect(FakeWorker.workers[0].terminate).toHaveBeenCalled();
 await user.click(screen.getByRole('button',{name:'Запустить Python'}));view.unmount();expect(FakeWorker.workers[1].terminate).toHaveBeenCalled();
});
it('shows native concept tables and makes self point to the selected object',async()=>{
 const user=userEvent.setup();render(<><OopConceptTable language="uz"/><OopIllustration variant="self" language="ru"/></>);
 expect(screen.getByRole('columnheader',{name:'Atributlar'})).toBeTruthy();
 await user.click(screen.getByRole('button',{name:/spot/}));expect(screen.getByText('self → spot')).toBeTruthy();
});
it('sends prepared input and reports exhausted input without changing code',async()=>{
 vi.stubGlobal('Worker',FakeWorker);const user=userEvent.setup();const changes=vi.fn();
 render(<PythonWorkspace initial="print(input())" initialInput="Ali\n" onInputChange={changes} language="ru"/>);
 await screen.findByRole('textbox',{name:'Ваш Python'});
 await user.click(screen.getByText('Входные данные (input)',{selector:'summary'}));
 const input=screen.getByRole('textbox',{name:'Входные данные (input)'});await user.clear(input);await user.type(input,'Malika');
 await user.click(screen.getByRole('button',{name:'Запустить Python'}));
 expect(FakeWorker.workers[0].postMessage).toHaveBeenCalledWith({code:'print(input())',stdin:'Malika'});
 await act(async()=>{FakeWorker.workers[0].emit({type:'ready'});FakeWorker.workers[0].emit({type:'error',text:'EOFError: EOF when reading a line'});});
 expect(screen.getByRole('status').textContent).toContain('Закончились входные строки');expect(changes).toHaveBeenCalled();
});
it('edits auxiliary files and sends their current source to a fresh worker',async()=>{
 vi.stubGlobal('Worker',FakeWorker);const user=userEvent.setup();const changes=vi.fn();render(<PythonWorkspace initial="import tools" initialFiles={[{name:'tools.py',code:'VALUE = 1'}]} onFilesChange={changes} language="ru"/>);
 await user.click(screen.getByText('tools.py',{selector:'summary'}));const editor=await screen.findByRole('textbox',{name:'tools.py'});await user.clear(editor);await user.type(editor,'VALUE = 2');await user.click(screen.getByRole('button',{name:'Запустить Python'}));
 expect(FakeWorker.workers[0].postMessage).toHaveBeenCalledWith({code:'import tools',stdin:'',files:[{name:'tools.py',code:'VALUE = 2'}]});expect(changes).toHaveBeenCalled();
});
