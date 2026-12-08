const demoImage = 'data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="220" height="140" viewBox="0 0 220 140"><rect width="220" height="140" rx="16" fill="#38272b"/><circle cx="110" cy="70" r="37" fill="#fa8550"/><ellipse cx="110" cy="70" rx="87" ry="27" fill="none" stroke="#ffd0a9" stroke-width="3" transform="rotate(-22 110 70)"/></svg>');
/** Only HTML examples, never scripts, same-origin privileges or external resources. */
export function previewDocument(code:string,css="",bulma=false):string {
 const stylesheet = bulma ? new URL(import.meta.env.BASE_URL + 'vendor/bulma-1.0.4.min.css',location.origin).href : '';
 const baseline = bulma
  ? 'body{padding:12px;overflow-wrap:anywhere}img{max-width:100%;height:auto}'
  : 'body{margin:8px;color:#000;background:white;font:16px "Times New Roman",serif;overflow-wrap:anywhere}img{max-width:100%;height:auto}input,select,textarea,button{max-width:100%;box-sizing:border-box}table{max-width:100%}a{color:#174b9b}:where(a:not([href])){text-decoration:underline;cursor:not-allowed}button{cursor:pointer}';
 const doc = new DOMParser().parseFromString(code, 'text/html');
 // Rules written in <style> (CSS 01, way 2) apply to the preview like in a real page.
 css = [...Array.from(doc.querySelectorAll('style')).map(s=>s.textContent||''), css].filter(Boolean).join('\n');
 const tags = new Set('header main footer nav section article strong em b i u s mark sub sup small code pre fieldset legend h1 h2 h3 h4 h5 h6 p br hr div span ul ol li a img table caption thead tbody tfoot tr th td form label input textarea select option button'.split(' '));
 const attrs = new Set('id class style lang title for name type value placeholder required readonly disabled checked selected multiple min max step rows cols width height alt colspan rowspan scope start accept border'.split(' '));
 if (bulma) {
  tags.add('figure');
  for (const attr of ['aria-label','aria-describedby','aria-invalid','aria-controls','aria-expanded']) attrs.add(attr);
 }
 for (const el of Array.from(doc.body.querySelectorAll('*'))) {
  if (!tags.has(el.localName)) {el.remove(); continue;}
  for (const attr of Array.from(el.attributes)) {
   if (attr.name==='href' && el.localName==='a' && /^#[a-zA-Z][\w-]*$/.test(attr.value)) {
    // A bare fragment in srcdoc resolves against the outer page.
    el.setAttribute('href', `about:srcdoc${attr.value}`);
    continue;
   }
   if (attr.name==='src' && el.localName==='img' && ['images/course.svg','../images/course.svg'].includes(attr.value)) {
    el.setAttribute('src', demoImage);
    continue;
   }
   if (!attrs.has(attr.name)) el.removeAttribute(attr.name);
  }
 }
 return `<!doctype html><html lang="en"${bulma?' data-theme="light"':''}><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'${stylesheet?' '+stylesheet:''}; form-action 'none'; base-uri 'none'"><meta name="viewport" content="width=device-width, initial-scale=1">${stylesheet?`<link rel="stylesheet" href="${stylesheet}">`:''}<style>${baseline}</style><style>${css.replace(/url\(\s*(["']?)(?:\.\.\/|\.\/)?images\/course\.svg\1\s*\)/g,`url("${demoImage}")`).replace(/</g,"\\3c ")}</style></head><body>${doc.body.innerHTML}</body></html>`;
}
export function HtmlCode({code,added}:{code:string;added?:number[]}) {
 return <pre><code>{code.split('\n').map((line,i)=><span className={added?.includes(i+1)?'ref-code-line is-added':'ref-code-line'} key={i}><span aria-hidden="true" className="ref-line-number">{i+1}</span><span>{line.split(/(<[^>]*>)/g).map((part,j)=><span key={j} className={part.startsWith('<')?'ref-token':undefined}>{part}</span>)}</span></span>)}</code></pre>;
}
