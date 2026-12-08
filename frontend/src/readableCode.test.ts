// @vitest-environment jsdom
import {describe,it,expect} from 'vitest';
import {readableCSS,readableHTML} from './readableCode';
describe('readable reference sources',()=>{
 it('puts HTML structure on separate indented lines while preserving inline adjacency and raw pre text',()=>{
  const code='<article class="card"><h2>Course</h2><p><span>A</span><span>B</span></p><pre>  x\n y</pre></article>';
  const result=readableHTML(code);expect(result).toContain('\n    <h2>Course</h2>\n');expect(result).toContain('<span>A</span><span>B</span>');expect(result).toContain('<pre>  x\n y</pre>');
  const doc=(source:string)=>new DOMParser().parseFromString(source,'text/html');expect(doc(result).querySelector('p')?.textContent).toBe(doc(code).querySelector('p')?.textContent);
 });
 it('keeps author line breaks and puts form children on their own lines',()=>{
  const written='<form>\n  <label>Name <input name="name"></label>\n  <button>Join</button>\n</form>';expect(readableHTML(written)).toBe(written);
  expect(readableHTML('<p><label>Name <input name="n"></label></p>')).toBe('<p>\n    <label>Name <input name="n"></label>\n</p>');
  expect(readableHTML('<form><label>Name</label><button>Join</button></form>')).toBe('<form>\n    <label>Name</label>\n    <button>Join</button>\n</form>');
 });
 it('formats nested CSS without splitting strings, comments or function semicolons',()=>{
  const code='@media (min-width: 560px) { .card { color: red; content: "a; { b }"; background: url("data:x;y"); } }';
  const result=readableCSS(code);expect(result).toContain('\n    .card {\n        color: red;\n');expect(result).toContain('content: "a; { b }";');expect(result).toContain('url("data:x;y")');
 });
});
