import {EditorSelection,EditorState,Prec,Transaction,type Extension} from '@codemirror/state';
import {EditorView,keymap,drawSelection,lineNumbers,highlightActiveLine,highlightActiveLineGutter,tooltips,type KeyBinding} from '@codemirror/view';
import {history,historyKeymap,defaultKeymap,undo,redo,copyLineDown,copyLineUp,indentLess,indentMore,insertNewlineAndIndent,isolateHistory} from '@codemirror/commands';
import {autocompletion,acceptCompletion,closeCompletion,startCompletion,completionKeymap,closeBrackets,closeBracketsKeymap,pickedCompletion,type CompletionSource,type Completion} from '@codemirror/autocomplete';
import {indentUnit,syntaxHighlighting,bracketMatching} from '@codemirror/language';
import {html} from '@codemirror/lang-html';
import {css} from '@codemirror/lang-css';
import {python} from '@codemirror/lang-python';
import {codeSuggestions} from './editorSuggestions';
import {editorHighlightStyle} from './editorTheme';

export const editorHistory=()=>history({minDepth:100,newGroupDelay:500});
export function insertFourSpaces({state,dispatch}:{state:EditorState;dispatch:(transaction:Transaction)=>void}){
 if(state.selection.ranges.some(range=>!range.empty))return indentMore({state,dispatch});
 dispatch(state.update(state.changeByRange(range=>({changes:{from:range.from,insert:'    '},range:EditorSelection.cursor(range.from+4)})),{userEvent:'input.indent'}));return true;
}
export function lessonCompletionSource(mode:'html'|'css'):CompletionSource{
 return context=>{
  const choices=codeSuggestions(context.state.doc.toString(),context.pos,mode,context.explicit);
  if(!choices.length)return null;
  return {from:Math.min(...choices.map(item=>item.start)),filter:false,options:choices.map((item,index):Completion=>({
   label:item.label,type:mode==='html'?'type':'property',boost:99-index,info:item.detail,
   apply(view,completion){
    // Each cursor resolves its own prefix so snippet insertion works in parallel, too.
    const document=view.state.doc.toString();
    view.dispatch(view.state.changeByRange(range=>{
     const local=codeSuggestions(document,range.head,mode,true).find(candidate=>candidate.label===item.label);
     return local?{changes:{from:local.start,to:local.end,insert:local.text},range:EditorSelection.cursor(local.caret)}:{range};
    }),{annotations:[pickedCompletion.of(completion),isolateHistory.of('full')],userEvent:'input.complete',scrollIntoView:true});
   }
  }))};
 };
}
export function editingKeys(exitTab:{current:boolean}):KeyBinding[]{
 const duplicate=(up:boolean)=>(view:EditorView)=>{closeCompletion(view);(up?copyLineUp:copyLineDown)(view);return true};
 return [
  ...['Ctrl-z','Meta-z'].map(key=>({key,run:undo,preventDefault:true})),
  ...['Ctrl-Shift-z','Meta-Shift-z','Ctrl-y','Meta-y'].map(key=>({key,run:redo,preventDefault:true})),
  ...['Ctrl-Shift-ArrowDown','Meta-Shift-ArrowDown','Alt-Shift-ArrowDown'].map(key=>({key,run:duplicate(false),preventDefault:true})),
  ...['Ctrl-Shift-ArrowUp','Meta-Shift-ArrowUp','Alt-Shift-ArrowUp'].map(key=>({key,run:duplicate(true),preventDefault:true})),
  {key:'Escape',run:view=>{closeCompletion(view);if(view.state.selection.ranges.length>1)view.dispatch({selection:EditorSelection.single(view.state.selection.main.anchor,view.state.selection.main.head)});exitTab.current=true;return true}},
  {key:'Tab',run:view=>{if(exitTab.current){exitTab.current=false;return false}if(acceptCompletion(view))return true;return insertFourSpaces(view)}},
  {key:'Shift-Tab',run:view=>{if(exitTab.current){exitTab.current=false;return false}closeCompletion(view);return indentLess(view)}},
  {key:'Enter',run:view=>acceptCompletion(view)||insertNewlineAndIndent(view)},
  {key:'Ctrl-Space',run:startCompletion},{key:'Meta-Space',run:startCompletion}
 ];
}
export function editorExtensions(mode:'html'|'css'|'python',label:string,helpId:string,exitTab:{current:boolean},onChange:(value:string)=>void,onCursors:(count:number)=>void):Extension[]{
 return [
  mode==='html'?html({autoCloseTags:false}):mode==='python'?python():css(),
  editorHistory(),EditorState.allowMultipleSelections.of(true),EditorState.tabSize.of(4),indentUnit.of('    '),
  lineNumbers(),drawSelection(),highlightActiveLine(),highlightActiveLineGutter(),bracketMatching(),closeBrackets(),syntaxHighlighting(editorHighlightStyle),
  EditorView.clickAddsSelectionRange.of(event=>event.altKey),
  EditorView.contentAttributes.of({'aria-label':label,'aria-describedby':helpId,'aria-multiline':'true',spellcheck:'false',autocapitalize:'off',autocorrect:'off'}),
  EditorState.transactionFilter.of(transaction=>transaction.newDoc.length<=20000?transaction:[]),
  Prec.highest(EditorView.domEventHandlers({keydown(event){if(event.key!=='Escape'&&event.key!=='Tab')exitTab.current=false;return false},mousedown(){exitTab.current=false;return false},blur(){exitTab.current=false;return false}})),
  Prec.highest(keymap.of(editingKeys(exitTab))),
  keymap.of([...closeBracketsKeymap,...completionKeymap,...historyKeymap,...defaultKeymap]),
  autocompletion({...(mode==='python'?{}:{override:[lessonCompletionSource(mode)]}),defaultKeymap:false,activateOnTypingDelay:0,interactionDelay:0,selectOnOpen:true}),
  tooltips({parent:document.body}),
  EditorView.updateListener.of(update=>{if(update.docChanged){exitTab.current=false;update.view.setTabFocusMode(false);onChange(update.state.doc.toString());}if(update.selectionSet)onCursors(update.state.selection.ranges.length)}),
  EditorView.theme({
   '&':{height:'100%',color:'#d4d4d4',backgroundColor:'#1e1e1e',fontSize:'12px'},
   '.cm-scroller':{overflow:'auto',fontFamily:'"JetBrains Mono", monospace',lineHeight:'1.8'},
   '.cm-content':{padding:'14px 0',minHeight:'100%',caretColor:'#ffffff'},
   '.cm-line':{padding:'0 14px'},
   '.cm-cursor, .cm-dropCursor':{borderLeftColor:'#ffffff',borderLeftWidth:'2px'},
   '.cm-selectionBackground, &.cm-focused .cm-selectionBackground':{backgroundColor:'#264f78'},
   '.cm-gutters':{backgroundColor:'#1e1e1e',color:'#858585',borderRight:'1px solid #333333'},
   '.cm-activeLine, .cm-activeLineGutter':{backgroundColor:'#2a2a2a'},
   '.cm-activeLineGutter':{color:'#c6c6c6'},
   '.cm-matchingBracket':{backgroundColor:'#ffffff10',outline:'1px solid #888888'},
   '&.cm-focused':{outline:'none'}
  },{dark:true})
 ];
}
