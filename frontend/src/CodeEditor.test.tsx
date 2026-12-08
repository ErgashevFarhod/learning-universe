// @vitest-environment jsdom
import {useState} from 'react';
import {afterEach,beforeAll,describe,it,expect} from 'vitest';
import {render,screen,cleanup,fireEvent,act,waitFor} from '@testing-library/react';
import {EditorSelection,Transaction} from '@codemirror/state';
import {isolateHistory} from '@codemirror/commands';
import {CodeEditor,codeSuggestions,indentCode} from './CodeEditor';
import {lessonCompletionSource} from './editorEngine';
import {startCompletion,completionStatus,CompletionContext,type CompletionResult,type Completion} from '@codemirror/autocomplete';
import {editorGeometry,editorView,setEditor,editorValue} from './editorTestUtils';
beforeAll(editorGeometry);afterEach(cleanup);
function Editor({mode='html',initial=''}:{mode?:'html'|'css';initial?:string}){const [value,setValue]=useState(initial);return <><CodeEditor label="Code" value={value} onChange={setValue} mode={mode} language="ru"/><button>After editor</button></>}
function key(element:HTMLElement,name:string,options:Record<string,unknown>={}){act(()=>{fireEvent.keyDown(element,{key:options.shiftKey&&name.length===1?name.toUpperCase():name,keyCode:name.length===1?name.toUpperCase().charCodeAt(0):undefined,...options})})}
function complete(element:HTMLElement,label:string,mode:'html'|'css'='html'){
 const view=editorView(element),context=new CompletionContext(view.state,view.state.selection.main.head,true);
 const result=lessonCompletionSource(mode)(context) as CompletionResult;
 const option=result.options.find(item=>item.label===label)!;
 expect(option).toBeTruthy();act(()=>{(option.apply as (v:typeof view,c:Completion,f:number,t:number)=>void)(view,option,result.from,context.pos)});
}
describe('task editor keyboard and history',()=>{
 it('indents and outdents a multi-line selection',()=>{
  const change=indentCode('one\ntwo\nthree',0,8);expect(change.value).toBe('    one\n    two\nthree');
  expect(indentCode(change.value,change.start,change.end,true).value).toBe('one\ntwo\nthree');
 });
 it.each(['html','css','python'] as const)('accepts selected %s suggestions with either Tab or Enter',async mode=>{
  for(const keyName of ['Tab','Enter']){
   const initial=mode==='html'?'h1':mode==='css'?'.x { col':'pri';
   const rendered=render(<CodeEditor label="Completion editor" value={initial} onChange={()=>{}} mode={mode} language="ru"/>);
   const element=screen.getByRole('textbox'),view=editorView(element);
   act(()=>{view.focus();view.dispatch({selection:{anchor:initial.length}});startCompletion(view)});
   await waitFor(()=>expect(completionStatus(view.state)).toBe('active'));
   key(element,keyName);
   const value=editorValue(element);
   expect(value).not.toBe(initial);expect(value).not.toContain('\n');
   expect(value).toContain(mode==='html'?'<h1>':mode==='css'?'color':'print');
   expect(view.hasFocus).toBe(true);rendered.unmount();
  }
 });
 it('Tab inserts four spaces, Shift+Tab removes them',()=>{
  render(<Editor initial="hello"/>);const element=screen.getByRole('textbox'),view=editorView(element);view.focus();
  key(element,'Tab');expect(editorValue(element)).toBe('    hello');expect(view.hasFocus).toBe(true);
  key(element,'Tab',{shiftKey:true});expect(editorValue(element)).toBe('hello');
 });
 it('supports Ctrl and Cmd undo/redo for ordinary edits and snippet expansion',()=>{
  render(<Editor/>);const element=screen.getByRole('textbox');setEditor(element,'input');complete(element,'input');expect(editorValue(element)).toBe('<input type="text">');
  key(element,'z',{ctrlKey:true});expect(editorValue(element)).toBe('input');
  key(element,'z',{metaKey:true,shiftKey:true});expect(editorValue(element)).toBe('<input type="text">');
  key(element,'z',{metaKey:true});expect(editorValue(element)).toBe('input');
  key(element,'y',{ctrlKey:true});expect(editorValue(element)).toBe('<input type="text">');
 });
 it('duplicates a line up/down with Ctrl or Cmd, and undo restores the original',()=>{
  render(<Editor initial={'one\ntwo'}/>);const element=screen.getByRole('textbox');
  key(element,'ArrowDown',{ctrlKey:true,shiftKey:true});expect(editorValue(element)).toBe('one\none\ntwo');
  key(element,'z',{metaKey:true});expect(editorValue(element)).toBe('one\ntwo');
  key(element,'ArrowUp',{metaKey:true,shiftKey:true});expect(editorValue(element)).toBe('one\none\ntwo');
 });
 it('types, pastes and undoes in parallel ranges; Escape collapses to one cursor',()=>{
  render(<Editor initial={'abc\nabc'}/>);const element=screen.getByRole('textbox'),view=editorView(element);
  act(()=>view.dispatch({selection:EditorSelection.create([EditorSelection.cursor(0),EditorSelection.cursor(4)])}));
  act(()=>view.dispatch(view.state.replaceSelection('X'),{userEvent:'input.paste',annotations:isolateHistory.of('full')}));
  expect(editorValue(element)).toBe('Xabc\nXabc');expect(view.state.selection.ranges).toHaveLength(2);
  key(element,'z',{ctrlKey:true});expect(editorValue(element)).toBe('abc\nabc');
  key(element,'Escape');expect(view.state.selection.ranges).toHaveLength(1);setEditor(element,'abc');key(element,'Tab');expect(editorValue(element)).toBe('abc    ');
 });
 it('applies Emmet completions at every cursor, preserves the full document and plain text',()=>{
  render(<Editor initial={'h1\nh1'}/>);const element=screen.getByRole('textbox'),view=editorView(element);
  act(()=>view.dispatch({selection:EditorSelection.create([EditorSelection.cursor(2),EditorSelection.cursor(5)],1)}));
  complete(element,'h1');expect(editorValue(element)).toBe('<h1></h1>\n<h1></h1>');
  act(()=>view.dispatch(view.state.replaceSelection('Hello'),{userEvent:'input.type'}));expect(editorValue(element)).toBe('<h1>Hello</h1>\n<h1>Hello</h1>');
  setEditor(element,'!');complete(element,'!');expect(editorValue(element)).toContain('<!DOCTYPE html>');
  act(()=>view.dispatch(view.state.replaceSelection('h1 '),{userEvent:'input.type'}));expect(editorValue(element)).toContain('<body>\n    h1 \n');
 });
 it('keeps the 20,000-character limit across multiple selections',()=>{
  render(<Editor initial={'a'.repeat(19999)}/>);const element=screen.getByRole('textbox'),view=editorView(element);
  act(()=>view.dispatch({selection:EditorSelection.create([EditorSelection.cursor(0),EditorSelection.cursor(19999)])}));
  act(()=>view.dispatch(view.state.replaceSelection('xx'),{annotations:Transaction.userEvent.of('input.type')}));expect(editorValue(element)).toHaveLength(19999);
 });
 it('does not suggest unknown CSS values or overwrite HTML attribute text',()=>{
  expect(codeSuggestions('<p title="color',15,'html')).toEqual([]);expect(codeSuggestions('.x { color: purple',18,'css')).toEqual([]);
 });
});
