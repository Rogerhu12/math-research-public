import {pathToFileURL} from 'node:url';
import {rationalRay} from './2026-12-06-e68bc6c3-R487-46-scalar-ordered-rays.mjs';
import {readPositiveScalarNodes} from './2026-12-06-e68bc6c3-R487-46-positive-scalar-nodes.mjs';
import {readPositiveMicrophase} from './2026-12-06-e68bc6c3-amplitude-R487-positive-microphase-scalar-provider.mjs';
import {createFrozenMetric} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
import {widePhysicalColumn} from './2026-12-06-e68bc6c3-amplitude-constant-amplitude-physical-branch-solver.mjs';
import {createFocusedPolarComputation} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-threefold-solver.mjs';
import {makeFrozenScalarTrial} from './2026-12-06-e68bc6c3-frozen-scalar-fourier-quintic-evaluator.mjs';
import {evenReturnPhase} from './2026-12-06-e68bc6c3-R487-46-scalar-one-odd-label.mjs';
export async function positiveTrial(transformMetricData=null){
 const [{data:referenceData,c,z},nodes]=await Promise.all([readPositiveMicrophase(),readPositiveScalarNodes()]);
 const data=transformMetricData?transformMetricData(referenceData):referenceData;
 const original=createFrozenMetric(data),metric=createFrozenMetric(data,{eta:z.eta,lambda:z.lambda,logBump:widePhysicalColumn(original.southJoin)});
 const K=createFocusedPolarComputation({frozenMetric:metric,radialOrder:6,angularOrder:4,warp:.43}),rows=K.mesh(z.gamma,c).R;
 const T=makeFrozenScalarTrial(K,{mode:3,angularDegree:128,constant:0,c,gamma:z.gamma,lengths:rows.map(r=>r.dt),nodes:nodes.map(row=>[0,1,2].map(k=>row.map(v=>v[k])))});
 return {K,T};
}
export async function observePositive(angleCount=256,subdivisions=4,labelModes=64){
 const {K,T}=await positiveTrial(),feet=Array.from({length:angleCount},(_,i)=>i/angleCount),v=rationalRay(K,T,0,feet,0,subdivisions);
 return {x:v.plusEndpointInTurns,phase:evenReturnPhase(v.plusEndpointInTurns,labelModes)};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(await observePositive(Number(process.argv[2]||256),Number(process.argv[3]||4),Number(process.argv[4]||64))));
