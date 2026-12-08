import {useEffect, useRef, useState} from 'react';
import {ArrowUp} from 'lucide-react';
import type {Language} from './worlds';

// One shared "back to top" button for every page. It shows only after the reader
// has scrolled well down, and hides again while they keep scrolling down, so it
// never sits on top of what is being read or gets pressed by accident.
export function ScrollTop({language}: {language: Language}) {
 const [visible, setVisible] = useState(false);
 const last = useRef(0);
 useEffect(() => {
  const update = () => {
   const y = window.scrollY;
   const down = y > last.current + 4;
   const up = y < last.current - 4;
   if (y < 700) setVisible(false);
   else if (up) setVisible(true);
   else if (down) setVisible(false);
   last.current = y;
  };
  window.addEventListener('scroll', update, {passive: true});
  return () => window.removeEventListener('scroll', update);
 }, []);
 const label = language === 'ru' ? 'Наверх' : 'Yuqoriga';
 return <button type="button" className={`scroll-top${visible ? ' is-visible' : ''}`} aria-label={label} title={label}
  tabIndex={visible ? 0 : -1} aria-hidden={!visible}
  onClick={() => window.scrollTo({top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'})}>
  <ArrowUp size={18}/>
 </button>;
}
