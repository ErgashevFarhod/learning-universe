// @vitest-environment jsdom
import {afterEach,beforeAll,describe,it,expect,vi} from 'vitest';
import {render,screen,cleanup,waitFor} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {TaskView} from './TaskView';
import {api} from './api';
import {editorGeometry,setEditor,editorValue} from './editorTestUtils';
beforeAll(editorGeometry);
vi.mock('./api',()=>({api:vi.fn()}));
afterEach(()=>{cleanup();vi.resetAllMocks()});
const lesson={slug:'css-task-flex',subject:'css',title:'Flex task',summary:'Task',related:[],blocks:[
 {key:'target',text:'Target',code:'<div class="cards">HTML</div>',config:{css:'.cards { display:flex; }'}},
 {key:'starter',text:'Starter',code:'<div>Start</div>',config:{}},
 {key:'instructions',text:'Build a layout',hint:'Use flex',code:'',config:{}},
 {key:'criteria',text:'Parent flex\nGap\nNo overflow',code:'',config:{}}
]};
describe('Practical HTML/CSS tasks',()=>{
 it('separates target and student work, updates isolated preview, resets on confirmation',async()=>{
  vi.mocked(api).mockResolvedValue(lesson);vi.spyOn(window,'confirm').mockReturnValue(true);
  render(<TaskView slug={lesson.slug} language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
  const target=await screen.findByTitle('Образец');expect(target.getAttribute('srcdoc')).toContain('display:flex');
  expect(screen.getByText('Use flex').closest('details')?.open).toBe(false);
  const html=await screen.findByRole('textbox',{name:'Ваш HTML'}),css=await screen.findByRole('textbox',{name:'Ваш CSS'});
  setEditor(html,'<script>alert(1)</script><p class="demo">My work</p>');setEditor(css,'.demo {color:red}');
  expect(screen.getByTitle('Ваш результат').getAttribute('srcdoc')).not.toContain('My work');
  await userEvent.click(screen.getByRole('button',{name:'Показать результат'}));
  const output=screen.getByTitle('Ваш результат');expect(output.getAttribute('srcdoc')).toContain('My work');expect(output.getAttribute('srcdoc')).toContain('color:red');expect(output.getAttribute('srcdoc')).not.toContain('alert(1)');expect(output.getAttribute('sandbox')).toBe('');
  await userEvent.click(screen.getByRole('checkbox',{name:'Gap'}));expect(screen.getByText('Отмечено: 1 / 3')).toBeTruthy();
  await userEvent.click(screen.getByRole('button',{name:'Начать заново'}));expect(editorValue(html)).toBe('<div>Start</div>');expect(screen.getByText('Отмечено: 0 / 3')).toBeTruthy();
 });
 it('opens separate HTML exercises with empty editors and remembers each draft',async()=>{
  const slug='html-task-article';
  vi.mocked(api).mockResolvedValue({...lesson,slug,subject:'html',blocks:[
   {key:'task-01-target',text:'Picnic',code:'<ul><li>Water</li></ul>',config:{}},
   {key:'task-01-instructions',text:'Make a list',code:'',config:{}},
   {key:'task-02-target',text:'Two boxes',code:'<div class="card">Art</div>',config:{css:'.card { background: pink; }'}},
   {key:'task-02-instructions',text:'Build a box',code:'',config:{}},
  ]});
  render(<TaskView slug={slug} language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}} embedded/>);
  let editor=await screen.findByRole('textbox',{name:'Ваш HTML'});
  expect(editorValue(editor)).toBe('');
  setEditor(editor,'<ul><li>Water</li></ul>');
  await userEvent.click(screen.getByRole('button',{name:'Показать результат'}));
  expect(screen.getByTitle('Ваш результат').getAttribute('srcdoc')).toContain('<li>Water</li>');
  await userEvent.click(screen.getByRole('button',{name:'2. Two boxes'}));
  editor=await screen.findByRole('textbox',{name:'Ваш HTML'});
  expect(editorValue(editor)).toBe('');
  expect(screen.getByTitle('Ваш результат').getAttribute('srcdoc')).toContain('background: pink');
  await userEvent.click(screen.getByRole('button',{name:'1. Picnic'}));
  expect(editorValue(await screen.findByRole('textbox',{name:'Ваш HTML'}))).toContain('Water');
 });
 it('keeps draft across RU/UZ reload, removes private work after revocation',async()=>{
  vi.mocked(api).mockResolvedValue(lesson);
  const view=render(<TaskView slug={lesson.slug} language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
  await screen.findByTitle('Образец');setEditor(await screen.findByRole('textbox',{name:'Ваш HTML'}),'<p>Saved in this task</p>');
  view.rerender(<TaskView slug={lesson.slug} language="uz" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
  await screen.findByTitle('Namuna');expect(editorValue(await screen.findByRole('textbox',{name:'Sizning HTML'}))).toContain('Saved in this task');
  vi.mocked(api).mockRejectedValue(new Error('access_required'));
  view.rerender(<TaskView slug={lesson.slug} language="uz" accessStatus="revoked" onBack={()=>{}} onLogin={()=>{}}/>);
  await waitFor(()=>expect(screen.getByRole('alert').textContent).toContain('yopiq'));expect(screen.queryByTitle('Namuna')).toBeNull();expect(screen.queryByRole('textbox')).toBeNull();
 });
});
