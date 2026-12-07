import fs from 'node:fs';
import {I,U,add,sub,sym,exp,toFloat,scale,mul,abs} from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from '../2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {prepareDirectedMetricClock} from '../2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs';
const meta=JSON.parse(fs.readFileSync(process.argv[2])),t=JSON.parse(fs.readFileSync(process.argv[3]));
const data=JSON.parse(fs.readFileSync(new URL('../2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url)));
const M=directedR487Metric(data,{eta:meta.eta,lambda:meta.lambdaMetric,order:8});
const stop=meta.times.at(-1);
const inputs=[...new Set([0,...t,...Array.from({length:301},(_,i)=>i*stop/300),stop])].sort((a,b)=>a-b);
const wanted=new Set(t),w=new Map();
let LW=I(-4);
for(let i=0;i<inputs.length-1;i+=3){
 const C=prepareDirectedMetricClock(M,inputs.slice(i,i+4),{tolerance:'2e-15'});
 for(const y of C.pieces){
  if(wanted.has(y.a))w.set(y.a,toFloat(exp(LW)));
  const m=y.model;let whole=I(0);
  for(let j=0;j<m.u.length;j+=2)whole=add(whole,scale(mul(m.h,m.u[j]),2,j+1));
  const last=scale([0n,abs(m.range.u[m.u.length])],1,m.u.length+1);
  LW=add(LW,add(whole,sym(scale(mul(m.h,add(last,m.flatUError)),2))));
 }
}
if(wanted.has(stop))w.set(stop,toFloat(exp(LW)));
const out=t.map(x=>{
 if(!w.has(x))throw Error('missing directed metric endpoint');
 const a=sub(I(x),M.southJoin),m=M.evaluate(a,U,a);
 return {w:w.get(x),u:toFloat(add(m.u[0],sym(m.uError))),k:toFloat(add(m.k[0],sym(m.kError)))};
});
fs.writeFileSync(process.argv[4],JSON.stringify(out));