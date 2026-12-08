import {validateFiles} from './python-files.js';
import {createInputQueue} from './python-input.js';
// Each run has a fresh browser worker; no learner code is sent to Django.
self.onmessage=async({data})=>{
 try{
  const files=validateFiles(data.files ?? []);
  const {loadPyodide}=await import('/python-runtime/pyodide.mjs');
  const runtime=await loadPyodide({indexURL:'/python-runtime/',stdin:createInputQueue(data.stdin ?? '')});
  self.postMessage({type:'ready'});
  let length=0;
  const emit=text=>{length+=text.length;if(length>20000)throw new Error('Output limit: 20000 characters');self.postMessage({type:'stdout',text:text+'\n'})};
  runtime.setStdout({batched:emit});runtime.setStderr({batched:emit});
  for(const file of files)runtime.FS.writeFile(file.name,file.code,{encoding:'utf8'});
  if(files.length)runtime.runPython('import sys\nsys.path.insert(0, ".")');
  const globals=runtime.toPy({__name__:'__main__'});
  try{await runtime.runPythonAsync(data.code,{globals});self.postMessage({type:'done'});}
  finally{globals.destroy();}
 }catch(error){self.postMessage({type:'error',text:String(error)});}
};
