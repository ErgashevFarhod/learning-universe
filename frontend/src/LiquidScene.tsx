import { useEffect, useRef } from 'react';
import type { World } from './worlds';
// Geometry, not rotation: each point moves radially through three low-frequency waves.
export function ringPath(time:number,radius:number,phase=0){
 return Array.from({length:100},(_,i)=>{const a=i*Math.PI*2/100;const r=radius+6*Math.sin(3*a+time+phase)+3*Math.sin(5*a-time*.7)+2*Math.sin(7*a+time*.4);return `${i?'L':'M'}${(250+Math.cos(a)*r).toFixed(2)},${(250+Math.sin(a)*r).toFixed(2)}`}).join(' ')+'Z';
}
export function LiquidScene({world,paused}:{world:World;paused:boolean}){
 const outer=useRef<SVGPathElement>(null),inner=useRef<SVGPathElement>(null),glint=useRef<SVGPathElement>(null);
 const tags=useRef<(HTMLSpanElement|null)[]>([]);
 useEffect(()=>{
  let frame=0,last=0;const start=performance.now();
  const render=(now:number)=>{if(now-last>32){last=now;const t=(now-start)/1600;
   outer.current?.setAttribute('d',ringPath(t,157));inner.current?.setAttribute('d',ringPath(t,117,.4));glint.current?.setAttribute('d',ringPath(t,154,.1));
   tags.current.forEach((el,i)=>{if(!el)return;const a=i*Math.PI/2+t*.11-2;const x=Math.cos(a)*36,y=Math.sin(a)*27;el.style.left=`${50+x}%`;el.style.top=`${50+y}%`;el.style.transform=`translate(-50%,-50%) scale(${.94+.06*Math.sin(a)})`;});
  } frame=requestAnimationFrame(render);};
  const sync=()=>{cancelAnimationFrame(frame);if(!paused&&!document.hidden)frame=requestAnimationFrame(render);};sync();document.addEventListener('visibilitychange',sync);
  return()=>{cancelAnimationFrame(frame);document.removeEventListener('visibilitychange',sync);};
 },[paused]);
 return <div className={`scene scene-${world.id}`} aria-hidden="true">
  <div className="scene-halo"/><div className="orbit orbit-main"/><div className="orbit orbit-faint"/>
  <svg className="liquid" viewBox="0 0 500 500"><defs>
   <linearGradient id="liquid-fill" x1="0" y1="0" x2="1" y2="1"><stop stopColor="var(--highlight)" stopOpacity=".95"/><stop offset=".28" stopColor="var(--ring)" stopOpacity=".4"/><stop offset=".65" stopColor="var(--ring)" stopOpacity=".85"/><stop offset="1" stopColor="var(--highlight)"/></linearGradient>
   <radialGradient id="inner-fill"><stop stopColor="var(--ring)" stopOpacity=".04"/><stop offset="1" stopColor="var(--bg)" stopOpacity=".9"/></radialGradient>
   <filter id="glow"><feGaussianBlur stdDeviation="9"/></filter>
  </defs>
  <path d={ringPath(0,157)} fill="none" stroke="var(--ring)" strokeWidth="24" opacity=".24" filter="url(#glow)"/>
  <path ref={outer} d={ringPath(0,157)} fill="url(#liquid-fill)" stroke="var(--highlight)" strokeOpacity=".7" strokeWidth="1.5"/>
  <path ref={inner} d={ringPath(0,117,.4)} fill="url(#inner-fill)" stroke="var(--highlight)" strokeOpacity=".5" strokeWidth="2"/>
  <path ref={glint} d={ringPath(0,154,.1)} fill="none" stroke="var(--highlight)" strokeWidth="3" strokeDasharray="180 800" strokeLinecap="round"/>
  </svg>
  <strong className="symbol">{world.symbol}</strong>
  {world.tags.map((tag,i)=><span key={i} ref={el=>{tags.current[i]=el}} className="code-satellite" style={{left:`${[34,79,65,20][i]}%`,top:`${[20,40,76,62][i]}%`}}>{tag}</span>)}
  <div className="motif">{world.motif.map((item,i)=><span key={item} style={{animationDelay:`${i*.6}s`}}>{item}</span>)}</div>
 </div>;
}
