// @vitest-environment jsdom
import {afterEach,it,expect} from 'vitest';
import {render,cleanup} from '@testing-library/react';
import {LessonParagraph} from './OopText';
afterEach(cleanup);
it('marks definitions with parenthetical explanations in RU and UZ',()=>{
 for(const text of ['Класс — шаблон.','Объект (или экземпляр класса) — конкретная вещь.','Атрибуты — данные объекта.','Методы — действия объекта.','Obyekt (yoki klass nusxasi) — aniq narsa.']){
  const {container,unmount}=render(<LessonParagraph text={text} oop/>);
  expect(container.querySelector('.oop-key-point')).toBeTruthy();unmount();
 }
});
it('emphasizes inflected terms without changing ordinary Uzbek prose',()=>{
 const text='У объекта есть атрибуты класса. Obyektning atributlari bor. Bu oddiy gap.';
 const {container}=render(<LessonParagraph text={text} oop/>);
 expect(container.textContent).toBe(text);
 expect(Array.from(container.querySelectorAll('strong')).map(e=>e.textContent)).toContain('объекта');
 expect(Array.from(container.querySelectorAll('strong')).map(e=>e.textContent)).toContain('Obyektning');
 expect(Array.from(container.querySelectorAll('strong')).map(e=>e.textContent)).toContain('atributlari');
 expect(container.querySelectorAll('code')).toHaveLength(0);
});
