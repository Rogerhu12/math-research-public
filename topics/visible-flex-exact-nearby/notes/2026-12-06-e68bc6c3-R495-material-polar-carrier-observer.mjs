import {writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {physicalBalancedTrial} from './2026-12-06-e68bc6c3-R487-balanced-scalar-Airy-sideband-prices.mjs';
import {materialRaysFromScalar} from './2026-12-06-e68bc6c3-amplitude-same-scalar-characteristic-callback.mjs';
import {sameScalarStage} from './2026-12-06-e68bc6c3-amplitude-C4-seventh-odd-label-observation.mjs';
import {translatedOddLabel} from './2026-12-06-e68bc6c3-amplitude-physical-scalar-and-odd-label-fit.mjs';
import {truePortAngle} from './2026-12-06-e68bc6c3-R487-physical-elliptic-collar-impedance.mjs';
import {materialPolarStrongTrial} from './2026-12-06-e68bc6c3-R495-material-polar-carrier-trial.mjs';
export function prepareMaterialPolarInputs(runtime){
 const state=runtime.state,T=physicalBalancedTrial(runtime),g=runtime.K.mesh(state.gamma,state.cfg).metric,target=(-1114+3*Math.sqrt(3))/1693,L=2*Math.PI/3;
 if(state.degree!==96||state.gamma!==4.061398403453756e-6||state.lambda_metric!==6.581255954053919e-7)throw Error('wrong physical scalar');
 const brackets=[[.0395512,.0397515],[1.599059,1.599263]].map(a=>a.map(t=>t+g.southJoin)),r=materialRaysFromScalar({times:runtime.times,metric:t=>g.at(t),prepareStage:sameScalarStage(T.base,state.warp,{}),brackets,angles:1024,substeps:8,derivativeStep:0}),
  fit=translatedOddLabel(r,target,{harmonics:96}),H=x=>fit.coefficients.reduce((s,v,j)=>s+v*Math.sin(3*(j+1)*x),x),angle=Array.from({length:512},(_,j)=>j*L/512),
  ha=angle.map((_,j)=>{const i=2*j;return(H(r.footRadians[i])-H(i?r.footRadians[1024-i]-L:r.footRadians[0]))/2;}),labels=[truePortAngle(ha,angle,120),fit.coefficients];
 return {T,r,labels};
}
export function observeMaterialPolarTrial(runtime,emit=()=>{},designs=null){
 const {T,r,labels}=prepareMaterialPolarInputs(runtime),rec={status:'Numerical observation of an explicit complete material trial with a factored carrier; its continuous strong residual remains to be enclosed.',state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',harmonic:1120,rows:[]};
 for(const [width,cells,cubicFaces=false] of designs??[[12,192],[18,384]])for(const side of [0,1]){
   rec.rows.push(materialPolarStrongTrial(runtime,T.base,r.roots[side],side,labels[side],{harmonic:1120,width,cells,cubicFaces,physicalPrices:true,length:.04,mapModes:70,angles:512,sampleAngles:128}));
   rec.rows.at(-1).radialCoefficientDegree=cubicFaces?3:1;
   emit(rec);
 }
 return rec;
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const out=resolve(process.argv[2]),P=await import('./2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs'),runtime=P.makePhysicalRuntime(),f=resolve(out,'2026-12-06-e68bc6c3-R495-material-polar-carrier-observation.json');
 observeMaterialPolarTrial(runtime,r=>{writeFileSync(f+'.tmp',JSON.stringify(r,null,2)+'\n');renameSync(f+'.tmp',f);console.log(JSON.stringify(r.rows.at(-1)));});
}
