import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {prepareDirectedMetricClock} from './2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {I,U,add,sub,scale,toFloat,fromFloat,abs} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
const dir=process.argv[2],P=readVerifiedPhysicalCache(join(dir,'physical-input.v8'),'089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb');
const meta=JSON.parse(readFileSync(join(dir,'meta.json'))),M=directedR487Metric(P.metricData,{eta:meta.eta,lambda:meta.lambdaMetric,order:9});
const results=[];
for(let i=0;i+1<meta.times.length;i++){
 const a=meta.times[i],b=meta.times[i+1];
 if(b<4.29-1e-12||a>7.11+1e-12)continue;
 const half=scale(sub(fromFloat(b),fromFloat(a)),1,2),center=sub(scale(add(fromFloat(a),fromFloat(b)),1,2),M.southJoin);
 const v=M.evaluate(center,U,center),fee=add(v.uError,scale(half,30));
 results.push([i,...toFloat([v.u[0][0]-fee[1],v.u[0][1]+fee[1]])]);
}
writeFileSync(join(dir,'cutoff-metric.json'),JSON.stringify(results));
const zones=[[4.54,4.67],[6.233,6.86]],prices=[];
const clock=prepareDirectedMetricClock(M,[0,...zones.flat(),meta.times.at(-1)],{tolerance:'1e-14'});
for(const [l,r] of zones){
 let lowest=I(200)[0],last=l,used=0;
 for(const v of clock.pieces){
  if(v.a<l||v.b>r)continue;
  if(v.a!==last)throw Error('missing positive plateau cell');
  const m=v.model,klo=m.k[0][0]-m.kRemainder[1]-m.k.slice(1).reduce((s,x)=>s+abs(x),0n);
  if(klo<lowest)lowest=klo;
  last=v.b;used++;
 }
 if(last!==r||!used)throw Error('incomplete positive plateau');
 prices.push({l,r,cells:used,referenceIntrinsicKTimesRadiusSquaredLower:toFloat([lowest,lowest])[0]});
}
writeFileSync(join(dir,'positive-plateau-curvature.json'),JSON.stringify(prices));
console.log('ACTUAL_POSITIVE_PLATEAU '+JSON.stringify(prices));
