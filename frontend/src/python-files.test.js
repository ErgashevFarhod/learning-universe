import {it,expect} from 'vitest';
import {validateFiles} from '../public/python-files.js';
it('accepts small flat Python and data files',()=>{const files=[{name:'tools.py',code:'print(1)'},{name:'data.json',code:'{}'}];expect(validateFiles(files)).toBe(files)});
it('rejects paths, duplicates, reserved names and excessive payloads',()=>{
 for(const files of [[{name:'../a.py',code:''}],[{name:'main.py',code:''}],[{name:'json.py',code:''}],[{name:'a.py',code:'x'.repeat(12001)}],[{name:'a.py',code:''},{name:'a.py',code:''}],[{name:'a.py',code:'',extra:true}]])expect(()=>validateFiles(files)).toThrow();
});
