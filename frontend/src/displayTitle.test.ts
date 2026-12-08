import {it,expect} from 'vitest';
import {displayTitle} from './displayTitle';
it('uses subject-local numbers while leaving nonnumeric headings alone',()=>{
 expect(displayTitle('oop','41 урок — задачи')).toBe('01 · задачи');
 expect(displayTitle('oop','45-dars — masalalar')).toBe('05 · masalalar');
 expect(displayTitle('oop','42 · Методы')).toBe('02 · Методы');
 expect(displayTitle('css','07 · CSS')).toBe('01 · CSS');expect(displayTitle('css','09 · CSS')).toBe('03 · CSS');expect(displayTitle('css','16 · CSS')).toBe('10 · CSS');
 expect(displayTitle('python','01 · Задачи')).toBe('01 · Задачи');
 expect(displayTitle('python','Справочник')).toBe('Справочник');
});
