'use strict';
const fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const {Worker,isMainThread,workerData}=require('node:worker_threads');
const {certifiedBase,makeSharedLatitudeTable,phaseCells,checkStationaryPairs,subdivideLatitudePairs}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');

const config=JSON.parse(fs.readFileSync(path.join(__dirname,'../computations/20261212-cover-the-nonlocal-ball-centers-through-every-revised-screw-pitch.json'),'utf8'));
const dir='screw-pitch-coverage';
function atomic(name,data){
 const filename=path.join(dir,name),temp=filename+'.tmp';
 fs.writeFileSync(temp,JSON.stringify(data));fs.renameSync(temp,filename);
}
function worker(){
 const {coarse,start}=workerData,{cfg,base}=certifiedBase(),[h0,h1]=config.pitchNumerators;
 if(cfg.h0!==h0||cfg.h1!==h1)throw Error('pitch bounds differ from the actual input');
 const stop=start+60e3*config.minutes,tables=new Map(),counts=[],complete=[],pending=[];
 function indices(k,depth){const n=config.coarseTimeParts*2**depth;
    return [base.g.Q(h0*n+(h1-h0)*k,config.pitchDenominator*n)[0],base.g.Q(h0*n+(h1-h0)*(k+1),config.pitchDenominator*n)[1]];}
 function station(k,depth,lastF,masks){
   const F=config.latitudeCounts[Math.min(depth,config.latitudeCounts.length-1)],sub=config.integrationCounts[Math.min(depth,config.integrationCounts.length-1)];
   const key=F+'x'+sub;
   if(!tables.has(key))tables.set(key,makeSharedLatitudeTable(base,F,sub));
   const b=tables.get(key),[lo,hi]=indices(k,depth);
   let active=masks===undefined?undefined:(F===lastF?masks:subdivideLatitudePairs(masks,F/lastF));
   if(!Number.isInteger(F/(lastF||F)))throw Error('nonintegral subdivision');
   const field=phaseCells(b,cfg,lo,hi,F,sub),row=checkStationaryPairs(b,cfg,field,1,active),{unresolved,...stat}=row;
   const count=counts[depth]??={time:0,visited:0,survivors:0};count.time++;count.visited+=stat.visits;count.survivors+=unresolved.length;
   if(!unresolved.length){complete.push([k,depth]);return;}
   if(depth===config.maximumBisections||Date.now()>stop){
     const file='residual-'+coarse+'-'+k+'-'+depth+'.json';
     atomic(file,{k,depth,F,sub,unresolved});
     pending.push({k,depth,F,remaining:unresolved.length,file});
     return;
   }
   for(const child of [2*k,2*k+1]){
     if(Date.now()>stop){
       const file='unvisited-'+coarse+'-'+child+'-'+(depth+1)+'.json';
       atomic(file,{k:child,depth:depth+1,lastF:F,masks:unresolved});
       pending.push({k:child,depth:depth+1,unvisited:true,file});continue;
     }
     station(child,depth+1,F,unresolved);
   }
 }
 station(coarse,0,0,undefined);
 const weight=nodes=>nodes.reduce((s,v)=>s+2**(-v[1]),0);
 if(weight(complete)+weight(pending.map(v=>[v.k,v.depth]))!==1)throw Error('incomplete binary time partition');
 atomic('section-'+coarse+'.json',{coarse,counts,complete,pending});
 console.log(JSON.stringify({coarse,counts,coveredFraction:weight(complete),pending:pending.length}));
}
async function main(){
 fs.mkdirSync(dir,{recursive:true});const start=Date.now(),limit=Math.min(os.availableParallelism(),config.parallel);
 let next=0;
 async function block(){
  while(next<config.coarseTimeParts){
   const coarse=next++;
   await new Promise((resolve,reject)=>{
    const w=new Worker(__filename,{workerData:{coarse,start}});
    w.once('error',reject);w.once('exit',code=>code?reject(Error('worker exit '+code)):resolve());
   });
  }
 }
 await Promise.all(Array.from({length:limit},block));
 const sections=Array.from({length:config.coarseTimeParts},(_,i)=>JSON.parse(fs.readFileSync(path.join(dir,'section-'+i+'.json'),'utf8')));
 const pending=sections.reduce((s,c)=>s+c.pending.length,0);
 const totalFraction=sections.reduce((s,c)=>s+c.complete.reduce((v,n)=>v+2**(-n[1]),0),0)/config.coarseTimeParts;
 const summary={sections:sections.length,pending,certifiedTimeFraction:totalFraction,complete:pending===0};
 atomic('summary.json',summary);console.log(JSON.stringify(summary));
}
if(isMainThread)main().catch(e=>{console.error(e);process.exitCode=1;});else worker();
