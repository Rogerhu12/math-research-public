#!/usr/bin/env node
/* True physical-metric refits of the same high-accuracy scalar. */
import {writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {current as seed,currentTimes,metricData,harmonic,checkpoint} from './2026-12-06-e68bc6c3-R487-scalar-high-accuracy-continuation.mjs';
import {createR487SixthReplay} from './2026-12-06-e68bc6c3-R487-sixth-order-replay.mjs';
import {logBump,logBumpJet,bumpCenter,bumpRadius} from './2026-12-06-e68bc6c3-R487-physical-log-bump-time-jets.mjs';
import {scalarPhaseAtTarget} from './2026-12-06-e68bc6c3-amplitude-C4-seventh-odd-label-observation.mjs';
const out=resolve(process.argv[2]),file=resolve(out,'2026-12-06-e68bc6c3-R487-scalar-microphase-receipt.json'),started=Date.now(),reports=[];
const publish=()=>{writeFileSync(file+'.tmp',JSON.stringify({status:'floating complete scalar BVP refits with physical metric control; no certified exact zero or rotation',
 run:process.env.GITHUB_RUN_ID,nodeVersion:process.version,bumpCenter,bumpRadius,reports,seconds:(Date.now()-started)/1000},null,2)+'\n');renameSync(file+'.tmp',file);};
let current=seed,lambdaMetric=.647e-6,previous=null,lastRuntime=null;
publish();
for(let outer=0;outer<3;outer++){
 current={...current,lambda_metric:lambdaMetric};
 const runtime=createR487SixthReplay(metricData,currentTimes,current,harmonic,checkpoint.normalization,{
  angles:4*current.degree+17,metric:{lambdaMetric,logBump},logBumpJet});
 lastRuntime=runtime;
 const steps=[];
 for(let iteration=0;iteration<4;iteration++){
  const before=runtime.bvp.inspect(current.Z,current.gamma,current.anchor,current.target,current.lambda);
  if(before.error<3e-13)break;
  const d=runtime.bvp.correction(current.Z,current.gamma,current.anchor,current.target,current.lambda),attempts=[];let next=null;
  for(const scale of [1,.5,.25,.125,.0625]){
   const candidate={...current,gamma:current.gamma+scale*d.dg,eta:current.gamma+scale*d.dg,lambda:current.lambda+scale*d.dl,
    Z:current.Z.map((row,i)=>Array.from(row,(x,j)=>x+scale*d.dZ[i][j]))};
   if(Math.abs(candidate.gamma)>1e-5){attempts.push({scale,rejected:'outside proven metric eta rectangle'});continue;}
   try{const check=runtime.bvp.inspect(candidate.Z,candidate.gamma,candidate.anchor,candidate.target,candidate.lambda);attempts.push({scale,...check});if(check.error<before.error){next=candidate;break;}}catch(error){attempts.push({scale,error:String(error)});}
  }
  steps.push({iteration,before,attempts,accepted:!!next,pivot:d.pivot,borderDet:d.borderDet,etaStep:d.dg,kwStep:d.dl});
  console.log(JSON.stringify({phase:'same-scalar physical refit',outer,lambdaMetric,...steps.at(-1)}));
  if(!next)break;current=next;
 }
 const phase=scalarPhaseAtTarget(current,currentTimes,runtime,{angles:512,substeps:8,modes:96});
 reports.push({outer,lambdaMetric,eta:current.gamma,lambdaKW:current.lambda,steps,phase});publish();console.log(JSON.stringify(reports.at(-1)));
 const beta=phase.main?.beta??phase.beta??phase.fit?.beta;
 if(!Number.isFinite(beta))throw Error('phase result has no finite beta: '+Object.keys(phase));
 if(Math.abs(beta)<5e-10)break;
 let slope=5.04;if(previous&&Math.abs(lambdaMetric-previous.lambdaMetric)>1e-13)slope=(beta-previous.beta)/(lambdaMetric-previous.lambdaMetric);
 if(!(slope>1&&slope<15))throw Error('physical phase derivative outside the diagnostic bracket '+slope);
 previous={lambdaMetric,beta};lambdaMetric-=beta/slope;
 if(!(lambdaMetric>.3e-6&&lambdaMetric<1e-6))throw Error('phase update left the intended physical microbranch');
}
const trial=lastRuntime.makeTrial(current),metric=lastRuntime.K.mesh(current.gamma).metric,
 full=trial.observe({radial:4,angles:4*current.degree+17,extraTimes:metric.pieceBreaks.map(t=>t+metric.southJoin)});
reports.push({stage:'full angular polynomial observation on final physical refit',degree:current.degree,nodes:currentTimes.length,eta:current.gamma,lambdaMetric:current.lambda_metric,lambdaKW:current.lambda,full,
 balance:{interval:trial.balance.interval,accelerationCosineNormBound:trial.balance.accelerationCosineNormBound,endpointValueError:trial.balance.endpointValueError,endpointDerivativeError:trial.balance.endpointDerivativeError}});
publish();console.log(JSON.stringify(reports.at(-1)));
export {current,currentTimes,metricData,harmonic,checkpoint};
export function makePhysicalRuntime(options={}){return createR487SixthReplay(metricData,currentTimes,current,harmonic,checkpoint.normalization,{angles:4*current.degree+17,metric:{lambdaMetric:current.lambda_metric,logBump},logBumpJet,...options});}
