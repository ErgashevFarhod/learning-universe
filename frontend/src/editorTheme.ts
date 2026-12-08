import {HighlightStyle} from '@codemirror/language';
import {tags} from '@lezer/highlight';

// VS Code Dark+ inspired palette; use parser tags rather than the light default style.
export const editorHighlightStyle=HighlightStyle.define([
 {tag:tags.keyword,color:'#569cd6'},
 {tag:tags.controlKeyword,color:'#c586c0'},
 {tag:tags.definitionKeyword,color:'#569cd6'},
 {tag:[tags.variableName,tags.propertyName,tags.attributeName],color:'#9cdcfe'},
 {tag:[tags.typeName,tags.className,tags.namespace],color:'#4ec9b0'},
 {tag:[tags.function(tags.variableName),tags.function(tags.propertyName)],color:'#dcdcaa'},
 {tag:[tags.string,tags.special(tags.string)],color:'#ce9178'},
 {tag:[tags.number,tags.integer,tags.float],color:'#b5cea8'},
 {tag:[tags.bool,tags.null,tags.self],color:'#569cd6'},
 {tag:tags.comment,color:'#6a9955'},
 {tag:[tags.operator,tags.punctuation,tags.bracket],color:'#d4d4d4'},
 {tag:tags.tagName,color:'#569cd6'},
 {tag:[tags.attributeValue,tags.regexp],color:'#ce9178'},
 {tag:tags.invalid,color:'#f44747',textDecoration:'underline'},
]);
