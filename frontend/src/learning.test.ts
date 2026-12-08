import {describe,it,expect} from 'vitest';
import {resolveIndex,lessonText} from './learning';
describe('index model',()=>{
 it('maps positive and negative addresses to the same element',()=>{expect(resolveIndex(4,'2').position).toBe(2);expect(resolveIndex(4,'-2').position).toBe(2);expect(resolveIndex(4,'-4').position).toBe(0);expect(resolveIndex(4,'-0').position===0).toBe(true)});
 it('rejects indices outside both boundaries and empty lists',()=>{for(const value of ['4','-5'])expect(resolveIndex(4,value).valueExists).toBe(false);expect(resolveIndex(0,'0').valueExists).toBe(false);expect(resolveIndex(0,'-1').valueExists).toBe(false)});
 it('does not coerce decimals, missing values or expressions into indices',()=>{for(const value of ['',' ','2.5','Infinity','1+1','1234567'])expect(resolveIndex(4,value).validInput).toBe(false)});
 it('includes both languages for every learning control',()=>expect(Object.keys(lessonText.ru).sort()).toEqual(Object.keys(lessonText.uz).sort()));
});
