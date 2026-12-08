import {describe,it,expect} from 'vitest';
import {createInputQueue} from '../public/python-input.js';
describe('stdin queue',()=>{
 it('reads Unicode and CRLF in order, then EOF',()=>{const read=createInputQueue('Али\r\n18\r\n');expect([read(),read(),read()]).toEqual(['Али','18',undefined])});
 it('distinguishes no input from an empty answer and preserves spaces',()=>{expect(createInputQueue('')()).toBeUndefined();const read=createInputQueue('\n  hi  \n');expect([read(),read(),read()]).toEqual(['','  hi  ',undefined])});
 it('starts anew for each run and rejects oversized input',()=>{createInputQueue('7')();expect(createInputQueue('7')()).toBe('7');expect(()=>createInputQueue('x'.repeat(8001))).toThrow()});
});
