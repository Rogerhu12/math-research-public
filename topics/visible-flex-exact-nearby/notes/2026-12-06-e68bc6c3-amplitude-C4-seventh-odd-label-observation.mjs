/** Characteristic returns on the balanced degree-seven radial scalar itself. */
import {createHash} from 'node:crypto';
import {mkdirSync,renameSync,writeFileSync} from 'node:fs';
import {resolve,dirname} from 'node:path';
import {pathToFileURL} from 'node:url';
import {materialRaysFromScalar} from './2026-12-06-e68bc6c3-amplitude-same-scalar-characteristic-callback.mjs';
import {translatedOddLabel,sampleLabelDefect} from './2026-12-06-e68bc6c3-amplitude-physical-scalar-and-odd-label-fit.mjs';
import {evenReturnPhase} from './2026-12-06-e68bc6c3-R487-46-scalar-one-odd-label.mjs';

export function sameScalarStage(trial,warp,check) {
 const a=warp,den=1-a*a,A=(1+a*a)/den,B=2*a/den;let stages=0;
 return ({panel,fraction})=>{
  const cf=trial.coefficients(panel,fraction),v=Float64Array.from(cf,x=>x[0]),p=Float64Array.from(cf,x=>x[1]);
  const at=theta=>{
   const x=3*theta,tx=(1+a*a)*Math.cos(x)-2*a,ty=den*Math.sin(x),length=Math.hypot(tx,ty),c=tx/length,s=ty/length;
   let v0=0,p0=0,vy=0,vyy=0,vyyy=0,py=0,pyy=0,C=1,S=0;
   for(let j=0;j<v.length;j++){
    const vc=v[j]*C,vs=v[j]*S,pc=p[j]*C,ps=p[j]*S;
    v0+=vc;p0+=pc;vy-=j*vs;vyy-=j*j*vc;vyyy+=j*j*j*vs;py-=j*ps;pyy-=j*j*pc;
    const next=C*c-S*s;S=C*s+S*c;C=next;
   }
   const J=3*(A+B*c),Jy=-3*B*s,Jyy=-3*B*c,JJ=Jy*J;
   return {v:v0,p:p0,va:J*vy,vaa:J*J*vyy+JJ*vy,pa:J*py,
    vaaa:J**3*vyyy+3*J*JJ*vyy+J*(Jy*Jy+J*Jyy)*vy,paa:J*J*pyy+JJ*py};
  };
  if(check&&stages++%97===0)for(const theta of [.11,.347,.804,1.432]){
   const x=3*theta,y=Math.atan2(den*Math.sin(x),(1+a*a)*Math.cos(x)-2*a),reference=trial.atY(panel,fraction,y),z=at(theta);
   for(const k of Object.keys(z))check[k]=Math.max(check[k]??0,Math.abs(reference[k]-z[k]));
  }
  return at;
 };
}
const alpha=(-1114+3*Math.sqrt(3))/1693,L=2*Math.PI/3;
const sha=x=>createHash('sha256').update(x).digest('hex');
function stateHash(state){const h=createHash('sha256');for(const row of state.Z){const b=Buffer.alloc(8*row.length);for(let j=0;j<row.length;j++)b.writeDoubleLE(row[j],8*j);h.update(b);}return h.digest('hex');}
function subsample(r,step){return {frequency:3,footRadians:r.footRadians.filter((_,i)=>i%step===0),materialDerivative:r.materialDerivative.filter((_,i)=>i%step===0)};}
const shortH=h=>({firstEight:h.slice(0,8),sha256:sha(JSON.stringify(h))});
function labels(r,n){
 const fit=translatedOddLabel(r,alpha,{harmonics:n}),free=evenReturnPhase(r.footRadians.map(x=>x/L),n);
 return {fit,summary:{modes:n,rho:free.rho,rhoSample:free.sampledBounds,beta:fit.beta,translatedSample:fit.sampledDefect,
  translatedDerivative:fit.sampledAngularDerivative,labelDerivativeLower:fit.oneMinusAbsoluteDerivativeSum,translatedLabel:shortH(fit.coefficients),freeLabel:shortH(free.coefficients)}};
}
/** One physical integration and target-label fit, for full-BVP parameter shooting. */
export let latestTargetLabel;
export function scalarPhaseAtTarget(state,times,runtime,{angles=512,substeps=8,modes=96,target=alpha,keepLabel=false}={}){
 const trial=runtime.makeTrial(state),metric=runtime.K.mesh(state.gamma).metric,checks={};
 const brackets=[[.0395512,.0397515],[1.599059,1.599263]].map(pair=>pair.map(t=>t+metric.southJoin));
 const rays=materialRaysFromScalar({times,metric:t=>metric.at(t),prepareStage:sameScalarStage(trial,state.warp,checks),brackets,angles,substeps,derivativeStep:0});
 const fit=translatedOddLabel(rays,target,{harmonics:modes});
 const stateSha256=stateHash(state);
 latestTargetLabel=Object.freeze({stateSha256,target,beta:fit.beta,coefficients:Object.freeze(Array.from(fit.coefficients))});
 return {target,angles,substeps,modes,beta:fit.beta,sampledDefect:fit.sampledDefect,sampledAngularDerivative:fit.sampledAngularDerivative,
  oneMinusAbsoluteDerivativeSum:fit.oneMinusAbsoluteDerivativeSum,label:keepLabel?fit.coefficients:shortH(fit.coefficients),roots:rays.roots,
  stageChecks:checks,eta:state.gamma,lambdaMetric:state.lambda_metric??0,lambdaKW:state.lambda,
  stateSha256,timesSha256:sha(JSON.stringify(times)),speedCalls:rays.speedCalls};
}
export function observeScalarPhase(state,times,runtime,{angles=1024,substeps=8,modes=128}={}){
 const trial=runtime.makeTrial(state),metric=runtime.K.mesh(state.gamma).metric,check={};
 const roots=[[.0395512,.0397515],[1.599059,1.599263]].map(pair=>pair.map(t=>t+metric.southJoin));
 const rays=(n,s)=>materialRaysFromScalar({times,metric:t=>metric.at(t),prepareStage:sameScalarStage(trial,state.warp,check),
  brackets:roots,angles:n,substeps:s,derivativeStep:0});
 const full=rays(angles,substeps),even=subsample(full,2),fit=labels(full,modes),train=labels(even,modes),
  independent=sampleLabelDefect(full,alpha,train.fit.coefficients,train.fit.beta),coarse=rays(angles/4,substeps/2),fine=rays(angles/4,substeps*2),shared=subsample(full,4);
 const maxdiff=(r,s,key)=>Math.max(...r[key].map((v,i)=>Math.abs(v-s[key][i])));
 return {target:alpha,degree:state.degree,nodes:times.length,eta:state.gamma,lambdaMetric:state.lambda_metric??0,lambdaKW:state.lambda,
  stateSha256:stateHash(state),timesSha256:sha(JSON.stringify(times)),roots:full.roots,angles,substeps,modes,
  main:fit.summary,evenTraining:train.summary,fullGridIncludingHeldOut:independent,
  sharedFeetStepConvergence:{coarse:substeps/2,base:substeps,fine:substeps*2,angles:angles/4,
   position:[maxdiff(coarse,shared,'footRadians'),maxdiff(shared,fine,'footRadians')],
   tangent:[maxdiff(coarse,shared,'materialDerivative'),maxdiff(shared,fine,'materialDerivative')],
   rho:[coarse,shared,fine].map(r=>evenReturnPhase(r.footRadians.map(x=>x/L),Math.min(64,modes)).rho)},
  fastStageVsDirectJets:check,transportSpeedCalls:full.speedCalls,jacobianRange:[Math.min(...full.materialDerivative),Math.max(...full.materialDerivative)],
  feetSha256:sha(JSON.stringify(full.footRadians))};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 const {current,currentTimes,makeCurrentRuntime}=await import('./2026-12-06-e68bc6c3-R487-scalar-adaptive-refinement-and-step.mjs');
 const result=observeScalarPhase(current,currentTimes,makeCurrentRuntime());
 const receipt={status:'floating degree-seven radial scalar and independent sampled optical return observations',run:process.env.GITHUB_RUN_ID??null,
  runAttempt:process.env.GITHUB_RUN_ATTEMPT??null,nodeVersion:process.version,expectedParentState:'2da6e6e1f5c0fffd5bea07a13ac1ede9d738eed407da6aae7dd6b19bf3cdff2f',...result};
 receipt.matchesParentState=receipt.stateSha256===receipt.expectedParentState;
 const path=resolve(process.argv[2]||'.','2026-12-06-e68bc6c3-amplitude-C4-seventh-odd-label-receipt.json');
 mkdirSync(dirname(path),{recursive:true});writeFileSync(path+'.tmp',JSON.stringify(receipt,null,2)+'\n');renameSync(path+'.tmp',path);
 console.log(JSON.stringify(receipt));
}
