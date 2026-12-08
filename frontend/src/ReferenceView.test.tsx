// @vitest-environment jsdom
import {afterEach,describe,it,expect,vi} from 'vitest';
import {render,screen,cleanup,waitFor} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {ReferenceView,previewDocument} from './ReferenceView';
import {api} from './api';
vi.mock('./api',()=>({api:vi.fn()}));
afterEach(()=>{cleanup();vi.resetAllMocks()});
const lesson={title:'HTML · Справочник',summary:'Summary',blocks:[{key:'text-break',text:'<br>\nПеренос строки',hint:'Note',code:'<p>A<br>B</p>'},{key:'form-input',text:'<input>\nПоле ввода',hint:'Name',code:'<input name="student">'}]};
describe('HTML reference',()=>{
 it('filters examples and renders isolated result',async()=>{
  vi.mocked(api).mockResolvedValue(lesson);render(<ReferenceView language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
  await screen.findByText('<br>');expect(screen.queryByTitle('Результат: <br>')).toBeNull();await userEvent.click(screen.getByRole('button',{name:/<br>/}));const frame=await screen.findByTitle('Результат: <br>');expect(frame.getAttribute('sandbox')).toBe('');expect(frame.getAttribute('srcdoc')).toContain('<p>A<br>B</p>');
  await userEvent.type(screen.getByRole('textbox',{name:'Найти тег или атрибут'}),'input');
  expect(screen.queryByText('<br>')).toBeNull();expect(screen.getByText('<input>')).toBeTruthy();
  await userEvent.clear(screen.getByRole('textbox'));await userEvent.click(screen.getByRole('button',{name:'Формы'}));expect(screen.queryByText('<br>')).toBeNull();
 });
 it('rechecks and removes material when approval is revoked',async()=>{
  vi.mocked(api).mockResolvedValueOnce(lesson).mockRejectedValueOnce(new Error('access_required'));
  const view=render(<ReferenceView language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);await screen.findByText('<br>');
  view.rerender(<ReferenceView language="ru" accessStatus="revoked" onBack={()=>{}} onLogin={()=>{}}/>);
  await waitFor(()=>expect(screen.getByRole('alert').textContent).toContain('закрыт'));expect(screen.queryByText('<br>')).toBeNull();
 });
 it('removes scripts, handlers, resource requests and external navigation',()=>{
  const html=previewDocument('<script>alert(1)</script><img src="https://evil.example/a" onerror="alert(1)"><iframe src="https://evil.example"></iframe><a href="javascript:alert(1)" target="_top">x</a><form action="https://evil.example"><input name="x"></form><a href="#ok">ok</a>');
  expect(html).not.toContain('evil.example');expect(html).not.toContain('alert(1)');expect(html).not.toContain('<iframe');expect(html).toContain('form-action');expect(html).toContain('href="about:srcdoc#ok"');
 });
});

describe('CSS reference and disclosure defaults',()=>{
 it('keeps br and table closed on normal entry; opens a linked topic',async()=>{
  history.replaceState(null,'','/#/html/reference');
  vi.mocked(api).mockResolvedValue({...lesson,blocks:[...lesson.blocks,{key:'table-table',text:'<table>\nТаблица',hint:'Table',code:'<table><tr><td>A</td></tr></table>'}]});
  const view=render(<ReferenceView language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
  await screen.findByText('<br>');expect(screen.queryAllByTitle(/Результат:/)).toHaveLength(0);
  expect(screen.getByRole('button',{name:/<table>/}).getAttribute('aria-expanded')).toBe('false');expect(screen.getByRole('heading',{name:'Таблицы'})).toBeTruthy();expect(screen.getByRole('heading',{name:'Текст'})).toBeTruthy();
  view.unmount();history.replaceState(null,'','/#/html/reference/html-reference/table-table');
  render(<ReferenceView language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
  Element.prototype.scrollIntoView=vi.fn();
  expect(await screen.findByTitle('Результат: <table>')).toBeTruthy();
  history.replaceState(null,'','/');
 });
 it('loads CSS endpoint, filters properties, renders actual CSS inside sandbox',async()=>{
  vi.mocked(api).mockResolvedValue({title:'CSS · Справочник',summary:'CSS',blocks:[{key:'flex-display',text:'display: flex\nСоздаёт flex-контейнер',hint:'Parent',code:'<div class="cards">A</div>',config:{css:'.cards { display: flex; gap: 12px; }'}}]});
  render(<ReferenceView subject="css" language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
  await screen.findByText('display: flex');expect(vi.mocked(api)).toHaveBeenCalledWith('content/css-reference/?lang=ru');expect(screen.getByRole('heading',{name:'Flexbox'})).toBeTruthy();
  await userEvent.click(screen.getByRole('button',{name:/display: flex/}));
  const frame=screen.getByTitle('Результат: display: flex');expect(frame.getAttribute('srcdoc')).toContain('display: flex; gap: 12px;');expect(frame.getAttribute('sandbox')).toBe('');
  await userEvent.type(screen.getByRole('textbox',{name:'Найти свойство или селектор'}),'gap');expect(screen.getByText('display: flex')).toBeTruthy();
  await userEvent.click(screen.getByRole('button',{name:'Цвет и фон'}));expect(screen.queryByText('display: flex')).toBeNull();
 });
});

describe('OOP reference',()=>{
 const data={title:'ООП · Справочник',summary:'По пяти урокам',related:[{slug:'oop-class-instance',subject:'oop',title:'41 · Класс',topics:{}}],blocks:[
  {key:'basics-self',text:'self\nТекущий объект',hint:'Передаётся автоматически.',code:'print(1)',config:{output:'1\n',lesson_slug:'oop-class-instance'}},
  {key:'errors-attribute',text:'AttributeError\nАтрибут отсутствует',hint:'Проверьте имя.',code:'print(2)',config:{output:'2\n',lesson_slug:'oop-class-instance'}}
 ]};
 it('starts collapsed, groups/searches Python concepts and displays verified text output',async()=>{
  vi.mocked(api).mockResolvedValue(data);const user=userEvent.setup();
  render(<ReferenceView subject="oop" language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
  await screen.findByRole('heading',{name:data.title});expect(api).toHaveBeenCalledWith('content/oop-reference/?lang=ru');
  expect(document.querySelector('.code-example')).toBeNull();
  await user.click(screen.getByRole('button',{name:/^self$/}));
  expect(document.querySelector('.oop-output pre')?.textContent).toBe('1\n');expect(document.querySelector('iframe')).toBeNull();
  expect(screen.getByRole('link',{name:/Связанный урок/}).getAttribute('href')).toBe('#/oop/lessons/oop-class-instance');
  await user.type(screen.getByRole('textbox',{name:'Найти понятие, метод или ошибку'}),'AttributeError');
  expect(screen.queryByRole('button',{name:/^self$/})).toBeNull();
  await user.clear(screen.getByRole('textbox'));await user.click(screen.getByRole('button',{name:'Частые ошибки'}));
  expect(document.querySelectorAll('.ref-entry')).toHaveLength(1);
 });
 it('translates controls and removes content after access revocation',async()=>{
  vi.mocked(api).mockResolvedValue({...data,title:'OOP · Qo‘llanma'});
  const props={subject:'oop' as const,language:'uz' as const,onBack:()=>{},onLogin:()=>{}};
  const view=render(<ReferenceView {...props} accessStatus="approved"/>);
  await screen.findByRole('textbox',{name:'Tushuncha, metod yoki xatoni qidirish'});
  expect(screen.getByRole('button',{name:'Klass va obyekt'})).toBeTruthy();
  vi.mocked(api).mockRejectedValue(new Error('access_required'));view.rerender(<ReferenceView {...props} accessStatus="revoked"/>);
  await screen.findByRole('alert');expect(document.querySelector('.ref-entry')).toBeNull();
 });
});
it('groups Python references, keeps examples closed and renders code/output with the linked lesson',async()=>{
 vi.mocked(api).mockResolvedValue({title:'Python · Справочник',summary:'23 урока',related:[{slug:'python-10-string-methods',subject:'python',title:'10 · Строки',topics:{}}],blocks:[{key:'strings-10-split',text:'split()\nРазбивает строку.',hint:'Без аргумента объединяет пробелы.',code:'print("a b".split())',config:{output:"['a', 'b']\n",lesson_slug:'python-10-string-methods'}}]});
 const user=userEvent.setup();render(<ReferenceView subject="python" language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
 await screen.findByRole('heading',{name:'Python · Справочник'});expect(document.querySelectorAll('.ref-detail')).toHaveLength(0);
 await user.click(screen.getByRole('button',{name:/split\(\)/}));expect(screen.getByText("['a', 'b']")).toBeTruthy();expect(document.querySelector('iframe')).toBeNull();expect(screen.getByRole('link',{name:/Связанный урок/}).getAttribute('href')).toBe('#/python/lessons/python-10-string-methods');
});
it('keeps descriptions out of compact buttons but searches them and resets an old group filter',async()=>{
 vi.mocked(api).mockResolvedValue({title:'Python · Справочник',summary:'Reference',blocks:[
  {key:'strings-10-split',text:'split()\nСкрытое объяснение про разделитель',hint:'',code:'print("a,b".split(","))',config:{}},
  {key:'lists-12-add',text:'append()\nДобавить элемент',hint:'',code:'items = []',config:{}}
 ]});const user=userEvent.setup();render(<ReferenceView subject="python" language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
 await screen.findByText('split()');expect(screen.getByRole('button',{name:'split()'}).textContent).toBe('split()');expect(screen.queryByText(/Скрытое объяснение/)).toBeNull();
 await user.click(screen.getByRole('button',{name:'Списки и кортежи'}));expect(screen.queryByText('split()')).toBeNull();
 await user.type(screen.getByRole('textbox'),'разделитель');expect(screen.getByText('split()')).toBeTruthy();
 expect(screen.queryByText(/Скрытое объяснение/)).toBeNull();await user.click(screen.getByRole('button',{name:'split()'}));expect(screen.getByText(/Скрытое объяснение/)).toBeTruthy();
});
