import {useState} from 'react';
import {HtmlCode} from './HtmlPreview';
import {CopyButton} from './CopyButton';
import type {Block} from './learning';
import type {Language} from './worlds';
import landing from './assets/html03/landing.jpg';

// Teacher-owned landing mock-up (header + hero + footer). Boxes are in % of the image.
type Part = 'header'|'nav'|'main'|'section'|'footer';
const PARTS: Part[] = ['header','nav','main','section','footer'];
const COLORS: Record<Part,string> = {header:'#fa8555', nav:'#24a865', main:'#6b7bd6', section:'#2f9be0', footer:'#c44fc9'};
const BOXES: Record<Part,{x:number;y:number;w:number;h:number}[]> = {
 header: [{x:0,y:0,w:100,h:14.7}],
 nav: [{x:36.5,y:4,w:27,h:6.2},{x:63,y:90.3,w:25.6,h:5.6}],
 main: [{x:0,y:14.7,w:100,h:70.7}],
 section: [{x:12,y:24,w:76,h:55}],
 footer: [{x:0,y:85.4,w:100,h:14.6}],
};
const words = {
 ru: {
  all: 'Показать всё',
  caption: 'Нажмите на тег — на макете подсветится его область, а ниже появится его код.',
  header: 'Шапка — вся полоса сверху: логотип, меню и кнопка. Повторяется на каждой странице.',
  nav: 'Только ссылки меню — без логотипа и кнопки. nav может быть несколько: здесь второй в подвале.',
  main: 'Главное содержимое страницы. На странице только один main.',
  section: 'Раздел внутри main: первый экран с заголовком, текстом и кнопками.',
  footer: 'Подвал: логотип и вторые ссылки. Тоже повторяется на каждой странице.',
  allText: 'Сайт — это коробки внутри коробок: header и footer по краям, main посередине, nav внутри шапки и подвала, section внутри main.',
 },
 uz: {
  all: 'Hammasini ko‘rsatish',
  caption: 'Tegni bosing — maketda uning sohasi yonadi, pastda esa uning kodi chiqadi.',
  header: 'Sarlavha qismi — tepadagi butun chiziq: logotip, menyu va tugma. Har bir sahifada takrorlanadi.',
  nav: 'Faqat menyu havolalari — logotip va tugmasiz. nav bir nechta bo‘lishi mumkin: bu yerda ikkinchisi pastki qismda.',
  main: 'Sahifaning asosiy mazmuni. Sahifada faqat bitta main bo‘ladi.',
  section: 'main ichidagi bo‘lim: sarlavha, matn va tugmalar bor birinchi ekran.',
  footer: 'Pastki qism: logotip va ikkinchi havolalar. U ham har bir sahifada takrorlanadi.',
  allText: 'Sayt — qutilar ichidagi qutilar: chetlarda header va footer, o‘rtada main, sarlavha va pastki qism ichida nav, main ichida section.',
 },
};

function snippet(code: string, part: Part | null) {
 if (!part) return code;
 const found = code.match(new RegExp(`^[ \\t]*<${part}>[\\s\\S]*?</${part}>`, 'gm')) ?? [];
 return found.map(text => {
  const indent = text.match(/^[ \t]*/)?.[0].length ?? 0;
  return text.split('\n').map(line => line.slice(Math.min(indent, line.search(/\S|$/)))).join('\n');
 }).join('\n\n') || code;
}

export function SemanticMap({block, language}: {block: Block; language: Language}) {
 const [part, setPart] = useState<Part | null>(null);
 const t = words[language];
 const code = snippet(block.code, part);
 return <div className="slide-lab semantic-map">
  <div className="lab-controls">
   <button aria-pressed={part === null} onClick={() => setPart(null)}>{t.all}</button>
   {PARTS.map(name => <button key={name} aria-pressed={part === name} onClick={() => setPart(name)}
    style={{borderColor: COLORS[name]}}>{`<${name}>`}</button>)}
  </div>
  <p className="lab-axis">{part ? t[part] : t.caption}</p>
  <figure className="semantic-figure">
   <img src={landing} alt={language === 'ru' ? 'Макет лендинга: шапка, первый экран и подвал' : 'Landing maketi: sarlavha, birinchi ekran va pastki qism'}/>
   {PARTS.flatMap(name => BOXES[name].map((box, i) => {
    const active = part === name, faded = part !== null && !active;
    return <span key={name + i} className={`semantic-box semantic-box--${name}${active ? ' is-active' : ''}${faded ? ' is-faded' : ''}`}
     style={{left: `${box.x}%`, top: `${box.y}%`, width: `${box.w}%`, height: `${box.h}%`, ['--box' as string]: COLORS[name]}}>
     <b>{`<${name}>`}</b>
    </span>;
   }))}
  </figure>
  {part === null && <p className="lab-axis">{t.allText}</p>}
  <div className="ref-code semantic-code"><div className="ref-toolbar"><span>HTML</span><CopyButton code={code} language={language}/></div><HtmlCode code={code}/></div>
 </div>;
}
