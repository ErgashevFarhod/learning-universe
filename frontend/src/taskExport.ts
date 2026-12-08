/** Teacher export of Python/OOP/HTML/CSS tasks: a .docx file and rich text for Google Docs (owner, 2026-11-25).
 * Layout follows the owner's Google Docs: «4.1. Title», «УСЛОВИЕ ЗАДАЧИ», text with `code`,
 * grey code blocks (source, «Проверьте себя», input/output examples) with simple Python colours. No solutions. */
import type {Block,Lesson} from './learning';
import type {Language} from './worlds';
import {displayTitle} from './displayTitle';

export type Part = {text:string;code?:boolean;bold?:boolean};
export type Piece =
 | {kind:'title';text:string}
 | {kind:'label';text:string}
 | {kind:'text';parts:Part[]}
 | {kind:'hint';parts:Part[]}
 | {kind:'code';caption:string;code:string;python:boolean}
 | {kind:'image';caption:string;key:string};
/** Sample pictures of HTML/CSS tasks, rendered in the browser (key → PNG). */
export type Picture = {png:Uint8Array;width:number;height:number};
export type Pictures = Map<string,Picture>;
type Token = {text:string;color?:string};

const COLORS = {keyword:'8E24AA',builtin:'1A5FD0',string:'188038',comment:'A0216B',number:'B45309',title:'3E9C7B',label:'7A8288',text:'202124',caption:'5F6368',box:'F1F3F4'};
const LABELS = {
 ru:{condition:'Условие задачи',source:'Исходный код',check:'Проверьте себя:',output:'Пример вывода',input:'Пример входных данных',hint:'Подсказка: ',tasks:'задачи',homework:'домашнее-задание',sample:'Образец (так должно получиться)',html:'Исходный HTML (дан, не меняйте)',css:'Начальный CSS',tags:'Помощь: понадобятся теги: ',properties:'Помощь: понадобятся свойства: '},
 uz:{condition:'Masala sharti',source:'Boshlang‘ich kod',check:'O‘zingizni tekshiring:',output:'Chiqish namunasi',input:'Kirish namunasi',hint:'Yordam: ',tasks:'masalalar',homework:'uy-vazifasi',sample:'Namuna (shunday chiqishi kerak)',html:'Berilgan HTML (o‘zgartirmang)',css:'Boshlang‘ich CSS',tags:'Yordam: kerakli teglar: ',properties:'Yordam: kerakli xususiyatlar: '},
};

/** `code` and **bold** inside a task paragraph. */
export function inline(text:string):Part[] {
 return text.split(/(`[^`]+`|\*\*[^*]+\*\*)/g).filter(Boolean).map(part=>
  part.startsWith('`')?{text:part.slice(1,-1),code:true}:part.startsWith('**')?{text:part.slice(2,-2),bold:true}:{text:part});
}

/** Very small Python highlighter: enough for task snippets. */
export function pythonTokens(line:string):Token[] {
 const pattern = /(#.*$)|("(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')|\b(def|class|return|if|elif|else|for|while|in|not|and|or|import|from|as|try|except|finally|with|pass|break|continue|lambda|None|True|False|self|super)\b|\b(print|input|len|range|int|str|float|list|dict|set|tuple|sum|min|max|sorted|round|open|isinstance|enumerate|zip|abs)\b|\b(\d+(?:\.\d+)?)\b/g;
 const out:Token[] = [];let last = 0;
 for (const m of line.matchAll(pattern)) {
  if (m.index! > last) out.push({text:line.slice(last,m.index)});
  const color = m[1]?COLORS.comment:m[2]?COLORS.string:m[3]?COLORS.keyword:m[4]?COLORS.builtin:COLORS.number;
  out.push({text:m[0],color});last = m.index!+m[0].length;
 }
 if (last < line.length) out.push({text:line.slice(last)});
 return out;
}

function lessonNumber(lesson:Lesson):string {
 const match = displayTitle(lesson.subject,lesson.title).match(/^(\d+)/);
 return match?String(Number(match[1])):'';
}

/** Turn the homework page data into a flat list of pieces (same order as on the site). */
export function taskPieces(lesson:Lesson,language:Language,pictures?:Pictures):Piece[] {
 const l = LABELS[language],number = lessonNumber(lesson),pieces:Piece[] = [];
 const find = (key:string)=>lesson.blocks.find((b:Block)=>b.key===key);
 if (isWeb(lesson)) {
  // HTML/CSS: title, numbered steps, tags; the sample picture; for CSS the given HTML. target.code of HTML tasks is the answer.
  const css = lesson.subject==='css';
  lesson.blocks.filter(b=>/^task-\d{2}-target$/.test(b.key)).forEach((target,i)=>{
   const key = target.key.replace(/-target$/,''),instruction = find(key+'-instructions');
   pieces.push({kind:'title',text:`${number?number+'.':''}${i+1}. ${target.text}`});
   pieces.push({kind:'label',text:l.condition.toUpperCase()});
   (instruction?.text||'').split('\n').filter(Boolean).forEach((step,n)=>pieces.push({kind:'text',parts:[{text:`${n+1}. `},...inline(step)]}));
   if (instruction?.hint) pieces.push({kind:'hint',parts:[{text:css?l.properties:l.tags,bold:true},...instruction.hint.split(/\s+/).filter(Boolean).flatMap((tag,n)=>[...(n?[{text:' '}]:[]),{text:tag,code:true}])]});
   if (pictures?.has(key)) pieces.push({kind:'image',caption:l.sample,key});
   if (css) {
    pieces.push({kind:'code',caption:l.html,code:target.code,python:false});
    const start = String(target.config.starter_css||'');
    if (start.trim()) pieces.push({kind:'code',caption:l.css,code:start,python:false});
   }
  });
  return pieces;
 }
 lesson.blocks.filter(b=>b.key.endsWith('-instructions')).forEach((instruction,i)=>{
  const key = instruction.key.replace(/-instructions$/,''),[title,...paragraphs] = instruction.text.split('\n\n');
  pieces.push({kind:'title',text:`${number?number+'.':''}${i+1}. ${title}`});
  pieces.push({kind:'label',text:l.condition.toUpperCase()});
  for (const p of paragraphs) pieces.push({kind:'text',parts:inline(p)});
  const source = find(key+'-source'),check = find(key+'-check');
  if (source) pieces.push({kind:'code',caption:source.text||l.source,code:source.code,python:true});
  if (instruction.hint) pieces.push({kind:'hint',parts:/^\S+:/.test(instruction.hint)?inline(instruction.hint):[{text:l.hint,bold:true},...inline(instruction.hint)]});
  if (check) pieces.push({kind:'code',caption:check.text||l.check,code:check.code,python:true});
  if (instruction.config.stdin!==undefined) pieces.push({kind:'code',caption:l.input,code:instruction.config.stdin.replace(/\n$/,''),python:false});
  if (instruction.config.output!==undefined) pieces.push({kind:'code',caption:l.output,code:instruction.config.output.replace(/\n$/,''),python:false});
 });
 return pieces;
}

export const isWeb = (lesson:Lesson)=>lesson.subject==='html'||lesson.subject==='css';
export function exportFileName(lesson:Lesson,language:Language):string {
 const subject = isWeb(lesson)?lesson.subject.toUpperCase():lesson.subject==='oop'?'OOP':'Python',number = lessonNumber(lesson).padStart(2,'0');
 return `${subject}-${number}-${lesson.slug.includes('homework')?LABELS[language].homework:LABELS[language].tasks}.docx`;
}

/* ---------- sample pictures (HTML/CSS) ---------- */
const SHOT_WIDTH = 640;
/** Draw the sample page into a PNG: hidden iframe for the height, then the same DOM in an SVG foreignObject on a canvas. */
async function picture(html:string,css:string):Promise<Picture|null> {
 const frame = document.createElement('iframe');
 frame.setAttribute('sandbox','allow-same-origin');
 frame.style.cssText = `position:fixed;left:-10000px;top:0;width:${SHOT_WIDTH}px;height:1px;border:0;visibility:hidden`;
 const {previewDocument} = await import('./HtmlPreview');
 const loaded = new Promise<void>(done=>{frame.onload = ()=>done();});
 frame.srcdoc = previewDocument(html,css);
 document.body.appendChild(frame);
 try {
  await loaded;
  const doc = frame.contentDocument;if (!doc) return null;
  doc.querySelectorAll('meta').forEach(m=>m.remove());
  const height = Math.min(Math.max(doc.documentElement.scrollHeight,40),1600);
  // A real browser paints the body background over the whole window; inside foreignObject it does not,
  // so move it to <html>, stretch <html> to the picture height and keep child margins inside.
  const root = doc.documentElement,rootStyle = getComputedStyle(root),bodyStyle = getComputedStyle(doc.body);
  if (rootStyle.backgroundColor==='rgba(0, 0, 0, 0)'&&rootStyle.backgroundImage==='none') {
   root.style.background = bodyStyle.background;doc.body.style.background = 'transparent';
  }
  root.style.minHeight = `${height}px`;root.style.display = 'flow-root';
  const markup = new XMLSerializer().serializeToString(doc.documentElement);
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${SHOT_WIDTH}" height="${height}"><foreignObject width="100%" height="100%">${markup}</foreignObject></svg>`;
  const image = new Image();
  await new Promise<void>((done,fail)=>{image.onload = ()=>done();image.onerror = ()=>fail(new Error('image'));image.src = 'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);});
  // Browser-window frame (grey bar with three dots + border) so the white sample stands out on the white page.
  const scale = 2,edge = 2,bar = 26,width = SHOT_WIDTH+edge*2,full = height+bar+edge*2,canvas = document.createElement('canvas');
  canvas.width = width*scale;canvas.height = full*scale;
  const ctx = canvas.getContext('2d');if (!ctx) return null;
  ctx.scale(scale,scale);
  ctx.fillStyle = '#9AA0A6';ctx.fillRect(0,0,width,full);
  ctx.fillStyle = '#E8EAED';ctx.fillRect(edge,edge,SHOT_WIDTH,bar);
  ['#FF5F57','#FEBC2E','#28C840'].forEach((color,i)=>{ctx.fillStyle = color;ctx.beginPath();ctx.arc(edge+16+i*18,edge+bar/2,5,0,Math.PI*2);ctx.fill();});
  ctx.fillStyle = '#fff';ctx.fillRect(edge,edge+bar,SHOT_WIDTH,height);
  ctx.drawImage(image,edge,edge+bar);
  const blob = await new Promise<Blob|null>(done=>canvas.toBlob(done,'image/png'));
  return blob?{png:new Uint8Array(await blob.arrayBuffer()),width,height:full}:null;
 } catch {return null;} finally {frame.remove();}
}
export async function lessonPictures(lesson:Lesson):Promise<Pictures> {
 const pictures:Pictures = new Map();
 if (!isWeb(lesson)) return pictures;
 for (const target of lesson.blocks.filter(b=>/^task-\d{2}-target$/.test(b.key))) {
  const shot = await picture(target.code,String(target.config.css||''));
  if (shot) pictures.set(target.key.replace(/-target$/,''),shot);
 }
 return pictures;
}
const base64 = (bytes:Uint8Array)=>{let s = '';for (let i = 0;i<bytes.length;i += 0x8000) s += String.fromCharCode(...bytes.subarray(i,i+0x8000));return btoa(s);};

/* ---------- rich text (clipboard → Google Docs) ---------- */
const esc = (s:string)=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
const MONO = "'Roboto Mono',Consolas,'Courier New',monospace";
function htmlParts(parts:Part[]):string {
 return parts.map(p=>p.code?`<span style="font-family:${MONO};background:#${COLORS.box}">${esc(p.text)}</span>`:p.bold?`<b>${esc(p.text)}</b>`:esc(p.text)).join('');
}
export function piecesToHtml(lesson:Lesson,pieces:Piece[],pictures?:Pictures):string {
 const body = pieces.map(p=>{
  if (p.kind==='image') {
   const shot = pictures?.get(p.key);if (!shot) return '';
   const w = Math.round(shot.width*0.75),h = Math.round(shot.height*0.75);
   return `<p style="color:#${COLORS.label};font-family:Arial,sans-serif;font-weight:bold;font-size:13pt;margin:10pt 0 4pt">${esc(p.caption)}</p><p><img src="data:image/png;base64,${base64(shot.png)}" width="${w}" height="${h}" alt="${esc(p.caption)}"></p>`;
  }
  if (p.kind==='title') return `<h2 style="color:#${COLORS.title};font-family:Arial,sans-serif;font-size:20pt;margin:18pt 0 6pt">${esc(p.text)}</h2>`;
  if (p.kind==='label') return `<p style="color:#${COLORS.label};font-family:Arial,sans-serif;font-weight:bold;font-size:13pt;margin:10pt 0 4pt">${esc(p.text)}</p>`;
  if (p.kind==='text') return `<p style="font-family:Arial,sans-serif;font-size:12pt;color:#${COLORS.text};margin:0 0 8pt">${htmlParts(p.parts)}</p>`;
  if (p.kind==='hint') return `<p style="font-family:Arial,sans-serif;font-size:11pt;color:#${COLORS.caption};margin:0 0 8pt"><i>${htmlParts(p.parts)}</i></p>`;
  const lines = p.code.split('\n').map(line=>p.python?pythonTokens(line).map(t=>t.color?`<span style="color:#${t.color}">${esc(t.text)}</span>`:esc(t.text)).join(''):esc(line));
  return `<p style="color:#${COLORS.label};font-family:Arial,sans-serif;font-weight:bold;font-size:13pt;margin:10pt 0 4pt">${esc(p.caption)}</p>`+
   `<table style="border-collapse:collapse;width:100%"><tr><td style="background:#${COLORS.box};padding:8pt 12pt;font-family:${MONO};font-size:11pt;color:#${COLORS.text}">${lines.map(l=>l||'&nbsp;').join('<br>')}</td></tr></table>`;
 }).join('');
 return `<meta charset="utf-8"><h1 style="font-family:Arial,sans-serif">${esc(displayTitle(lesson.subject,lesson.title))}</h1>${body}`;
}
export function piecesToText(lesson:Lesson,pieces:Piece[]):string {
 return [displayTitle(lesson.subject,lesson.title),...pieces.map(p=>p.kind==='image'?p.caption:p.kind==='code'?`${p.caption}\n${p.code}`:p.kind==='title'||p.kind==='label'?p.text:p.parts.map(x=>x.text).join(''))].join('\n\n');
}

/* ---------- .docx (WordprocessingML in a stored zip) ---------- */
const xml = (s:string)=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
function run(text:string,{color=COLORS.text,size=24,bold=false,italic=false,mono=false,shade=''}:{color?:string;size?:number;bold?:boolean;italic?:boolean;mono?:boolean;shade?:string}={}):string {
 const font = mono?'<w:rFonts w:ascii="Courier New" w:hAnsi="Courier New" w:cs="Courier New"/>':'<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/>';
 return `<w:r><w:rPr>${font}${bold?'<w:b/>':''}${italic?'<w:i/>':''}<w:color w:val="${color}"/><w:sz w:val="${size}"/>${shade?`<w:shd w:val="clear" w:color="auto" w:fill="${shade}"/>`:''}</w:rPr><w:t xml:space="preserve">${xml(text)}</w:t></w:r>`;
}
const para = (runs:string,{before=0,after=160,shade='',keep=false}:{before?:number;after?:number;shade?:string;keep?:boolean}={})=>
 `<w:p><w:pPr>${keep?'<w:keepNext/>':''}<w:spacing w:before="${before}" w:after="${after}" w:line="276" w:lineRule="auto"/>${shade?`<w:shd w:val="clear" w:color="auto" w:fill="${shade}"/><w:ind w:left="200" w:right="200"/>`:''}</w:pPr>${runs}</w:p>`;
function docxParts(parts:Part[],base:{color?:string;size?:number;italic?:boolean}={}):string {
 return parts.map(p=>run(p.text,{...base,bold:p.bold,mono:p.code,shade:p.code?COLORS.box:''})).join('');
}
/** Inline picture; rId is the relationship id in document.xml.rels. */
function drawing(rId:string,id:number,shot:Picture):string {
 const cx = Math.min(shot.width*9525,6000000),cy = Math.round(cx*shot.height/shot.width);
 return `<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="${cx}" cy="${cy}"/><wp:docPr id="${id}" name="sample${id}"/><a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:nvPicPr><pic:cNvPr id="${id}" name="sample${id}.png"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="${rId}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="${cx}" cy="${cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:ln w="9525"><a:solidFill><a:srgbClr val="DADCE0"/></a:solidFill></a:ln></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>`;
}
export function piecesToDocument(lesson:Lesson,pieces:Piece[],pictures?:Pictures):string {
 const body = [para(run(displayTitle(lesson.subject,lesson.title),{size:36,bold:true}),{after:240})];
 const keys = [...(pictures?.keys()||[])];
 for (const p of pieces) {
  if (p.kind==='image') {
   const shot = pictures?.get(p.key);if (!shot) continue;
   const n = keys.indexOf(p.key)+1;
   body.push(para(run(p.caption,{color:COLORS.label,size:26,bold:true}),{before:120,after:80,keep:true}));
   body.push(para(drawing(`rIdImg${n}`,n,shot),{after:160}));
  }
  else if (p.kind==='title') body.push(para(run(p.text,{color:COLORS.title,size:36,bold:true}),{before:360,after:160,keep:true}));
  else if (p.kind==='label') body.push(para(run(p.text,{color:COLORS.label,size:26,bold:true}),{before:120,after:80,keep:true}));
  else if (p.kind==='text') body.push(para(docxParts(p.parts)));
  else if (p.kind==='hint') body.push(para(docxParts(p.parts,{color:COLORS.caption,size:22,italic:true})));
  else {
   body.push(para(run(p.caption,{color:COLORS.label,size:26,bold:true}),{before:120,after:80,keep:true}));
   const lines = p.code.split('\n');
   // A one-cell table with a grey fill: every viewer (Word, Google Docs, Pages, Quick Look) shows the box.
   const rows = lines.map((line,i)=>para((p.python?pythonTokens(line):[{text:line}]).map(t=>run(t.text,{mono:true,size:22,color:(t as Token).color||COLORS.text})).join('')||run('',{mono:true,size:22}),{after:0,keep:i<lines.length-1})).join('');
   const edge = `w:val="single" w:sz="4" w:space="0" w:color="${COLORS.box}"`;
   body.push(`<w:tbl><w:tblPr><w:tblW w:w="9638" w:type="dxa"/><w:tblLayout w:type="fixed"/><w:tblBorders><w:top ${edge}/><w:left ${edge}/><w:bottom ${edge}/><w:right ${edge}/></w:tblBorders><w:tblCellMar><w:top w:w="160" w:type="dxa"/><w:left w:w="240" w:type="dxa"/><w:bottom w:w="160" w:type="dxa"/><w:right w:w="240" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid><w:gridCol w:w="9638"/></w:tblGrid><w:tr><w:trPr><w:cantSplit/></w:trPr><w:tc><w:tcPr><w:tcW w:w="9638" w:type="dxa"/><w:shd w:val="clear" w:color="auto" w:fill="${COLORS.box}"/></w:tcPr>${rows}</w:tc></w:tr></w:tbl>`);
   body.push(para('',{after:120}));
  }
 }
 return `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"><w:body>${body.join('')}<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="708" w:footer="708" w:gutter="0"/></w:sectPr></w:body></w:document>`;
}

const CRC_TABLE = Array.from({length:256},(_,n)=>{let c = n;for (let k = 0;k<8;k++) c = c&1?0xEDB88320^(c>>>1):c>>>1;return c>>>0;});
function crc32(data:Uint8Array):number {let c = 0xFFFFFFFF;for (const b of data) c = CRC_TABLE[(c^b)&0xFF]^(c>>>8);return (c^0xFFFFFFFF)>>>0;}
/** Minimal zip writer (no compression) — enough for a .docx. */
export function zip(files:[string,string|Uint8Array][]):Uint8Array {
 const enc = new TextEncoder(),chunks:Uint8Array[] = [],central:Uint8Array[] = [];let offset = 0;
 for (const [name,content] of files) {
  const nameBytes = enc.encode(name),data = typeof content==='string'?enc.encode(content):content,crc = crc32(data);
  const local = new DataView(new ArrayBuffer(30));
  local.setUint32(0,0x04034b50,true);local.setUint16(4,20,true);local.setUint16(6,0x0800,true);local.setUint16(8,0,true);
  local.setUint32(14,crc,true);local.setUint32(18,data.length,true);local.setUint32(22,data.length,true);local.setUint16(26,nameBytes.length,true);
  chunks.push(new Uint8Array(local.buffer),nameBytes,data);
  const dir = new DataView(new ArrayBuffer(46));
  dir.setUint32(0,0x02014b50,true);dir.setUint16(4,20,true);dir.setUint16(6,20,true);dir.setUint16(8,0x0800,true);
  dir.setUint32(16,crc,true);dir.setUint32(20,data.length,true);dir.setUint32(24,data.length,true);dir.setUint16(28,nameBytes.length,true);dir.setUint32(42,offset,true);
  central.push(new Uint8Array(dir.buffer),nameBytes);
  offset += 30+nameBytes.length+data.length;
 }
 const size = central.reduce((n,c)=>n+c.length,0),end = new DataView(new ArrayBuffer(22));
 end.setUint32(0,0x06054b50,true);end.setUint16(8,files.length,true);end.setUint16(10,files.length,true);end.setUint32(12,size,true);end.setUint32(16,offset,true);
 const all = [...chunks,...central,new Uint8Array(end.buffer)],out = new Uint8Array(all.reduce((n,c)=>n+c.length,0));
 let at = 0;for (const c of all) {out.set(c,at);at += c.length;}
 return out;
}
export function buildDocx(lesson:Lesson,language:Language,pictures:Pictures = new Map()):Uint8Array {
 const shots = [...pictures.values()];
 const rels = shots.map((_,i)=>`<Relationship Id="rIdImg${i+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/sample${i+1}.png"/>`).join('');
 return zip([
  ['[Content_Types].xml','<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>'],
  ['_rels/.rels','<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>'],
  ['word/document.xml',piecesToDocument(lesson,taskPieces(lesson,language,pictures),pictures)],
  ['word/_rels/document.xml.rels',`<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">${rels}</Relationships>`],
  ...shots.map((shot,i):[string,Uint8Array]=>[`word/media/sample${i+1}.png`,shot.png]),
 ]);
}

export async function downloadDocx(lesson:Lesson,language:Language):Promise<void> {
 const blob = new Blob([buildDocx(lesson,language,await lessonPictures(lesson)) as BlobPart],{type:'application/vnd.openxmlformats-officedocument.wordprocessingml.document'});
 const url = URL.createObjectURL(blob),a = document.createElement('a');
 a.href = url;a.download = exportFileName(lesson,language);document.body.appendChild(a);a.click();a.remove();
 setTimeout(()=>URL.revokeObjectURL(url),1000);
}

export async function copyRich(lesson:Lesson,language:Language):Promise<void> {
 const ready = lessonPictures(lesson).then(pictures=>{const pieces = taskPieces(lesson,language,pictures);return {html:piecesToHtml(lesson,pieces,pictures),text:piecesToText(lesson,pieces)};});
 if (navigator.clipboard&&typeof ClipboardItem!=='undefined') {
  // The item is created inside the click; the pictures finish later (keeps the user gesture valid).
  await navigator.clipboard.write([new ClipboardItem({'text/html':ready.then(r=>new Blob([r.html],{type:'text/html'})),'text/plain':ready.then(r=>new Blob([r.text],{type:'text/plain'}))})]);
  return;
 }
 const {html} = await ready;
 const box = document.createElement('div');box.contentEditable = 'true';box.innerHTML = html;box.style.position = 'fixed';box.style.left = '-9999px';
 document.body.appendChild(box);const range = document.createRange();range.selectNodeContents(box);
 const selection = getSelection();selection?.removeAllRanges();selection?.addRange(range);document.execCommand('copy');selection?.removeAllRanges();box.remove();
}
