import {EditorView} from '@codemirror/view';
import {act} from '@testing-library/react';
/** jsdom has no layout; keyboard/document behavior is also checked in real Chrome. */
export function editorGeometry(){
 const rectangle=()=>({left:0,right:0,top:0,bottom:0,width:0,height:0,x:0,y:0,toJSON(){return {}}});
 Range.prototype.getBoundingClientRect=rectangle;
 Range.prototype.getClientRects=()=>({length:0,item:()=>null,[Symbol.iterator]:function*(){}} as unknown as DOMRectList);
}
export function editorView(element:HTMLElement){const view=EditorView.findFromDOM(element);if(!view)throw new Error('Editor not mounted');return view}
export function setEditor(element:HTMLElement,value:string){const view=editorView(element);act(()=>view.dispatch({changes:{from:0,to:view.state.doc.length,insert:value},selection:{anchor:value.length},userEvent:'input.type'}));return view}
export function editorValue(element:HTMLElement){return editorView(element).state.doc.toString()}
