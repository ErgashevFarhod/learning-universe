// @vitest-environment jsdom
import {afterEach,it,expect,vi} from 'vitest';
import {render,screen,cleanup,waitFor} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {PresentationLesson} from './PresentationLesson';
import {api} from './api';
import {previewDocument} from './HtmlPreview';
vi.mock('./api',()=>({api:vi.fn()}));
afterEach(()=>{cleanup();vi.resetAllMocks();history.replaceState(null,'','/')});
const data={title:'Flexbox',summary:'Summary',prerequisites:'Display',objectives:'Axes',subject:'css',blocks:[{key:'intro',kind:'theory',text:'First screen\nIntroduction',code:'',hint:'',visualization:'',config:{slide_type:'concept'}},{key:'lab',kind:'visualization',text:'Second screen\nTry it',code:'<div class="cards"><div>HTML</div></div>',hint:'',visualization:'css-lab',config:{slide_type:'visualization',lab:'flexbox'}}]};
it('changes screens and preserves lab values across notes/slides modes and language',async()=>{
 vi.mocked(api).mockResolvedValue(data);const view=render(<PresentationLesson slug="css-flexbox" language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
 await screen.findByText('First screen');await userEvent.click(screen.getByRole('button',{name:'2. Second screen'}));
 await userEvent.selectOptions(screen.getByLabelText('Направление'),'column');
 await userEvent.click(screen.getByRole('button',{name:'Конспект'}));expect((screen.getByLabelText('Направление') as HTMLSelectElement).value).toBe('column');
 await userEvent.click(screen.getByRole('button',{name:'Презентация'}));expect((screen.getByLabelText('Направление') as HTMLSelectElement).value).toBe('column');
 expect(location.search).toContain('css-flexbox');view.rerender(<PresentationLesson slug="css-flexbox" language="uz" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
 await screen.findByLabelText('Yo‘nalish');expect(screen.getByRole('button',{name:'2. Second screen'}).getAttribute('aria-current')).toBe('step');
});
it('escapes CSS style-breakout and preserves table borders/caption',()=>{
 const html=previewDocument('<table border="2"><caption>Courses</caption><tr><th>HTML</th></tr></table>','p {color:red} </style><script>evil()</script>');
 const parsed=new DOMParser().parseFromString(html,'text/html');expect(parsed.querySelector('script')).toBeNull();expect(parsed.querySelector('table')?.getAttribute('border')).toBe('2');expect(parsed.querySelector('caption')?.textContent).toBe('Courses');
});
it('keeps teaching anchors inside the preview and loads both paths to the sample image',()=>{
 const html=previewDocument('<a href="#practice">Practice</a><a href="/other">Other</a><a href="javascript:alert(1)">Script</a><h2 id="practice">Task</h2><img src="images/course.svg"><img src="../images/course.svg"><img src="https://example.com/course.svg">');
 const body=new DOMParser().parseFromString(html,'text/html').body;
 expect([...body.querySelectorAll('a')].map(link=>link.getAttribute('href'))).toEqual(['about:srcdoc#practice',null,null]);
 expect([...body.querySelectorAll('img')].map(img=>img.getAttribute('src')?.startsWith('data:image/svg+xml,')??false)).toEqual([true,true,false]);
});
it('removes loaded lesson on denied refresh',async()=>{
 vi.mocked(api).mockResolvedValueOnce(data).mockRejectedValueOnce(new Error('access_required'));const view=render(<PresentationLesson slug="css-flexbox" language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);await screen.findByText('First screen');
 view.rerender(<PresentationLesson slug="css-flexbox" language="ru" accessStatus="revoked" onBack={()=>{}} onLogin={()=>{}}/>);await waitFor(()=>expect(screen.getByRole('alert').textContent).toContain('закрыт'));expect(screen.queryByText('First screen')).toBeNull();
});
it('keeps the current screen and lab state when the teacher returns to the tab',async()=>{
 vi.mocked(api).mockResolvedValue(data);render(<PresentationLesson slug="css-flexbox" language="ru" accessStatus="approved" onBack={()=>{}} onLogin={()=>{}}/>);
 await screen.findByText('First screen');await userEvent.click(screen.getByRole('button',{name:'2. Second screen'}));
 await userEvent.selectOptions(screen.getByLabelText('Направление'),'column');
 history.replaceState(null,'','/');
 document.dispatchEvent(new Event('visibilitychange'));
 await waitFor(()=>expect(api).toHaveBeenCalledTimes(2));
 expect(screen.queryByRole('status')).toBeNull();
 expect(screen.getByRole('button',{name:'2. Second screen'}).getAttribute('aria-current')).toBe('step');
 expect((screen.getByLabelText('Направление') as HTMLSelectElement).value).toBe('column');
});
it('keeps text formatting tags in the preview',()=>{
 const html=previewDocument('<p>H<sub>2</sub>O m<sup>2</sup> <b>b</b> <i>i</i> <u>u</u> <s>10$</s> <mark>7$</mark></p>','');
 const p=new DOMParser().parseFromString(html,'text/html').body.querySelector('p')!;
 expect(['sub','sup','b','i','u','s','mark'].map(tag=>p.querySelector(tag)?.textContent)).toEqual(['2','2','b','i','u','10$','7$']);
});
it('shows the demo picture for CSS background-image urls',()=>{
 const html=previewDocument('<div class="a"></div>','.a { background-image: url("images/course.svg"); } .b { background: url(../images/course.svg) no-repeat; }');
 expect(html).not.toContain('images/course.svg');
 expect(html.match(/url\("data:image\/svg\+xml,/g)?.length).toBe(2);
});
