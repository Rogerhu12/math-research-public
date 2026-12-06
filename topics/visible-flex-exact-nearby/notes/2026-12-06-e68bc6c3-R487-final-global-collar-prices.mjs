import {writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';
import {current,currentTimes,makePhysicalRuntime} from './2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs';
import {physicalBalancedTrial} from './2026-12-06-e68bc6c3-R487-balanced-scalar-Airy-sideband-prices.mjs';
import {materialRaysFromScalar} from './2026-12-06-e68bc6c3-amplitude-same-scalar-characteristic-callback.mjs';
import {sameScalarStage} from './2026-12-06-e68bc6c3-amplitude-C4-seventh-odd-label-observation.mjs';
import {translatedOddLabel} from './2026-12-06-e68bc6c3-amplitude-physical-scalar-and-odd-label-fit.mjs';
import {scalarOptics,phaseFromScalarOptics} from './2026-12-06-e68bc6c3-centered-scalar-two-turn-optical-observer.mjs';
import {collectWeakCoefficients} from './2026-12-06-e68bc6c3-R487-scalar-Airy-sideband-prices.mjs';
import {genuineEllipticCollar,truePortAngle,scanJoinedCollars} from './2026-12-06-e68bc6c3-R487-physical-elliptic-collar-impedance.mjs';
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
for(const side of [0,1])phaseFromScalarOptics(o,[.0005],{side,radialSamples:4096,firstFraction:.00015,lastFraction:1,onAirySlices:s=>{halves[side]=collectWeakCoefficients(s,12);}});
const angles=256,cells=1920,length=.24,labels=[truePortAngle(o.h0,o.angle,120),fit.coefficients],caps=[0,1].map(side=>genuineEllipticCollar(runtime,T.base,rays.roots[side],side,labels[side],{angles,cells,length,band:12}));
const ans=scanJoinedCollars(halves,caps,[39,129,184,497,639,781],1800);
const rec={status:'Floating finite Fourier and radial Galerkin comparison on the final retuned physical scalar. The positive collars have finite length, and the six-neighbour blocks omit other angular modes. No infinite-dimensional inverse bound or exact zero follows.',run:process.env.GITHUB_RUN_ID,stateSha256,eta:current.gamma,lambdaMetric:current.lambda_metric,lambdaKW:current.lambda,nodes:currentTimes.length,degree:current.degree,root:rays.roots,target,beta:fit.beta,angles,cells,length,collarSampledBounds:caps.map(s=>s.stateBounds),negative:{angles:ng,radialSamples:4096,firstFraction:.00015,lastFraction:1},...ans};
writeFileSync(resolve(out,'2026-12-06-e68bc6c3-R487-final-global-collar-receipt.json'),JSON.stringify(rec,null,2)+'\n');
console.log(JSON.stringify({stateSha256,roots:rays.roots,near:ans.radial,ports:ans.ports.length}));
