'use strict';

const {checker}=require('./r940_compare_complete_clocked_convex_profiles_to_the_original_screw_and_the_wide_sweeping_material_tongue.js');

const spatial=[384,384,768,768,1536,3072,3072,6144,6144,6144,12288,12288,12288,12288];
function compress(F,keys){
 const out=[];let start=-1,previous=0;
 for(let i=0;i<=F;i++){
  const mask=i===F?0:Number(keys.has(2*i))+2*Number(keys.has(2*i+1));
  if(mask===previous)continue;
  if(previous)out.push([start,i,previous]);start=i;previous=mask;
 }
 return out;
}
function expand(F,intervals,factor){
 const cells=new Set();
 for(const [i,j,mask] of intervals){
  if(i<0||j>F||i>=j||!Number.isInteger(i)||!Number.isInteger(j)||mask<1||mask>3)throw Error('invalid parent address');
  for(let k=factor*i;k<factor*j;k++)for(const s of [0,1])if(mask&(1<<s))cells.add(2*k+s);
 }
 return cells;
}
function buildWorker(){
 const caches=new Map();
 function price(task){
  const {group,depth,index,parents,parentF}=task,F=spatial[Math.min(depth,spatial.length-1)],den=2**depth;
  if(!Number.isSafeInteger(den)||depth<0||depth>18||index<0||index>=den||group<0||group>=24)throw Error('bad clock address');
  const lo=group*den+index,hi=lo+1,cells=expand(parentF,parents,F/parentF);
  if(!caches.has(F))caches.set(F,checker(F,8));const c=caches.get(F),effort=depth>=3?1:0;
  let checked=0,near=0,far=0,stationary=0,left=cells;
  try{
   const r=c.run(lo,hi,den,false,false,true,cells,effort);
   checked=r.visited;near=r.observe.near;far=r.observe.far;stationary=r.observe.stationary;
   left=new Set(r.example.map(([i,side])=>2*i+side));
   if(checked!==cells.size||checked!==near+far+stationary+left.size)throw Error('incomplete material classification');
  }catch(e){if(!/division by zero|no interval unit/.test(e.message))throw e;}
  return {F,remaining:compress(F,left),checked,near,far,stationary};
 }
 return {price};
}
function run(group,maxDepth=10,seconds=8400){
 const worker=buildWorker(),root={group,depth:0,index:0,parentF:384,parents:[[0,384,3]]};
 let queue=[root],pos=0,stop=false;const levels=[],unresolved=[];
 const limit=Date.now()+seconds*1000;
 while(pos<queue.length){
  const task=queue[pos++];if(!stop&&Date.now()>limit)stop=true;
  if(stop){unresolved.push(task);continue;}
  const p=worker.price(task),d=task.depth;
  if(!levels[d])levels[d]={depth:d,nodes:0,resolved:0,checked:0,near:0,far:0,stationary:0};
  const row=levels[d];row.nodes++;for(const x of ['checked','near','far','stationary'])row[x]+=p[x];
  if(!p.remaining.length){row.resolved++;continue;}
  if(d>=maxDepth){unresolved.push({...task,parentF:p.F,parents:p.remaining});continue;}
  for(const side of [0,1])queue.push({group,depth:d+1,index:2*task.index+side,parentF:p.F,parents:p.remaining});
 }
 return {group,levels,unresolved};
}
if(require.main===module){
 const fs=require('node:fs'),[group,depth,seconds]=process.argv.slice(2).map(Number);
 if(!Number.isInteger(group)||group<0||group>=24||!Number.isInteger(depth)||depth<0||depth>13||!Number.isFinite(seconds)||seconds<1)throw Error('group, maximum depth and time budget required');
 const out=run(group,depth,seconds);fs.mkdirSync('convex-crosscut-cover',{recursive:true});
 fs.writeFileSync('convex-crosscut-cover/group-'+group+'.json',JSON.stringify(out));
 console.log(JSON.stringify({group,levels:out.levels,unresolved:out.unresolved.length}));
}
module.exports={buildWorker,run};
