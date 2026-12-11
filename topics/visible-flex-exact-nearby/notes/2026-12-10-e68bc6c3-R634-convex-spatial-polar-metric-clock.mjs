import { readFileSync } from 'node:fs';
import * as alg from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import { directedR487Metric } from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';

function checkMetric(alg, model, data, controls) {
 const {I,ONE,sub}=alg, models=[-1,1].map(sign=>model(data,{eta:controls.eta+sign*1.336e-10,lambda:controls.lambdaMetric,order:1}));
 const spans=[["0",".02680",".0025"],[".02780",".033651",".0025"],["1.6051530","2.137924",".0080"],[".0198",".0235",".060"],[".0311",".0348",".060"]];
 return spans.map(([a,b,fee])=>{
   const bound=I(fee)[1],lo=I(a)[0],hi=I(b)[1]; let count=0,smallest=null,depthMax=0;
   function check(l,r,depth) {
     let k; try {for(const m of models){const box=[l,r],h=I(1),v=m.evaluate(box,h,box);const v0=v.k[0][0]-v.kError[1];if(k==null||v0<k)k=v0;}}
     catch(e){if(!/split|wide switch|zero interval divisor|range|positive/.test(String(e)))throw e;k=null;}
     if(k!==null && k>bound){count++;if(smallest===null||k<smallest)smallest=k;depthMax=Math.max(depth,depthMax);return;}
     if(depth>34)throw Error("no positive bound near "+Number(l)/Number(ONE)+" best "+String(k===null?null:Number(k)/Number(ONE)));
     const mid=(l+r)>>1n;check(l,mid,depth+1);check(mid,r,depth+1);
   }
   check(lo,hi,0);
   return {a,b,fee,leaves:count,lowestQ160:String(smallest),maxDepth:depthMax};
 });
 }
const read = name => JSON.parse(readFileSync(new URL(name, import.meta.url),'utf8'));
const data = read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json');
const controls = read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json');
console.log(JSON.stringify(checkMetric(alg,directedR487Metric,data,controls)));
