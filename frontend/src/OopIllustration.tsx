import {useState} from 'react';
import {Phone,Layers,ShieldCheck,Shapes,ArrowDown,Home,UserRound} from 'lucide-react';
import type {Language} from './worlds';
const text={
 ru:{blueprint:'Один класс — общий чертёж',objects:'Несколько объектов — свои значения',choose:'Выберите объект: self указывает именно на него.',class:'КЛАСС',object:'ОБЪЕКТ',principles:['Абстракция','Инкапсуляция','Наследование','Полиморфизм'],descriptions:['Видим нужное действие: позвонить. Детали связи остаются внутри.','Данные и действия рядом: заряд + зарядить().','Общее в базовом классе, особенности — в новом.','Одно действие, разные реализации у объектов.'],fields:'данные',actions:'действия'},
 uz:{blueprint:'Bitta klass — umumiy chizma',objects:'Bir nechta obyekt — alohida qiymatlar',choose:'Obyektni tanlang: self aynan unga ishora qiladi.',class:'KLASS',object:'OBYEKT',principles:['Abstraksiya','Inkapsulyatsiya','Vorislik','Polimorfizm'],descriptions:['Kerakli amal ko‘rinadi: qo‘ng‘iroq qilish. Aloqa tafsiloti ichkarida.','Ma’lumot va amal yonma-yon: zaryad + zaryadlash().','Umumiy qism asosiy klassda, o‘ziga xoslik yangisida.','Bir amal, obyektlarda turli bajarilish.'],fields:'ma’lumot',actions:'amallar'}
};
function PrincipleDemo({index,language}:{index:number;language:Language}){
 const uz=language==='uz';
 const content=[
  [uz?'Siz: call()':'Вы: call()',uz?'Tushunarli interfeys':'Понятное действие',uz?'Ichkarida: signal → tarmoq → aloqa':'Внутри: сигнал → сеть → связь'],
  [uz?'Phone obyekti':'Объект Phone','battery = 45','charge() → battery = 100'],
  ['Device',uz?'Phone: umumiy imkoniyatlar':'Phone: общие возможности',uz?'Smartphone: umumiy + yangi':'Smartphone: общее + новое'],
  [uz?'Bir xil chaqiruv: sound()':'Один вызов: sound()','Dog → Woof!','Cat → Meow!']
 ][index];
 return <div className="oop-principle-demo" aria-live="polite">{content.map((part,i)=><div key={i}>{i>0&&<ArrowDown size={20}/>}<span>{part}</span></div>)}</div>;
}
export function OopIllustration({variant,language}:{variant:'objects'|'blueprint'|'self'|'principles';language:Language}){
 const [selected,setSelected]=useState(0),t=text[language];
 if(variant==='principles'){
  const icons=[Shapes,ShieldCheck,Layers,Phone];
  return <><div className="oop-principles">{icons.map((Icon,i)=><section key={i}><button className="oop-principle-select" aria-pressed={selected===i} onClick={()=>setSelected(i)}><span className="oop-principle-number">0{i+1}</span><Icon size={30} strokeWidth={1.4}/><h4>{t.principles[i]}</h4><p>{t.descriptions[i]}</p></button></section>)}</div><PrincipleDemo index={selected} language={language}/></>;
 }
 const self=variant==='self',house=variant==='blueprint',names=self?['rex','spot']:house?['Karimov','Yusupov']:['phone_1','phone_2'];
 const Icon=self?UserRound:house?Home:Phone;
 return <div className="oop-diagram">
  <div className="oop-blueprint"><small>{t.class}</small><strong>{self?'Dog':house?'House':'Phone'}</strong><div><span>{t.fields}: {self?'name, age':house?'owner, color':'brand, battery'}</span>{!self&&<span>{t.actions}: {house?'open_door()':'call(), charge()'}</span>}</div></div>
  <div className="oop-connector"><ArrowDown size={26}/><span>{self?t.choose:t.blueprint}</span></div>
  <div className="oop-instance-grid">{names.map((name,i)=><button key={name} className={`oop-instance ${selected===i?'is-active':''}`} aria-pressed={selected===i} onClick={()=>setSelected(i)}>
   <Icon size={42} strokeWidth={1.3}/><small>{t.object}</small><strong>{name}</strong><code>{self?`name = "${i?'Spot':'Rex'}"`:house?`color = "${i?'white':'blue'}"`:`brand = "${i?'Apple':'Samsung'}"`}</code><code>{self?`age = ${i?5:3}`:house?`owner = "${name}"`:`battery = ${i?45:100}`}</code>
   {!self&&!house&&<span className="oop-battery"><span style={{width:`${i?45:100}%`}}/></span>}
  </button>)}</div>
  <p className="oop-diagram-caption" aria-live="polite">{self?`self → ${names[selected]}`:t.objects}</p>
 </div>;
}
export function OopConceptTable({language}:{language:Language}){
 const uz=language==='uz';const rows=uz?[
 ['Student','Madina, Timur','ism, yosh, baholar','o‘rtacha bahoni hisoblash'],['Car','mening Malibu, qo‘shnining Spark','marka, rang, tezlik','yurish, to‘xtash'],['Phone','mening, onamning telefoni','brend, batareya zaryadi','qo‘ng‘iroq, zaryadlash']
 ]:[['Student','Madina, Timur','имя, возраст, оценки','посчитать средний балл'],['Car','моя Malibu, Spark соседа','марка, цвет, скорость','ехать, тормозить'],['Phone','мой телефон, телефон мамы','бренд, заряд батареи','позвонить, зарядить']];
 return <div className="oop-table"><table><caption>{uz?'Klass, obyekt, atribut va metod':'Класс, объект, атрибут и метод'}</caption><thead><tr>{(uz?['Klass','Obyektlar','Atributlar','Metodlar']:['Класс','Объекты','Атрибуты','Методы']).map(h=><th key={h} scope="col">{h}</th>)}</tr></thead><tbody>{rows.map(row=><tr key={row[0]}>{row.map((cell,i)=>i===0?<th scope="row" key={i}><code>{cell}</code></th>:<td key={i}>{cell}</td>)}</tr>)}</tbody></table></div>;
}
