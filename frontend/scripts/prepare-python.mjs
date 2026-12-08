import {mkdir,copyFile} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
const target=new URL('../public/python-runtime/',import.meta.url);
await mkdir(target,{recursive:true});
for(const file of ['pyodide.mjs','pyodide.asm.js','pyodide.asm.wasm','python_stdlib.zip','pyodide-lock.json']){
 await copyFile(fileURLToPath(new URL('../node_modules/pyodide/'+file,import.meta.url)),fileURLToPath(new URL(file,target)));
}
console.log('Local Python runtime ready (Pyodide 0.29.3).');
