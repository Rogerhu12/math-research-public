'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const PARENT_SHA='d4aa33e42b44d6c0c5100a923a4c0a3a05c6eedf73569b8d72cdb98d6559cdad';

// Observe the frozen complete solver without changing its original public source.
function loadObservedModel(){
 const filename=path.join(__dirname,'r389_free_waist_metric.js');
 let code=fs.readFileSync(filename,'utf8');
 if(crypto.createHash('sha256').update(code).digest('hex')!==PARENT_SHA)throw Error('unexpected complete parent source');
 function replace(a,b){if(code.split(a).length!==2)throw Error('observer anchor is not unique');code=code.replace(a,b);}
 replace('const nodes=[0],cuts=[0,L,Math.max(L,top-tail),top];for(let t=1;',
  'const nodes=[0],cuts=[0,L,Math.max(L,top-tail),top];if(cfg.alignTurning){let lo=top-tail,hi=top;for(let z=0;z<60;z++){let mid=(lo+hi)/2;if(freeProfile(mid,top,tail,kedge,kctrl)<0)lo=mid;else hi=mid;}cuts.push((lo+hi)/2);cuts.sort((a,b)=>a-b);}for(let t=1;');
 replace('const rings=[];if(cfg.world)',
  'const observer=cfg.observer;if(observer)observer.init({cap,bd,R,V,n,j,nr,rr,uu,tt,nodes,q});const rings=[];if(cfg.world)');
 replace('const oldL=[0,n/4].map',
  'if(observer)observer.step({s:nodes[i],d,stages:[Y,add(Y,a,d/2),add(Y,b,d/2),add(Y,c,d)],r:[rr[kk],rr[kk-1],rr[kk-1],rr[kk-2]],u:[uu[kk],uu[kk-1],uu[kk-1],uu[kk-2]],K:[tt[kk],tt[kk-1],tt[kk-1],tt[kk-2]]});const oldL=[0,n/4].map');
 replace('if(i%5===0||i===1){for(let k=0;k<n;k++)',
  'if(observer)observer.sample({s:nodes[i-1],r:rr[kk-2],u:uu[kk-2],K:tt[kk-2],Y});if(i%5===0||i===1){for(let k=0;k<n;k++)');
 replace('return {audit,axis:',
  'return {diagnostics:observer?observer.finish({Y,cap}):null,audit,axis:');
 const mod={exports:{}};new Function('module','exports','require',code)(mod,mod.exports,require);
 return mod.exports;
}
module.exports={loadObservedModel,PARENT_SHA};
