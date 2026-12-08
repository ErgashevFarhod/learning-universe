import type {Block,Lesson} from './learning';
// Local vocabulary only. Never index task solutions or fetch third-party services.
const clusters=[
 ['list','lists','array','массив','массивы','список','списки','списка','списков','royxat'],['tuple','кортеж','кортежи','kortej'],
 ['dict','dictionary','словарь','словаря','словари','lugat'],['set','множество','множества','toplam'],
 ['str','string','строка','строки','строк','satr'],['int','integer','целое','целые','butun'],
 ['bool','boolean','логический','булев','mantiqiy'],['float','дробное','дробные','haqiqiy'],
 ['function','функция','функции','funksiya'],['loop','цикл','циклы','sikl'],
 ['class','класс','классы','klass'],['object','объект','объекты','obyekt'],
 ['inheritance','наследование','vorislik'],['exception','исключение','ошибка','istisno','xato'],
 ['input','ввод','ввода','kiritish'],['print','вывод','вывода','chiqarish'],
 ['sep','разделитель','разделители','ajratuvchi'],['end','окончание','перенос','yakun'],
 ['padding','внутренний','ichki'],['margin','внешний','tashqi'],['color','цвет','rang'],
 ['table','таблица','таблицы','jadval'],['form','форма','формы','forma'],['image','img','изображение','rasm'],
 ['link','ссылка','ссылки','havola'],['flex','flexbox','флекс'],['file','файл','файлы','fayl'],
];
export function normalizeSearch(text:string){return text.normalize('NFKC').toLowerCase().replace(/ё/g,'е').replace(/['’‘ʻʼ`]/g,'');}
function terms(text:string):string[]{return normalizeSearch(text).match(/[\p{L}\p{N}_]+/gu)||[];}
function contains(field:string,word:string){return word.length<=3?terms(field).some(t=>t===word||(word.length>=2&&!/^\d+$/.test(word)&&t.startsWith(word))):field.includes(word);}
function variants(word:string){return clusters.find(c=>c.includes(word))||[word];}
const groupAliases:Record<string,string>={basics:'основы asos basics',numbers:'числа son numbers',branches:'условия shart conditions',loops:'цикл sikl loop',strings:'str строка satr string',lists:'list список royxat tuple кортеж kortej',functions:'function функция funksiya',dicts:'dict словарь lugat',sets:'set множество toplam',modules:'import модуль modul',errors:'exception ошибка xato istisno',files:'file файл fayl json',text:'текст matn text',links:'ссылка havola link',media:'изображение rasm image',table:'таблица jadval table',form:'форма forma form',box:'блочная модель blok box',responsive:'адаптивность moslashuv responsive',inheritance:'наследование vorislik inheritance'};
export function referenceScore(block:Block,query:string,related?:Lesson['related']){
 const q=normalizeSearch(query).trim();if(!q)return 1;
 const title=normalizeSearch(block.text.split('\n')[0]);
 const code=normalizeSearch([block.code,block.config?.css,block.config?.stdin,...(block.config?.files||[]).map(f=>f.name+' '+f.code)].join(' '));
 const body=normalizeSearch([block.text,block.hint,block.config?.output,...(related||[]).filter(r=>r.slug===block.config?.lesson_slug||r.topics?.[block.key]).map(r=>r.title)].join(' '));
 const category=groupAliases[block.key.split('-')[0]]||'';
 const all=normalizeSearch([title,code,body,category].join(' '));const words=terms(q);
 if(!words.length)return all.replace(/\s/g,'').includes(q.replace(/\s/g,''))?5:0;
 let score=0;
 for(const word of words){const candidates=variants(word);if(!candidates.some(v=>contains(all,v)))return 0;
  score+=contains(title,word)?12:contains(code,word)?7:contains(body,word)?4:1;
 }
 if(title===q)score+=30;else if(title.includes(q))score+=15;
 return score;
}
