export const postTitles:Record<number,string>={1:'Hello Django',2:'From Python to the web'};
export function resolveTutorialPath(input:string){
 let path=input.split(/[?#]/)[0];try{path=decodeURIComponent(path)}catch{return {status:404,view:null,id:null,reason:'route',body:'404'} as const}
 const match=(p:string)=>p==='/blog/'?'index':p==='/blog/about/'?'about':/^\/blog\/[0-9]+\/$/.test(p)?'detail':null;
 const view=match(path);
 if(!view){if(!path.endsWith('/')&&match(path+'/'))return {status:301,view:null,id:null,reason:'redirect',body:path+'/'} as const;return {status:404,view:null,id:null,reason:'route',body:'404'} as const;}
 if(view==='index')return {status:200,view,id:null,reason:'ok',body:'Learning Blog · Hello, Django!'} as const;
 if(view==='about')return {status:200,view,id:null,reason:'ok',body:'Learning Blog: a classroom project'} as const;
 const id=Number(path.split('/')[2]),title=postTitles[id];return {status:title?200:404,view,id,reason:title?'ok':'data',body:title?`Post ${id}: ${title}`:'404 · Post not found'} as const;
}
