import { describe,it,expect } from 'vitest';
import { adjacent,worlds,messages } from './worlds';
import { ringPath } from './LiquidScene';
describe('world navigation and localization',()=>{
 it('wraps in both directions',()=>{expect(adjacent(5,1)).toBe(0);expect(adjacent(0,-1)).toBe(5)});
 it('has exactly six unique worlds and matching UI translations',()=>{expect(new Set(worlds.map(w=>w.id)).size).toBe(6);expect(Object.keys(messages.ru).sort()).toEqual(Object.keys(messages.uz).sort())});
 it('deforms the ring without invalid coordinates',()=>{expect(ringPath(0,157)).not.toBe(ringPath(1,157));expect(ringPath(1,157)).not.toMatch(/NaN|Infinity/);expect(ringPath(0,157)).toMatch(/^M.*Z$/)});
});
