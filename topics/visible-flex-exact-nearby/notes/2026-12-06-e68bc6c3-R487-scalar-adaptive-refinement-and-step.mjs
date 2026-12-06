#!/usr/bin/env node
/* New adaptive continuation of the published sixth-order state, not a rerun
 * of a successful certificate. Every numerical output remains diagnostic. */
import {readFileSync,writeFileSync,mkdirSync,renameSync} from 'node:fs';
import {resolve,dirname} from 'node:path';
import {tmpdir} from 'node:os';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {readR487SixthReplayInputs,createR487SixthReplay,decodeHarmonicCheckpoint} from './2026-12-06-e68bc6c3-R487-sixth-order-replay.mjs';
const dir=dirname(fileURLToPath(import.meta.url)),prefix='2026-12-06-e68bc6c3-',
 out=resolve(process.argv[2]||resolve(tmpdir(),'r487-adaptive-'+process.pid)),started=Date.now(),read=name=>readFileSync(resolve(dir,name),'utf8'),
 rt=await readR487SixthReplayInputs(read),old=rt.state,times=rt.times,
 metricData=JSON.parse(read(prefix+'amplitude-frozen-conformal-metric-data.json')),
 trial=rt.makeTrial(),R=rt.K.mesh(old.gamma).R,e=old.degree+1;
mkdirSync(out,{recursive:true});
const write=(name,value)=>{const path=resolve(out,prefix+name);writeFileSync(path+'.tmp',JSON.stringify({...value,runId:process.env.GITHUB_RUN_ID??null,runAttempt:process.env.GITHUB_RUN_ATTEMPT??null},null,2)+'\n');renameSync(path+'.tmp',path);};
const progress=value=>console.log(JSON.stringify({...value,elapsedSeconds:(Date.now()-started)/1000}));
function projectedDefect(i,t){
 const row=R[i].at(t),cf=trial.coefficients(i,t),
 Y=Float64Array.from({length:2*e},(_,j)=>cf[j%e][j<e?0:1]),f=rt.bvp.fields(row,Y,false,old.lambda);
 return Float64Array.from({length:e},(_,j)=>cf[j][2]-f.out[e+j]);
}
const split=[],nextTimes=[];let maxInterpolation=0;
for(let i=0;i<R.length;i++){
 const l=projectedDefect(i,0),r=projectedDefect(i,1),row=R[i].at(.5);let err=0;
 for(const t of [.25,.5,.75]){
  const z=projectedDefect(i,t);let sum=0;
  for(let j=0;j<e;j++)sum+=Math.abs(z[j]-(1-t)*l[j]-t*r[j]);
  err=Math.max(err,sum/row.w**2);
 }
 const parts=err>1e-7?Math.max(2,Math.min(16,Math.ceil((err/1e-8)**.2))):1;
 if(parts>1)split.push({i,tau:times[i],h:R[i].dt,error:err,parts});
 maxInterpolation=Math.max(maxInterpolation,err);
 for(let j=0;j<parts;j++)nextTimes.push(times[i]+R[i].dt*j/parts);
}
nextTimes.push(times.at(-1));
let panel=0;const Z=nextTimes.map(t=>{
 while(panel+1<R.length&&t>times[panel+1])panel++;
 const cf=trial.coefficients(panel,(t-times[panel])/R[panel].dt);
 return Array.from({length:2*e},(_,j)=>cf[j%e][j<e?0:1]);
}),anchor=nextTimes.indexOf(times[old.anchor]);
if(anchor<0)throw Error('lost exact material anchor');
const checkpoint=JSON.parse(read(prefix+'R487-scalar-harmonic-coordinate-checkpoint.json')),
 harmonic=decodeHarmonicCheckpoint(checkpoint),
 initial={...old,Z,anchor,method:'residual-adaptive physical clock followed by sixth-order finite correction'};
const reports=[],hash=x=>createHash('sha256').update(x).digest('hex');
function binary(rows){
 const n=rows.length,m=rows[0].length,b=Buffer.alloc(n*m*8);
 for(let i=0;i<n;i++)for(let j=0;j<m;j++)b.writeDoubleLE(rows[i][j],8*(i*m+j));
 return b;
}
function keepCheckpoint(state,clock,stage){
 const bytes=binary(state.Z);writeFileSync(resolve(out,'temporary-state.bin'),bytes);
 writeFileSync(resolve(out,'temporary-state.json'),JSON.stringify({...state,Z:undefined,clock})+'\n');
 return {stage,nodeCount:clock.length,degree:state.degree,eta:state.gamma,lambdaKW:state.lambda,stateSha256:hash(bytes),timesSha256:hash(JSON.stringify(clock))};
}
let current=initial,currentTimes=nextTimes;
progress({phase:'adaptive clock',oldNodes:times.length,newNodes:nextTimes.length,splitPanels:split.length,maxInterpolation});
write('R487-scalar-seventh-receipt.json',{status:'running; numerical only',nodeVersion:process.version,splitPanels:split.length,maxInterpolation,parentStateCommit:'8855d553a7a9e1ab9b0d45b874c1e753728cecd7'});
for(const degree of [46,64]){
 if(degree!==current.degree){
  const a=current.degree+1,b=degree+1;
  current={...current,degree,Z:current.Z.map(row=>Array.from({length:2*b},(_,j)=>j%b<a?row[(j<b?0:a)+j%b]:0))};
 }
 const run=createR487SixthReplay(metricData,currentTimes,current,harmonic,checkpoint.normalization,{angles:4*degree+17});
 for(let iteration=0;iteration<3;iteration++){
  const before=run.bvp.inspect(current.Z,current.gamma,current.anchor,current.target,current.lambda);
  progress({phase:'before finite correction',degree,iteration,...before});
  if(before.error<2e-11)break;
  const delta=run.bvp.correction(current.Z,current.gamma,current.anchor,current.target,current.lambda),
   attempts=[];let accepted=null;
  progress({phase:'computed finite correction',degree,iteration,etaStep:delta.dg,lambdaStep:delta.dl,pivot:delta.pivot,borderDet:delta.borderDet});
  for(const scale of [1,.5,.25,.125,.0625]){
   const candidate={...current,gamma:current.gamma+scale*delta.dg,eta:current.gamma+scale*delta.dg,
    lambda:current.lambda+scale*delta.dl,
    Z:current.Z.map((row,i)=>Array.from(row,(x,j)=>x+scale*delta.dZ[i][j]))};
   try{
    const check=run.bvp.inspect(candidate.Z,candidate.gamma,candidate.anchor,candidate.target,candidate.lambda);
    attempts.push({scale,...check});if(check.error<before.error){accepted=candidate;break;}
   }catch(error){attempts.push({scale,error:String(error)});}
  }
  const record={degree,iteration,before,attempts,accepted:!!accepted,etaStep:delta.dg,lambdaStep:delta.dl,pivot:delta.pivot,borderDet:delta.borderDet};
  reports.push(record);progress({phase:'accepted finite correction',...record});
  if(!accepted)break;current=accepted;
  const frozen=keepCheckpoint(current,currentTimes,'degree '+degree+' iteration '+iteration);
  write('R487-scalar-seventh-receipt.json',{status:'running; numerical only',nodeVersion:process.version,checkpoint:frozen,reports});
 }
 const finalTrial=run.makeTrial(current),metric=run.K.mesh(current.gamma).metric,
  observation=finalTrial.observe({radial:4,angles:4*degree+17,extraTimes:metric.pieceBreaks.map(t=>t+metric.southJoin)}),
  summary={...keepCheckpoint(current,currentTimes,'degree '+degree+' full observation'),finite:run.bvp.inspect(current.Z,current.gamma,current.anchor,current.target,current.lambda),
  fullObservation:observation,balance:finalTrial.balance,drift:{maxV:finalTrial.drift.maxV,maxP:finalTrial.drift.maxP},capStats:run.cap.stats};
 summary.balance={interval:summary.balance.interval,accelerationCosineNormBound:summary.balance.accelerationCosineNormBound,endpointValueError:summary.balance.endpointValueError,endpointDerivativeError:summary.balance.endpointDerivativeError};
 reports.push(summary);progress({phase:'full angular observation',...summary});
 write('R487-scalar-seventh-receipt.json',{status:'floating design and full angular-polynomial observations at sampled radii; no exact solution or continuous interval certificate',
  parentStateCommit:'8855d553a7a9e1ab9b0d45b874c1e753728cecd7',inputReplayCommit:'a2a728c05b5b2d4edca0413458aaf2beb98c8c0e',
  script:'2026-12-06-e68bc6c3-R487-scalar-adaptive-refinement-and-step.mjs',nodeVersion:process.version,
  runId:process.env.GITHUB_RUN_ID??null,runAttempt:process.env.GITHUB_RUN_ATTEMPT??null,
  splitPanels:split.length,maxInterpolation,originalNodes:times.length,refinedNodes:currentTimes.length,reports,elapsedSeconds:(Date.now()-started)/1000});
}
progress({phase:'completed',receipt:'2026-12-06-e68bc6c3-R487-scalar-seventh-receipt.json'});

export {current,currentTimes,metricData,harmonic,checkpoint};
export function makeCurrentRuntime(options={}){return createR487SixthReplay(metricData,currentTimes,current,harmonic,checkpoint.normalization,{angles:4*current.degree+17,...options});}
