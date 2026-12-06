import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {resolve} from 'node:path';
import {ONE,I,abs,add,sub,mul,div,sq,sqrt,exp} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
export function pricePositiveStrongResidual(data,rr){
 const M=directedR487Metric(data,{eta:rr.eta,lambda:rr.lambdaMetric,order:4}),F=I('.000000001885'),rows=[];
 for(let i=0;i<2;i++){
  const root=rr.roots[i],at0=sub([BigInt(root.lowerQ160),BigInt(root.upperQ160)],M.southJoin),u0=root.uIntervalQ160.map(BigInt),b=I(i?'.4724':'.5507'),wL=I(i?'1':'.997'),wH=I(i?'1.722':'1.003'),W=I(i?'1.1246':'.6444'),u=I(i?'.390':'.086'),z=I(i?'3.043':'1.276');
  for(const ls of ['.0125','.025','.04','.0625']){
   const L=I(ls),atL=i?add(at0,L):sub(at0,L),m=M.evaluate(atL,I('.00001'),atL),uf=add(m.u[0],[-abs(m.uError),abs(m.uError)]),action=i?sub(u0,uf):sub(uf,u0);
   if(action[0]<=0n)throw Error('positive metric sign');
   const g=div(I('4.21'),mul(wL,b)),hF=mul(F,add(div(mul(g,sq(wH)),W),div(mul(I('2.105'),wH),mul(W,b)))),
    hmax=add(mul(L,add(mul(u,add(I(1),div(I('8.152'),b))),hF)),mul(g,action)),ML=exp(add(mul(z,L),div(hmax,I(2)))),
    factor=t0=>mul(ML,add(div(mul(I(2),L),sqrt(I(t0))),mul(sqrt(div(I(2),I(3))),mul(sqrt(L),L))));
   rows.push({side:i?'north':'south',length:ls,integralKQ160:action.map(String),massRatioLogUpperQ160:String(hmax[1]),weightedVolterraNormUpperQ160:String(ML[1]),reflectionCostForT256Q160:String(factor(256)[1]),display:[action[1],ML[1],factor(256)[1]].map(n=>Number(n)/Number(ONE))});
  }
 }
 return {state:rr.stateSha256,rows};}

if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const read=n=>JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-'+n,import.meta.url),'utf8'));
 console.log(JSON.stringify(pricePositiveStrongResidual(read('amplitude-frozen-conformal-metric-data.json'),read('R487-final-physical-turning-circles-receipt.json')),null,2));
}
