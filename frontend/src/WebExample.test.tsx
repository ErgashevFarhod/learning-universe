// @vitest-environment jsdom
import {afterEach,describe,it,expect,vi} from 'vitest';
import {cleanup,render,screen} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {WebExample} from './WebExample';
afterEach(cleanup);
describe('all teaching examples are readable by default',()=>{
 it('formats lesson/lab/solution code without changing the preview and copies what is displayed',async()=>{
  const html='<article><h2>Title</h2><p>Text</p></article>',css='article { padding: 12px; color: red; } @media (min-width: 560px) { article { padding: 24px; } }';
  const user=userEvent.setup(),write=vi.spyOn(navigator.clipboard,'writeText').mockResolvedValue();
  const {container}=render(<WebExample html={html} css={css} language="ru"/>);
  const sources=container.querySelectorAll('pre');expect(sources[0].querySelectorAll('.ref-code-line').length).toBe(4);expect(sources[1].querySelectorAll('.ref-code-line').length).toBeGreaterThan(7);
  const frame=screen.getByTitle('Результат: HTML');expect(frame.getAttribute('srcdoc')).toContain(css);expect(frame.getAttribute('srcdoc')).toContain(html);
  await user.click(screen.getAllByRole('button',{name:'Копировать'})[1]);expect(write.mock.calls[0][0]).toContain('article {\n    padding: 12px;\n    color: red;\n}');
 });
});
