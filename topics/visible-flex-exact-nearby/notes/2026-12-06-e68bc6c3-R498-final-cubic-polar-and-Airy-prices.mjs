import {writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';
import {current,currentTimes,metricData,makePhysicalRuntime} from './2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs';
import {physicalBalancedTrial} from './2026-12-06-e68bc6c3-R487-balanced-scalar-Airy-sideband-prices.mjs';
import {materialRaysFromScalar} from './2026-12-06-e68bc6c3-amplitude-same-scalar-characteristic-callback.mjs';
import {sameScalarStage} from './2026-12-06-e68bc6c3-amplitude-C4-seventh-odd-label-observation.mjs';
import {translatedOddLabel} from './2026-12-06-e68bc6c3-amplitude-physical-scalar-and-odd-label-fit.mjs';
import {scalarOptics,phaseFromScalarOptics} from './2026-12-06-e68bc6c3-centered-scalar-two-turn-optical-observer.mjs';
import {collectWeakCoefficients} from './2026-12-06-e68bc6c3-R487-scalar-Airy-sideband-prices.mjs';
import {genuineEllipticCollar,truePortAngle,localWeylBlock} from './2026-12-06-e68bc6c3-R487-physical-elliptic-collar-impedance.mjs';
import {cubicPolarPort} from './2026-12-06-e68bc6c3-R498-cubic-full-polar-column.mjs';
import {airyPrincipalStep} from './2026-12-06-e68bc6c3-R487-airy-principal-clock.mjs';
const out=resolve(process.argv[2]),runtime=makePhysicalRuntime(),T=physicalBalancedTrial(runtime),g=runtime.K.mesh(current.gamma).metric,
 target=(-1114+3*Math.sqrt(3))/1693,L=2*Math.PI/3,stateHasher=createHash('sha256');
for(const row of current.Z){const b=Buffer.alloc(8*row.length);row.forEach((v,j)=>b.writeDoubleLE(v,8*j));stateHasher.update(b);}
const stateSha256=stateHasher.digest('hex');
if(stateSha256!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203')throw Error('physical state SHA changed '+stateSha256);
const brackets=[[.0395512,.0397515],[1.599059,1.599263]].map(a=>a.map(t=>t+g.southJoin)),rays=materialRaysFromScalar({times:currentTimes,metric:t=>g.at(t),prepareStage:sameScalarStage(T.base,current.warp,{}),brackets,angles:1024,substeps:8,derivativeStep:0}),
 fit=translatedOddLabel(rays,target,{harmonics:96}),H=x=>fit.coefficients.reduce((s,v,j)=>s+v*Math.sin(3*(j+1)*x),x),feet=rays.footRadians,ng=512;
const o=scalarOptics(runtime.K,T,{angles:ng,parts:2,harmonics:48,timeWindow:[4.665,6.24],tableOnly:true}),halves=[];
o.summary={T:-target*L/2,omega:target};o.h1=o.angle.map(H);
o.h0=o.angle.map((_,j)=>{const i=2*j;return (H(feet[i])-H(i?feet[1024-i]-L:feet[0]))/2;});
for(const side of [0,1])phaseFromScalarOptics(o,[.0005],{side,radialSamples:8192,firstFraction:.00015,lastFraction:1,onAirySlices:s=>{halves[side]=collectWeakCoefficients(s,32);}});

const angles=512,cells=1024,length=.12,labels=[truePortAngle(o.h0,o.angle,120),fit.coefficients],
 caps=[0,1].map(side=>genuineEllipticCollar(runtime,T.base,rays.roots[side],side,labels[side],{angles,cells,length,band:168,radialPower:2,faceSymbols:true}));
const file=resolve(out,'2026-12-06-e68bc6c3-R498-final-cubic-polar-and-Airy-receipt.json');
const record={status:'Finite physical cap and negative-band observation on the exact R487 metric; angular and time sample errors are not interval enclosures.',stateSha256,eta:current.gamma,lambdaMetric:current.lambda_metric,lambdaKW:current.lambda,run:process.env.GITHUB_RUN_ID,angles,spectralHalfBandwidth:168,negativeAngularDifferences:32,negativeSlices:8192,footCount:1024,rootGradedCells:cells,radialDegree:3,length,ports:[]};
function emit(){writeFileSync(file+'.tmp',JSON.stringify(record,null,2)+'\n');renameSync(file+'.tmp',file);}
for(const [j,width,strides] of [[1120,6,[1]],[1120,9,[2,1]],[1120,12,[1]],[978,7,[1]],[1575,7,[1]],[1717,7,[1]]]){
 const rows=[];
 for(const stride of strides){const columns=j===1120&&width===9?[3,9,15]:[width],p=caps.map(c=>cubicPolarPort(c,j,width,{stride,columns}));
  const run=(substeps,principal)=>{const v=localWeylBlock(halves[0],halves[1],j,width,substeps,p[0].boundary,p[1].boundary,principal);return {effective:v.effective,normalized:v.normalized,minPivot:v.minPivot};};
  rows.push({stride,analyticAiry:run(1,airyPrincipalStep),halfStepAiry:j===1120&&width===9?run(2,airyPrincipalStep):undefined,midpointForComparison:j===1120&&width===9?run(2,null):undefined,primitives:p.map(x=>x.columns)});
 }
 record.ports.push({j,width,rows});emit();
}
