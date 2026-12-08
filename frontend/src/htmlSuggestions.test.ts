import {describe,it,expect} from 'vitest';
import {htmlSuggestions} from './htmlSuggestions';
function apply(code:string,label:string,caret=code.length){const entry=htmlSuggestions(code,caret).find(item=>item.label===label);expect(entry).toBeTruthy();return {text:code.slice(0,entry!.start)+entry!.text+code.slice(entry!.end),caret:entry!.caret}}
describe('HTML abbreviations and default attributes',()=>{
 it('expands bare tags, including within ordinary text nodes, without an opening bracket',()=>{
  expect(apply('h1','h1')).toEqual({text:'<h1></h1>',caret:4});
  const source='<p>h1</p>',result=apply(source,'h1',5);expect(result.text).toBe('<p><h1></h1></p>');
  expect(apply('A heading: h2','h2').text).toBe('A heading: <h2></h2>');
  expect(htmlSuggestions('Keep h1 ',8)).toEqual([]);
 });
 it('uses default attributes and common input type variants',()=>{
  expect(apply('input','input').text).toBe('<input type="text">');
  expect(apply('input:email','input:email').text).toBe('<input type="email">');
  expect(apply('img','img').text).toBe('<img src="" alt="">');
  expect(apply('a','a')).toEqual({text:'<a href=""></a>',caret:9});
  expect(apply('link:css','link:css').text).toBe('<link rel="stylesheet" href="style.css">');
  expect(apply('<inp','<input>').text).toBe('<input type="text">');
 });
 it('expands ! and html:5 into a document and puts the cursor in body',()=>{
  for(const abbreviation of ['!','html:5']){
   const result=apply(abbreviation,abbreviation);
   expect(result.text).toContain('<!DOCTYPE html>');expect(result.text).toContain('<meta name="viewport"');
   expect(result.text.slice(0,result.caret)).toMatch(/<body>\n    $/);expect(result.text.slice(result.caret)).toBe('\n</body>\n</html>');
   expect(result.text).not.toContain('\uE000');
  }
 });
 it('adds class/id and bounded child/repeat snippets with readable indentation',()=>{
  expect(apply('div.card#intro','div.card#intro').text).toBe('<div id="intro" class="card"></div>');
  expect(apply('    ul>li*3','ul>li*3').text).toBe('    <ul>\n        <li></li>\n        <li></li>\n        <li></li>\n    </ul>');
  expect(htmlSuggestions('li*999',6)).toEqual([]);const large='div*20>div*20>div*20>div*20';expect(htmlSuggestions(large,large.length)).toEqual([]);
 });
 it('completes attributes and known values, preserving existing punctuation',()=>{
  expect(apply('<input na','name').text).toBe('<input name=""');
  expect(apply('<input type="em','email').text).toBe('<input type="email');
  expect(apply('<input ty="text">','type',9).text).toBe('<input type="text">');
  expect(htmlSuggestions('<input name="user" ',18,true).some(item=>item.label==='name')).toBe(false);
  expect(htmlSuggestions('<p title="h1',12)).toEqual([]);
  expect(htmlSuggestions('<!-- h1',7)).toEqual([]);
  expect(apply('<p title="a>b">h1','h1').text).toBe('<p title="a>b"><h1></h1>');
 });
});
