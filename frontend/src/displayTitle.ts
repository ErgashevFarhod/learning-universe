/** Display-only numbering. Stored slugs and curriculum positions remain stable. */
export function displayTitle(subject:string,title:string){
 const match=title.match(/^(\d+)(?=\s|[·.-])/);if(!match)return title;
 const original=Number(match[1]),offset=subject==='oop'&&original>=41&&original<=45?40:subject==='css'&&original>=7&&original<=16?6:subject==='bulma'&&original>=17&&original<=18?16:0;
 const number=String(original-offset).padStart(2,'0');
 const body=title.slice(match[1].length).replace(/^(?:-dars|\s*урок)?\s*[·—–.-]\s*/i,'');
 return `${number} · ${body}`;
}
