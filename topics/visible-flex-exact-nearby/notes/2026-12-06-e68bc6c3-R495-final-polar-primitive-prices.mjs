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
import {priceGradedPolarColumns} from './2026-12-06-e68bc6c3-R487-polar-radial-primitive-observer.mjs';
import {certifyPolarSupersolutions} from './2026-12-06-e68bc6c3-R487-positive-cap-comparison-check.mjs';
const out=resolve(process.argv[2]),runtime=makePhysicalRuntime(),T=physicalBalancedTrial(runtime),g=runtime.K.mesh(current.gamma).metric,
 target=(-1114+3*Math.sqrt(3))/1693,L=2*Math.PI/3,stateHasher=createHash('sha256');
for(const row of current.Z){const b=Buffer.alloc(8*row.length);row.forEach((v,j)=>b.writeDoubleLE(v,8*j));stateHasher.update(b);}
const stateSha256=stateHasher.digest('hex');
if(stateSha256!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203')throw Error('physical state SHA changed '+stateSha256);
const brackets=[[.0395512,.0397515],[1.599059,1.599263]].map(a=>a.map(t=>t+g.southJoin)),rays=materialRaysFromScalar({times:currentTimes,metric:t=>g.at(t),prepareStage:sameScalarStage(T.base,current.warp,{}),brackets,angles:512,substeps:8,derivativeStep:0}),
 fit=translatedOddLabel(rays,target,{harmonics:96}),H=x=>fit.coefficients.reduce((s,v,j)=>s+v*Math.sin(3*(j+1)*x),x),feet=rays.footRadians,ng=256;
const o=scalarOptics(runtime.K,T,{angles:ng,parts:2,harmonics:48,timeWindow:[4.665,6.24],tableOnly:true}),halves=[];
o.summary={T:-target*L/2,omega:target};o.h1=o.angle.map(H);
o.h0=o.angle.map((_,j)=>{const i=2*j;return (H(feet[i])-H(i?feet[512-i]-L:feet[0]))/2;});
for(const side of [0,1])phaseFromScalarOptics(o,[.0005],{side,radialSamples:6144,firstFraction:.00015,lastFraction:1,onAirySlices:s=>{halves[side]=collectWeakCoefficients(s,16);}});

const angles=256,cells=1536,length=.12,labels=[truePortAngle(o.h0,o.angle,120),fit.coefficients],
 caps=[0,1].map(side=>genuineEllipticCollar(runtime,T.base,rays.roots[side],side,labels[side],{angles,cells,length,band:96,radialPower:2}));
const outputFile=resolve(out,'2026-12-06-e68bc6c3-R495-final-polar-primitive-receipt.json');
const record={status:'Floating full positive-collar fitted coefficients and radial-primitive feedback, plus an independently labelled continuous interval polar comparison on the same final scalar when available.',
 stateSha256,eta:current.gamma,lambdaMetric:current.lambda_metric,lambdaKW:current.lambda,degree:current.degree,nodes:currentTimes.length,roots:rays.roots,run:process.env.GITHUB_RUN_ID,
 numerical:{length,angles,cells,radialPower:2,fieldSymbolHalfBandwidth:96,negativeSlices:6144,ports:[],caveat:'The complete analysis estimate is R495 formula (1). The primitive here is evaluated with cell-midpoint Fourier coefficients, a finite angular symbol and sampled coefficient ranges, and does not enclose unmeasured angular or radial errors.'}};
function emit(){writeFileSync(outputFile+'.tmp',JSON.stringify(record,null,2)+'\n');renameSync(outputFile+'.tmp',outputFile);}
for(const j of [1120,129,978,1575,1717])for(const width of (j===1120?[4,6,8]:[4,6])){
 const rows=[];
 for(const stride of (j===1120&&width===6?[1,2,4]:[1])){
  const ports=caps.map(t=>priceGradedPolarColumns(t,j,width,{stride,full:stride===1,
   columns:j===1120&&width===6?[0,3,6,9,12]:[width]}));
  const actual=localWeylBlock(halves[0],halves[1],j,width,2,...ports.map(p=>p.boundary));
  rows.push({stride,effective:actual.effective,normalized:actual.normalized,minPivot:actual.minPivot,primitives:ports.map(p=>p.columns)});
 }
 record.numerical.ports.push({j,width,rows});emit();
}
try{
 const cap=certifyPolarSupersolutions(runtime,metricData);record.continuousPolarComparison={...cap,sides:cap.sides.map(s=>Object.fromEntries(Object.entries(s).map(([key,value])=>[key,value?.sample?{...value,sample:undefined}:value])))};
 emit();console.log('Continuous all-angle polar comparison passed on final retuned scalar',current.gamma);
}catch(error){record.continuousPolarComparison={status:'failed',message:error.message};emit();throw error;}
