// Directed bounds for the two outer insertions of the full physical retarded kernel.
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {pathToFileURL} from 'node:url';
const {I,U,Z,rat,add,sub,mul,div,scale,sqrt,exp,log,toFloat}=A;
const sum=(...v)=>v.map(I).reduce(add);
const product=(...v)=>v.map(I).reduce(mul);
const least=(...v)=>v.reduce((a,b)=>a[1]<=b[1]?a:b);
const up=v=>toFloat(v)[1];
const southernMass=product('1.21582',1902);
const totalMass=product('1.21582',8827);
const weightedMass=sum(product('.329',totalMass),product('.671',southernMass));
const halfStrong=['6.092','1.926'];
const shellEnds=[1,4,12,32,64,128,256,512,768,1024,1536,2048,3072,4096,5120,6144,8192,10240,12288,16384,20480,24576,32768,40960,49152,65536];
const qroots=new Map(), minorants=new Map();
function flatGain(k){
 if(!qroots.has(k))qroots.set(k,k===0?I('9.018'):
  least(I('9.018'),div(I('19.349'),I(k)),div(sum('6.922',div(I(54000),I(k))),I(k))));
 return qroots.get(k);
}
function flatEdge(j,k){
 if(k===Infinity)return weightedMass;
 if(!Number.isSafeInteger(k)||k<1)throw Error('invalid flat shell boundary');
 const key=j+'/'+k;
 if(!minorants.has(key)){
  // The full real mass always applies. Avoid asking the dyadic exponential
  // library for a huge positive value when the alternative cannot improve it.
  const choices=[weightedMass];
  function candidate(c,b,rank){
   const x=sub(product(b,k),product('.00042',j));
   if(x[0]>=0n)return;
   choices.push(product(c,exp(x),rank));
  }
  candidate('2.25e8','.00068',U);
  candidate('6e7','.00063',sqrt(I(2*k-1)));
  minorants.set(key,least(...choices));
 }
 return minorants.get(key);
}
function shellPairs(cuts,j){
 if(cuts.length===0||cuts[0]!==0||!cuts.every((k,i)=>Number.isSafeInteger(k)&&k>=0&&(!i||k>cuts[i-1])))throw Error('invalid flat partition');
 return cuts.map((lo,i)=>({lo,price:flatEdge(j,cuts[i+1]??Infinity)}));
}
function evaluatePartition(a,b,left,right){
 const l=shellPairs(left,a),r=shellPairs(right,b);
 let value=Z;
 for(const [i,p] of l.entries())for(const [j,q] of r.entries()){
  const bothLast=i===l.length-1&&j===r.length-1;
  value=add(value,scale(product(flatGain(Math.max(p.lo,q.lo)),p.price,q.price),1,bothLast?2:1));
 }
 return product(scale(value,2,3),'1.000003');
}
// Upper endpoints in binary64 only select partitions. Every selected partition
// is checked again using the unrounded directed intervals in evaluatePartition.
const proposals=new Map();
function candidateCuts(j){
 if(proposals.has(j))return proposals.get(j);
 const eps=new Map(shellEnds.map(k=>[k,up(flatEdge(j,k))]));
 const g=k=>up(flatGain(k)), y=up(weightedMass);
 const candidates=[[0]];
 for(let i=0;i<shellEnds.length;i++){
  const high=shellEnds[i], nodes=[0,...shellEnds.slice(0,i+1)],plans=[{cost:0,cuts:[0]}];
  for(let p=1;p<nodes.length;p++){
   let best=null;
   for(let t=0;t<p;t++){
    const old=plans[t],e=eps.get(nodes[p]),low=nodes[t];
    let added=g(low)*e*e+2*g(high)*e*y;
    for(let h=0;h+1<old.cuts.length;h++)added+=2*g(Math.max(low,old.cuts[h]))*e*eps.get(old.cuts[h+1]);
    const cost=old.cost+added;
    if(best===null||cost<best.cost)best={cost,cuts:[...old.cuts,nodes[p]]};
   }
   plans.push(best);
  }
  candidates.push(plans[plans.length-1].cuts);
 }
 proposals.set(j,candidates);return candidates;
}
function floatingScore(a,b,left,right){
 let v=0;
 for(let i=0;i<left.length;i++)for(let j=0;j<right.length;j++){
  const c=up(flatGain(Math.max(left[i],right[j])));
  v+=c*up(flatEdge(a,left[i+1]??Infinity))*up(flatEdge(b,right[j+1]??Infinity))*(i+1===left.length&&j+1===right.length?.5:1);
 }
 return v;
}
const records=new Map();
export function directOrdered(a,b){
 if(![a,b].every(j=>Number.isSafeInteger(j)&&j>=1024))throw Error('high Sonin normalization requires threshold >=1024');
 if(a>b){const r=directOrdered(b,a);return {price:r.price,left:r.right,right:r.left};}
 const key=a+'/'+b;
 if(records.has(key))return records.get(key);
 let chosen=null;
 for(const l of candidateCuts(a))for(const r of candidateCuts(b)){
  const v=floatingScore(a,b,l,r);
  if(chosen===null||v<chosen.v)chosen={v,l,r};
 }
 const item={price:evaluatePartition(a,b,chosen.l,chosen.r),left:chosen.l,right:chosen.r};
 records.set(key,item);return item;
}
export function midpointConstants(){
 const amin=div(product('.630',sqrt(I('.630'))),I('7.526'));
 const common=product('.3951','1.23');
 const strong=[],omitted=[];
 for(const [j,k] of [[0,0],[0,1],[1,1]]){
  const v=product(common,halfStrong[j],halfStrong[k]);
  strong.push(scale(v,1,2));
  omitted.push(div(v,product(3,sqrt(scale(amin,1,49)))));
 }
 return {strong,omitted};
}
export function verify(){
 const checks=[];
 function below(name,x,limit){
  if(x[1]>=I(limit)[0])throw Error(name+' fails '+up(x)+' versus '+limit);
  checks.push({name,upper:up(x),limit:String(limit)});
 }
 const {strong,omitted}=midpointConstants();
 for(const [i,l] of ['9.017828','2.851008','.901353'].entries())below('two strong '+i,strong[i],l);
 for(const [i,l] of ['163.263','51.616','16.319'].entries())below('omitted coefficient '+i,omitted[i],l);
 below('mixed half factor',strong[1],product('9.018','.329'));
 below('north half factor',strong[2],product('9.018','.329','.329'));
 below('positive chart upper',div(U,I('.8139352')),'1.23');
 const variable=div(sum(1,div(log(I('26.2')),product(sqrt(I(2)),exp(U)))),sqrt(I('.5305')));
 below('variable flat Poisson',variable,'2.55');
 below('all angular Hardy groups',div(product(8,'7.22','2.55',2950000),I('2.072')),'2.25e8');
 below('finite rank including mean',div(product(4,sqrt(I(2)),'7.22',2950000),I('2.072')),'6e7');
 const limits=[[30000,5000000],[32768,650000],[35000,180000],[38000,61000],[40000,38500],[42000,28500],[45000,18300],[48000,13300],[50000,11600],[53000,9000],[55000,8400],[58000,6750],[60000,6000],[64000,5500],[75000,3400]];
 const diagonals=limits.map(([j,l])=>{const r=directOrdered(j,j);below('all repeated '+j,r.price,l);return {j,upper:up(r.price),left:r.left,right:r.right};});
 return {checks,diagonals};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 const out=verify(), cuts=process.argv.slice(2).length?process.argv.slice(2).map(Number):[1024,16384,32768,40000,45000,48000,55000,60000,64000,68500,75000];
 out.rectangles=cuts.flatMap((a,i)=>cuts.slice(i).map(b=>{const r=directOrdered(a,b);return {a,b,left:r.left,right:r.right,upper:up(r.price),q160:r.price.map(String)};}));
 console.log(JSON.stringify(out));
}
