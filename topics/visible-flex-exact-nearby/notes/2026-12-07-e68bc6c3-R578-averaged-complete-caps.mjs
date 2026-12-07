import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {widerRadialTail} from './2026-12-07-e68bc6c3-R557-wider-complete-cap-prices.mjs';
import {currentRadialParameters} from './2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs';
import {splitFiniteRadial} from './2026-12-07-e68bc6c3-R557-finite-spectral-annuli.mjs';
import {finiteRiccatiTail} from './2026-12-07-e68bc6c3-R557-direct-finite-riccati.mjs';
import {threeLinePotentialJets} from './2026-12-07-e68bc6c3-R557-three-lines-complete-caps.mjs';
import {averagedFiniteTail} from './2026-12-07-e68bc6c3-R557-averaged-radial-envelope.mjs';

export function averagedCompleteCaps(weighted,wide,average,previous){
 const state=previous.state;
 if([weighted,wide,average].some(x=>x.state!==state))throw Error('different actual points');
 if(average.indices.length!==128||average.boxes.length!==128||average.indices.some((v,i)=>v!==i)||
    average.boxes.some((q,i)=>q.lambda[0]!==1024+16*i||q.lambda[1]!==1040+16*i))throw Error('incomplete closed parameter cover');
 for(const key of ['pQ160','shiftQ160','airyQ160'])
  if(JSON.stringify(average.settings[key])!==JSON.stringify(wide.settings[key]))throw Error('different radial input');
 const oldTail=(c,lambda)=>{
  let r=widerRadialTail(c,lambda);
  if(c.side==='north')for(const t of weighted.table)if(I(t.lambda)[1]<=lambda[0]){
   const v=t.priceQ160.map(BigInt);if(!r||v[1]<r[1])r=v;
  }return r;
 },wideTail=(c,lambda)=>finiteRiccatiTail(c,lambda,wide.boxes,oldTail),
 tail=(c,lambda)=>averagedFiniteTail(c,lambda,average.boxes,wideTail),
 Js=previous.rows.filter(r=>r.side==='north').map(r=>r.J),
 finite=splitFiniteRadial(currentRadialParameters[1],Js,tail,16,{potentialJets:threeLinePotentialJets}),
 pick=j=>{
  const old=BigInt(previous.rows.find(r=>r.side==='north'&&r.J===j).radialQ160Upper),
   fresh=BigInt(finite.rows.find(r=>r.J===j).priceQ160[1]);
  return {old,best:fresh<old?fresh:old};
 },up=q=>[q,q],rows=[],mixedRows=[];
 for(const r of previous.rows){
  if(r.side!=='north'){rows.push(r);continue;}
  const q=pick(r.J),non=BigInt(r.completeQ160Upper)-q.old;
  if(non<0n)throw Error('identical radial summand');
  const total=non+q.best;
  rows.push({side:r.side,J:r.J,radialQ160Upper:String(q.best),radialUpper:toFloat(up(q.best))[1],
   completeQ160Upper:String(total),completeUpper:toFloat(up(total))[1]});
 }
 for(const r of previous.mixedRows){
  if(r.side!=='north'){mixedRows.push(r);continue;}
  const a=pick(r.H),b=pick(r.L),before=sqrt(mul(up(a.old),up(b.old)))[1],
   after=sqrt(mul(up(a.best),up(b.best)))[1],non=BigInt(r.completeQ160Upper)-before;
  if(non<0n)throw Error('identical mixed radial summand');
  const total=non+after;
  mixedRows.push({side:r.side,H:r.H,L:r.L,radialUpper:toFloat(up(after))[1],
   completeQ160Upper:String(total),completeUpper:toFloat(up(total))[1]});
 }
 return {state,status:'R578 complete caps: averaged north radial envelope; identical previously paid south and nonradial summands',
  finite,rows,mixedRows};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 if(process.argv.length!==6)throw Error('Pass retained weighted, wide Riccati, averaged Riccati, and previous complete-cap outputs; do not replay producers.');
 const read=p=>{const x=JSON.parse(readFileSync(p,'utf8'));return x.data??x;},
  result=averagedCompleteCaps(...process.argv.slice(2).map(read));
 console.log(JSON.stringify({sha256:createHash('sha256').update(JSON.stringify(result)+'\n').digest('hex'),data:result}));
}
