import {HtmlLessonText} from './HtmlLessonText';

// Task statements: explicit `code` / **bold** markup is kept; plain older texts get
// obvious code tokens highlighted automatically (colours, sizes, CSS properties,
// file paths, <tags>, a known list of HTML tag/attribute names).
const TAGS = 'h1 h2 h3 h4 h5 h6 ul ol li img alt src href id class div span hr br table tr th td caption thead tbody tfoot form label input button select option textarea fieldset legend name value type required placeholder min max colspan rowspan target strong em mark sub sup small header nav main section footer method action enctype start width height checked';
const words = new Set(TAGS.split(' '));
const token = /(`[^`\n]+`|\*\*[^*\n]+\*\*|<\/?[a-z][a-z0-9]*>|#[0-9a-fA-F]{3,8}\b|\b\d+(?:\.\d+)?(?:px|%|s)\b|\b[a-z]+(?:-[a-z]+)+\b|\b[\w-]+(?:\/[\w.-]+)*\.(?:html|css|svg|png|jpg|js|py)\b|\b[a-z][a-z0-9]*\b)/g;

export function autoCode(text: string) {
 return text.replace(token, part => {
  if (part.startsWith('`') || part.startsWith('**')) return part;
  if (/^[a-z][a-z0-9]*$/.test(part) && !words.has(part)) return part;
  return '`' + part + '`';
 });
}

export function TaskText({text}: {text: string}) {
 return <HtmlLessonText text={autoCode(text)}/>;
}
