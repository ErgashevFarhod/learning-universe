// @vitest-environment jsdom
import {render,screen,fireEvent,within,cleanup} from '@testing-library/react';
import {describe,it,expect,afterEach} from 'vitest';
import {PythonIllustration} from './PythonIllustration';

afterEach(cleanup);

describe('Python introduction diagrams',()=>{
 it('shows request stages and switches the actual explanation',()=>{
  render(<PythonIllustration variant="bridge" language="ru"/>);
  fireEvent.click(screen.getByRole('button',{name:/03 Данные/}));
  expect(screen.getByText(/читает актуальный товар/)).toBeTruthy();
  expect(screen.getByRole('button',{name:/03 Данные/}).getAttribute('aria-pressed')).toBe('true');
 });
 it('distinguishes a quoted number from an integer and a boolean in Uzbek',()=>{
  render(<PythonIllustration variant="types" language="uz"/>);
  fireEvent.click(screen.getByRole('button',{name:/str string/}));
  expect(screen.getByText('print(type("18"))')).toBeTruthy();
  expect(screen.getByText("<class 'str'>")).toBeTruthy();
  fireEvent.click(screen.getByRole('button',{name:/bool Boolean/}));
  expect(screen.getByText("<class 'bool'>")).toBeTruthy();
 });
 it('retains the old object for saved_age when age is rebound',()=>{
  render(<PythonIllustration variant="memory" language="ru"/>);
  fireEvent.click(screen.getByRole('button',{name:'age = 19'}));
  expect(screen.getByText('age → 19')).toBeTruthy();
  expect(screen.getByText('saved_age → 18')).toBeTruthy();
  expect(screen.getByText('18')).toBeTruthy();expect(screen.getByText('19')).toBeTruthy();
  fireEvent.click(screen.getByRole('button',{name:'age = 18'}));
  expect(screen.queryByText('19')).not.toBeTruthy();
 });
 it('adds output only on print steps and resets independently',()=>{
  render(<PythonIllustration variant="walk" language="ru"/>);
  const next=screen.getByRole('button',{name:'Следующая команда'});
  fireEvent.click(next);
  const state=screen.getByText('Текущее значение').parentElement!;
  expect(within(state).getByText('—')).toBeTruthy();
  fireEvent.click(next);expect(within(state).getByText('Ali')).toBeTruthy();
  fireEvent.click(next);expect(within(state).getByText('Ali')).toBeTruthy();
  expect(within(state).getByText('student_name → "Malika"')).toBeTruthy();
  fireEvent.click(next);expect((next as HTMLButtonElement).disabled).toBe(true);expect(state.querySelector('pre')?.textContent).toBe('Ali\nMalika');
  fireEvent.click(screen.getByRole('button',{name:'Сначала'}));expect((next as HTMLButtonElement).disabled).toBe(false);
  expect(state.querySelector('pre')?.textContent).toBe('—');
 });
 it('provides attributed company sources in both languages',()=>{
  const {rerender}=render(<PythonIllustration variant="companies" language="ru"/>);
  expect(screen.getAllByRole('link')).toHaveLength(3);
  rerender(<PythonIllustration variant="companies" language="uz"/>);
  expect(screen.getByRole('link',{name:/Dropbox/}).getAttribute('href')).toContain('dropbox.tech/');
  expect(screen.getAllByText(/Muhandislik maqolasi/)).toHaveLength(3);
 });
});
it('shows exact boundaries and all four logical combinations',()=>{
 const view=render(<PythonIllustration variant="branch" language="ru"/>);
 fireEvent.click(screen.getByRole('button',{name:'age = 18'}));expect(screen.getByText('True')).toBeTruthy();
 view.rerender(<PythonIllustration variant="logic" language="ru"/>);
 expect(screen.getByRole('status').textContent).toBe('False');
 fireEvent.click(screen.getByRole('button',{name:'is_active = False'}));expect(screen.getByRole('status').textContent).toBe('True');
 fireEvent.click(screen.getByRole('button',{name:'has_stock = True'}));expect(screen.getByRole('status').textContent).toBe('False');
 fireEvent.click(screen.getByRole('button',{name:'or'}));expect(screen.getByRole('status').textContent).toBe('True');
 fireEvent.click(screen.getByRole('button',{name:'is_active = True'}));expect(screen.getByRole('status').textContent).toBe('False');
});
it('finishes a range after its final value, never printing stop',()=>{
 render(<PythonIllustration variant="for-loop" language="uz"/>);
 const next=screen.getByRole('button',{name:'Siklning keyingi qadami'});
 for(let i=0;i<4;i++)fireEvent.click(next);
 expect(screen.getByText('Sikl tugadi')).toBeTruthy();expect((next as HTMLButtonElement).disabled).toBe(true);
 expect(document.querySelector('.python-walk-state pre')?.textContent).toBe('1\n2\n3');
});
it('maps the same character to positive and negative indices',()=>{
 render(<PythonIllustration variant="string-index" language="ru"/>);
 fireEvent.click(screen.getByRole('button',{name:'Индекс 5: n'}));expect(screen.getByText('text[5]')).toBeTruthy();expect(screen.getByRole('status').textContent).toBe('"n"');
 fireEvent.click(screen.getByRole('button',{name:'Считать с конца'}));expect(screen.getByText('text[-1]')).toBeTruthy();
 fireEvent.click(screen.getByRole('button',{name:'Индекс -6: P'}));expect(screen.getByText('text[-6]')).toBeTruthy();expect(screen.getByRole('status').textContent).toBe('"P"');
});
it('preserves explicit empty fields and distinguishes empty input modes',()=>{
 render(<PythonIllustration variant="split-join" language="ru"/>);
 fireEvent.click(screen.getByRole('button',{name:'Пустые поля'}));fireEvent.click(screen.getByRole('button',{name:'split(",")'}));
 expect(screen.getAllByText('пустая строка')).toHaveLength(2);
 fireEvent.click(screen.getByRole('button',{name:'join "-"'}));expect(screen.getByRole('status').textContent).toBe('"a--b-"');
 fireEvent.click(screen.getByRole('button',{name:'Пустой ввод'}));expect(screen.getAllByText('пустая строка')).toHaveLength(1);
 fireEvent.click(screen.getByRole('button',{name:'split()'}));expect(screen.getByText('Нет частей: []')).toBeTruthy();
});
