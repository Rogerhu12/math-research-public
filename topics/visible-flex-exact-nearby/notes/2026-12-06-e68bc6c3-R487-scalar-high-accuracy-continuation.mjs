#!/usr/bin/env node
/* A new high-accuracy continuation on the same genuine R487 metric.
 * Imports regenerate numerical input, not any successful certificate.
 * Only short receipts and hashes are repository deliverables. */
import {writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';
import {current as seed,currentTimes as seedTimes,metricData,harmonic,checkpoint,makeCurrentRuntime} from './2026-12-06-e68bc6c3-R487-scalar-adaptive-refinement-and-step.mjs';
import {createR487SixthReplay} from './2026-12-06-e68bc6c3-R487-sixth-order-replay.mjs';
const out=resolve(process.argv[2]),started=Date.now(),rt=makeCurrentRuntime(),oldTrial=rt.makeTrial(),R=rt.K.mesh(seed.gamma).R,
 e=seed.degree+1,clock=[],split=[],name='2026-12-06-e68bc6c3-R487-scalar-eighth-receipt.json';
function publish(data){const file=resolve(out,name);writeFileSync(file+'.tmp',JSON.stringify({status:'floating numerical design; no continuous residual or existence certificate',runId:process.env.GITHUB_RUN_ID,nodeVersion:process.version,...data},null,2)+'\n');renameSync(file+'.tmp',file);}
function delta(i,t){
 const row=R[i].at(t),cf=oldTrial.coefficients(i,t),Y=Array.from({length:2*e},(_,j)=>cf[j%e][j<e?0:1]),f=rt.bvp.fields(row,Y,false,seed.lambda);
 return Array.from({length:e},(_,j)=>cf[j][2]-f.out[e+j]);
}
let maximum=0;
for(let i=0;i<R.length;i++){
 const a=delta(i,0),b=delta(i,1),w2=R[i].at(.5).w**2;let error=0;
 for(const t of [.25,.5,.75]){const d=delta(i,t);let sum=0;for(let j=0;j<e;j++)sum+=Math.abs(d[j]-(1-t)*a[j]-t*b[j]);error=Math.max(error,sum/w2);}
 const n=error>3e-11?Math.max(2,Math.min(12,Math.ceil((error/5e-13)**.2))):1;
 if(n>1)split.push({i,parts:n,error});maximum=Math.max(maximum,error);
 for(let j=0;j<n;j++)clock.push(seedTimes[i]+R[i].dt*j/n);
}
clock.push(seedTimes.at(-1));let panel=0;
const nodes=clock.map(t=>{while(panel+1<R.length&&t>seedTimes[panel+1])panel++;const cf=oldTrial.coefficients(panel,(t-seedTimes[panel])/R[panel].dt);return Array.from({length:2*e},(_,j)=>cf[j%e][j<e?0:1]);});
let current={...seed,Z:nodes,anchor:clock.indexOf(seedTimes[seed.anchor])};if(current.anchor<0)throw Error('lost anchor');
const reports=[],base={parentRun:'47627920384',parentStateSha256:'2da6e6e1f5c0fffd5bea07a13ac1ede9d738eed407da6aae7dd6b19bf3cdff2f',seedNodes:seedTimes.length,nodes:clock.length,splitPanels:split.length,maxInterpolation:maximum,threshold:3e-11,target:5e-13};
publish({...base,reports});console.log(JSON.stringify({phase:'new accuracy clock',...base}));
function digest(state){
 const n=state.Z.length,m=state.Z[0].length,b=Buffer.alloc(n*m*8);
 for(let i=0;i<n;i++)for(let j=0;j<m;j++)b.writeDoubleLE(state.Z[i][j],8*(i*m+j));
 return {stateSha256:createHash('sha256').update(b).digest('hex'),timesSha256:createHash('sha256').update(JSON.stringify(clock)).digest('hex')};
}
for(const degree of [96,112]){
 const a=current.degree+1,b=degree+1;
 current={...current,degree,Z:current.Z.map(row=>Array.from({length:2*b},(_,j)=>j%b<a?row[(j<b?0:a)+j%b]:0))};
 const run=createR487SixthReplay(metricData,clock,current,harmonic,checkpoint.normalization,{angles:4*degree+17});
 for(let iteration=0;iteration<4;iteration++){
  const before=run.bvp.inspect(current.Z,current.gamma,current.anchor,current.target,current.lambda);if(before.error<3e-13)break;
  const d=run.bvp.correction(current.Z,current.gamma,current.anchor,current.target,current.lambda),attempts=[];let next=null;
  for(const scale of [1,.5,.25,.125,.0625]){
   const s={...current,gamma:current.gamma+scale*d.dg,eta:current.gamma+scale*d.dg,lambda:current.lambda+scale*d.dl,
    Z:current.Z.map((r,i)=>Array.from(r,(x,j)=>x+scale*d.dZ[i][j]))};
   try{const check=run.bvp.inspect(s.Z,s.gamma,s.anchor,s.target,s.lambda);attempts.push({scale,...check});if(check.error<before.error){next=s;break;}}catch(error){attempts.push({scale,error:String(error)});}
  }
  reports.push({degree,iteration,before,attempts,accepted:!!next,pivot:d.pivot,borderDet:d.borderDet,etaStep:d.dg,lambdaStep:d.dl});
  console.log(JSON.stringify({phase:'new finite step',...reports.at(-1),seconds:(Date.now()-started)/1000}));
  if(next)current=next;publish({...base,reports,...digest(current),eta:current.gamma,lambdaKW:current.lambda,seconds:(Date.now()-started)/1000});if(!next)break;
 }
 const trial=run.makeTrial(current),metric=run.K.mesh(current.gamma).metric,
  observation=trial.observe({radial:4,angles:4*degree+17,extraTimes:metric.pieceBreaks.map(t=>t+metric.southJoin)}),
  report={stage:'complete angular polynomial observation',degree,...digest(current),eta:current.gamma,lambdaKW:current.lambda,
  finite:run.bvp.inspect(current.Z,current.gamma,current.anchor,current.target,current.lambda),observation,
  balance:{interval:trial.balance.interval,accelerationCosineNormBound:trial.balance.accelerationCosineNormBound,
   endpointValueError:trial.balance.endpointValueError,endpointDerivativeError:trial.balance.endpointDerivativeError},
  rawDrift:{v:trial.drift.maxV,p:trial.drift.maxP}};
 reports.push(report);publish({...base,reports,seconds:(Date.now()-started)/1000});console.log(JSON.stringify(report));
 if(observation.maxF<2e-9)break;
}
export {current,clock as currentTimes,metricData,harmonic,checkpoint};
export function makeCurrentRuntime80(options={}){return createR487SixthReplay(metricData,clock,current,harmonic,checkpoint.normalization,{angles:4*current.degree+17,...options});}
