import {it,expect} from 'vitest';
import {referenceScore,normalizeSearch} from './referenceSearch';
import type {Block} from './learning';
const b=(key:string,text:string,code='',config:Block['config']={}):Block=>({key,text,code,config,kind:'theory',hint:'',visualization:''});
it('finds hidden content and code even if the compact heading does not contain the query',()=>{
 const entry=b('lists-12-add','append()\nДобавляем значение к коллекции.','items = []\nitems.append(4)');
 for(const query of ['list','lis','список','ro‘yxat','append 4'])expect(referenceScore(entry,query)).toBeGreaterThan(0);
 expect(referenceScore(entry,'append imaginary')).toBe(0);
});
it('searches CSS, helper files and expected output, and normalizes punctuation',()=>{
 expect(referenceScore(b('box-padding','padding\nВнутренний отступ','',{css:'.card { padding: 12px; }'}),'отступ padding')).toBeGreaterThan(0);
 expect(referenceScore(b('modules-custom','import\nМодуль','',{files:[{name:'tools.py',code:'def triple(n): return n * 3'}]}),'triple')).toBeGreaterThan(0);
 expect(referenceScore(b('basics-print','print()\nВывод','print(1, 2, sep = "-")'),'sep=')).toBeGreaterThan(0);
 expect(referenceScore(b('basics-print','print()\nВывод','',{output:'Salom'}),'salom')).toBeGreaterThan(0);
 expect(normalizeSearch('ROʻYXAT Ё')).toBe('royxat е');
});
it('ranks exact headings above incidental body matches and avoids end/append confusion',()=>{
 expect(referenceScore(b('text-x','sep\nРазделитель'),'sep')).toBeGreaterThan(referenceScore(b('text-y','print()\nИспользуйте sep'),'sep'));
 expect(referenceScore(b('lists-add','append()\nДобавление','items.append(1)'),'end')).toBe(0);
});
it('finds HTML and OOP terms through description and translated synonyms',()=>{
 expect(referenceScore(b('table-caption','<caption>\nЗаголовок таблицы','<table><caption>Shop</caption></table>'),'jadval')).toBeGreaterThan(0);
 expect(referenceScore(b('inheritance-super','super()\nВызов родительского метода'),'vorislik')).toBeGreaterThan(0);
});
