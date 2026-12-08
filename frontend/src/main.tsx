import React from 'react';
import ReactDOM from 'react-dom/client';
import '@fontsource/manrope/cyrillic-400.css';
import '@fontsource/manrope/cyrillic-700.css';
import '@fontsource/manrope/latin-400.css';
import '@fontsource/manrope/latin-700.css';
import '@fontsource/jetbrains-mono/latin-400.css';
import App from './App';
import './styles.css';
// A mouse click on a fold-out header must not leave keyboard focus on it: otherwise the next key
// (for example Shift while selecting code to copy) makes the browser draw the focus outline over the content.
document.addEventListener('click',e=>{const el=(e.target as Element|null)?.closest?.('button[aria-expanded],summary');if(el instanceof HTMLElement&&e.detail>0)el.blur()});
ReactDOM.createRoot(document.getElementById('root')!).render(<React.StrictMode><App/></React.StrictMode>);
