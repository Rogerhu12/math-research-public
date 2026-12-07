import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {widerRadialTail} from './2026-12-07-e68bc6c3-R557-wider-complete-cap-prices.mjs';
import {currentRadialParameters} from './2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs';
import {radialPrice} from './2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs';
import {highDerivativeCompleteCaps} from './2026-12-07-e68bc6c3-R557-high-derivative-finite-leakage.mjs';
import {splitFiniteRadial} from './2026-12-07-e68bc6c3-R557-finite-spectral-annuli.mjs';
import {finiteRiccatiTail} from './2026-12-07-e68bc6c3-R557-direct-finite-riccati.mjs';

export function threeLinePotentialJets(c,N){
 const pw=(x,n)=>exp(scale(log(x),n)),v=[I(c.v),I(9)];
 if(mul(I(9),exp(I(35)))[0]<=I('6.4e15')[1])throw Error('three-lines derivative envelope');
 let fact=1n;
 for(let r=2;r<=N-2;r++){
  const p=r-1;fact*=BigInt(p);
  if(p>=35)throw Error('Cauchy circle must remain inside the strip');
  v[r]=mul(scale(exp(I(p)),9n*fact),pw(div(I(1120000),I(31*p)),p));
 }
 return v;
}

export function threeLineCompleteCaps(weighted,riccati,whole,current,{Js=[16384,24576,26624,28672,32768,65536,131072],H=2**50}={}){
 if(weighted.state!==whole.state||riccati.state!==whole.state||whole.state!==current.baseState)throw Error('different actual points');
 const oldTail=(c,lambda)=>{
  let r=widerRadialTail(c,lambda);
  if(c.side==='north')for(const t of weighted.table)if(I(t.lambda)[1]<=lambda[0]){
   const v=t.priceQ160.map(BigInt);if(!r||v[1]<r[1])r=v;
  }return r;
 },tail=(c,lambda)=>finiteRiccatiTail(c,lambda,riccati.boxes,oldTail),
 all=[...new Set([...Js,H])],
 previous=highDerivativeCompleteCaps(whole,current,{Js,H,N:16,radialTail:tail,potentialJets:threeLinePotentialJets}),
 oldRadial=radialPrice(all,currentRadialParameters,widerRadialTail),
 finite=currentRadialParameters.map(c=>splitFiniteRadial(c,all,tail,16,{potentialJets:threeLinePotentialJets})),
 get=(a,s,j)=>a.find(x=>x.side===s&&x.J===j),up=q=>[q,q],
 choose=(s,j)=>{
  const a=BigInt(get(oldRadial.rows,s,j).priceQ160[1]),b=BigInt(get(previous.higherRadial.rows,s,j).priceQ160[1]),
   current=a<b?a:b,c=BigInt(get(finite.flatMap(x=>x.rows),s,j).priceQ160[1]);
  return {current,best:c<current?c:current};
 },rows=[],mixedRows=[];
 for(const r of previous.rows){
  const q=choose(r.side,r.J),non=BigInt(r.completeQ160Upper)-q.current;if(non<0n)throw Error('identical radial summand');
  const val=non+q.best;rows.push({side:r.side,J:r.J,radialQ160Upper:String(q.best),radialUpper:toFloat(up(q.best))[1],
   completeQ160Upper:String(val),completeUpper:toFloat(up(val))[1]});
 }
 for(const r of previous.mixedRows){
  const a=choose(r.side,H),b=choose(r.side,r.L),
   before=sqrt(mul(up(a.current),up(b.current)))[1],after=sqrt(mul(up(a.best),up(b.best)))[1],
   non=BigInt(r.completeQ160Upper)-before;if(non<0n)throw Error('identical mixed radial summand');
  const val=non+after;mixedRows.push({side:r.side,H,L:r.L,radialUpper:toFloat(up(after))[1],completeQ160Upper:String(val),completeUpper:toFloat(up(val))[1]});
 }
 return {state:whole.state,status:'Same R556 complete caps: three-lines finite derivatives, direct finite Riccati envelope, all Sturm and Fourier orders',
 derivativeBounds:currentRadialParameters.map(c=>({side:c.side,bounds:threeLinePotentialJets(c,16).map(toFloat)})),
 finite,rows,mixedRows};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 if(!process.argv[2]||!process.argv[3])throw Error('Pass retained weighted-Langer and direct-Riccati JSON outputs; do not replay old producers.');
 const arg=p=>{const d=JSON.parse(readFileSync(p,'utf8'));return d.data??d;},
 read=f=>JSON.parse(readFileSync(new URL(f,import.meta.url),'utf8')),
 result=threeLineCompleteCaps(arg(process.argv[2]),arg(process.argv[3]),
 read('./2026-12-07-e68bc6c3-R557-nonlinear-whole-first-receipt.json'),
 read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json'));
 console.log(JSON.stringify({sha256:createHash('sha256').update(JSON.stringify(result)+'\n').digest('hex'),data:result}));
}
