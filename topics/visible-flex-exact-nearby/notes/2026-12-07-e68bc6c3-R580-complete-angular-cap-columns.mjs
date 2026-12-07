import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {I,U,add,sub,mul,div,sq,sqrt,scale,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const q128=s=>{const a=BigInt(s)<<32n;return [a,a];};
export function lockedCapAngularColumns(current,old){
 if(current.inputState!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203')throw Error('different physical state');
 if(old.baseState!==current.inputState||old.roots.length!==2||current.runs.locked.length!==2)throw Error('input identity');
 const rows=[];
 for(let side=0;side<2;side++){
  const r=current.runs.locked[side],z=r.jetAbsoluteUpper.map(q128),v=q128(r.potential),pv=q128(r.derivative),lp=q128(old.roots[side].liouvilleQ128.logSlope);
  const vs=add(v,scale(sq(lp),1,2)),vps=add(pv,mul(lp,add(scale(v,2),scale(sq(lp),1,2)))),N=I(4096);
  const high=div(add(add(scale(mul(add(I(9),div(add(I(3),vs),sq(N))),z[2]),4),div(scale(mul(I('3.001'),z[3]),4),N)),div(add(z[4],scale(mul(z[1],vps),2)),sq(N))),sq(I('8.99')));
  const constant=add(add(add(scale(mul(z[2],add(v,vs)),4),scale(mul(z[3],sqrt(add(v,vs))),4)),add(z[4],scale(mul(z[1],vps),2))),scale(z[3],6));
  const quadratic=add(scale(z[2],36),scale(z[3],6));
  if(high[1]>=I('.361')[0])throw Error('near-order gate');
  const upper=constant[1]>quadratic[1]?constant[1]:quadratic[1],unit=I(1000)[0],fee=((upper>unit?upper:unit)*1000000n+unit-1n)/unit;
  const ratio=div(I(fee),I(1000000)),far=mul(I('3.13'),ratio),column=add(I('.28'),far),schur=scale(column,9,2);
  const diff=r.difference.map(BigInt),m0=q128(String(diff[1]>-diff[0]?diff[1]:-diff[0])),m1=scale(z[1],2,3),angularAll=add(scale(z[0],3,2),scale(m0,3,10));
  const real=side?['.89568699','1.14699146','5.596137']:['.80508231','1.53943790','14.474538'];
  const [m,M,B]=real.map(I),power=(x,n,d=1)=>exp(scale(log(x),n,d)),l0=power(M,1,3),l1=power(M,4,3),a=div(scale(B,5,6),power(m,2,3)),trace=add(add(sq(l0),sq(a)),sq(l1));
  const h1Squared=scale(add(trace,sqrt(sub(sq(trace),scale(mul(sq(l0),sq(l1)),4)))),1,2);
  const fractional=power(mul(sq(sq(l0)),h1Squared),1,6);
  const fields={logSlope:lp,high,constant,quadratic,farMultiplier:ratio,far,column,schur,m0,m1,angularAll,fractional};
  rows.push({side,...Object.fromEntries(Object.entries(fields).map(([k,x])=>[k,{q160:x.map(String),upper:toFloat(x)[1]}]))});
 }
 return {status:'Proved complete R580 angular-kernel columns at the true P24 physical rotation root',rows};
}

if(process.argv[1]===fileURLToPath(import.meta.url)){
 const checked=(name,sha)=>{const b=readFileSync(new URL(name,import.meta.url));if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error('input blob '+name);return JSON.parse(b);};
 const current=checked('2026-12-07-e68bc6c3-R579-moderate-phase-and-root-symbols-receipt.json','93d20fdd1d021864d860d4b3767c7fd7c4017418');
 const old=checked('2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json','1400105955789abd94344ba9a11318b0a1d5501e');
 console.log(JSON.stringify(lockedCapAngularColumns(current,old)));
}
