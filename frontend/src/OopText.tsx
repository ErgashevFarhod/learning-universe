import {Fragment} from 'react';

// Plain text stays plain React text; only known terms/expressions receive inline markup.
const russianTerms=[
 ...['класс','объект','атрибут','метод'].flatMap(root=>['','а','у','ом','е','ы','ов','ам','ами','ах'].map(end=>root+end)),
 ...['','а','у','ом','е','ы','ов','ам','ами','ах'].map(end=>'экземпляр'+end),
 'абстракция','абстракции','инкапсуляция','инкапсуляции','наследование','наследования','полиморфизм','полиморфизма'
];
const uzbekTerms=['klass','obyekt','nusxa','atribut','metod','abstraksiya','inkapsulyatsiya','vorislik','polimorfizm'].flatMap(root=>['','lar','ning','ni','ga','da','dan','larning','larni','larga','larda','lardan','i','ining','ini','iga','ida','idan','lari','larining','larini','lariga','larida','laridan','si','sining','sini','siga','sida','sidan'].map(end=>root+end));
const vocabulary=[...new Set([...russianTerms,...uzbekTerms])].join('|');
const keywords=new Set(vocabulary.split('|'));
const vocabularyVariants=vocabulary.split('|').flatMap(term=>[term,term[0].toUpperCase()+term.slice(1)]).join('|');
const tokenPattern=new RegExp(`([A-Za-z_]\\w*(?:\\.[A-Za-z_]\\w*)*\\([^()\\n]*\\)|[A-Za-z_]\\w*(?:\\.[A-Za-z_]\\w*)+|\\b(?:__init__|__new__|__str__|__int__|_init_|self|pass|return|class|True|False|None|rex|sharik|friend|name|age|price|grades|battery|brand|model|title|author|pages|text|numbers)\\b|\\b[A-Za-z]\\w*_\\w+\\b|\\b(?:Product|Student|Dog|Phone|Book|CartItem|Cart|Order|PhysicalProduct|DigitalProduct|PickupProduct|KeyError|TypeError|AttributeError|ValueError|IndexError|Python|CamelCase|snake_case|str|list|int|dict)\\b|(?<![\\p{L}\\p{N}_])(?:${vocabularyVariants})(?![\\p{L}\\p{N}_]))`,'gu');
export function OopInlineText({text}:{text:string}){
 // Explicit **bold** / `code` markup (2026-11 additions) first; plain text keeps automatic term highlighting.
 if(/\*\*[^*\n]+\*\*|`[^`\n]+`/.test(text))return <>{text.split(/(\*\*[^*\n]+\*\*|`[^`\n]+`)/).map((part,i)=>i%2===0?<AutoTerms key={i} text={part}/>:part.startsWith('**')?<strong key={i} className="oop-keyword">{part.slice(2,-2)}</strong>:<code key={i} className="oop-inline-code">{part.slice(1,-1)}</code>)}</>;
 return <AutoTerms text={text}/>;
}
function AutoTerms({text}:{text:string}){
 const parts=text.split(tokenPattern);
 return <>{parts.map((part,i)=>i%2?<Fragment key={i}>{!keywords.has(part.toLowerCase())?<code className="oop-inline-code">{part}</code>:<strong className="oop-keyword">{part}</strong>}</Fragment>:<Fragment key={i}>{part}</Fragment>)}</>;
}
export function LessonParagraph({text,oop=false}:{text:string;oop?:boolean}){
 const callout=oop&&(/^\d+\.\s/.test(text)||/^(?:Класс|Объект|Экземпляр|Атрибут|Атрибуты|Метод|Методы|self|__init__|__new__|Абстракция|Инкапсуляция|Наследование|Полиморфизм|Klass|Obyekt|Nusxa|Atribut|Atributlar|Metod|Metodlar|Abstraksiya|Inkapsulyatsiya|Vorislik|Polimorfizm)(?:\s*\([^()\n]*\))?\s*[:—–-]/iu.test(text));
 return <p className={`lesson-paragraph${callout?' oop-key-point':''}`}>{oop?<OopInlineText text={text}/>:text}</p>;
}
