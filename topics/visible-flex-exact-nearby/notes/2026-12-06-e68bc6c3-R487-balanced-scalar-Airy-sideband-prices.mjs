import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {readR487SixthReplayInputs} from './2026-12-06-e68bc6c3-R487-sixth-order-replay.mjs';
import {scalarOptics,phaseFromScalarOptics} from './2026-12-06-e68bc6c3-centered-scalar-two-turn-optical-observer.mjs';
import {collectWeakCoefficients,matrixRows} from './2026-12-06-e68bc6c3-R487-scalar-Airy-sideband-prices.mjs';

export function physicalBalancedTrial(replay){
 const {K,state}=replay,base=replay.makeTrial(),mesh=K.mesh(state.gamma).R,warp=state.warp,M=3,A=(1+warp**2)/(1-warp**2),B=2*warp/(1-warp**2),cache=new Map();
 function grids(n){if(cache.has(n))return cache.get(n);
  const r=Array.from({length:n},(_,i)=>{const th=2*Math.PI*i/(3*n),y=2*Math.atan2((1+warp)*Math.sin(3*th/2),(1-warp)*Math.cos(3*th/2)),J=3*(A+B*Math.cos(y)),JJ=-3*B*Math.sin(y)*J;
   return {c:Float64Array.from({length:state.degree+1},(_,j)=>Math.cos(j*y)),s:Float64Array.from({length:state.degree+1},(_,j)=>-j*Math.sin(j*y)),J,JJ};
  });cache.set(n,r);return r;
 }
 function circle(i,t,n){const m=mesh[i].at(t),cf=base.coefficients(i,t),w=m.w,u=m.u,k=m.k,w2=w*w;
  const fields=grids(n).map(({c,s,J,JJ})=>{let v=0,vt=0,vtt=0,yv=0,yvp=0,yyv=0;
   for(let j=0;j<c.length;j++){v+=c[j]*cf[j][0];vt+=c[j]*cf[j][1];vtt+=c[j]*cf[j][2];yv+=s[j]*cf[j][0];yvp+=s[j]*cf[j][1];yyv-=j*j*c[j]*cf[j][0];}
   const va=J*yv,vaa=J*J*yyv+JJ*yv,vta=J*yvp,W=2*v-(vt*vt+va*va)/w2,Bss=(vtt-u*vt)/w2-1,Btt=(vaa+u*vt)/w2-1,Bst=(vta-u*va)/w2,F=Bss*Btt-Bst*Bst-k*W/w2,H=Math.sqrt(W),V=2*k/(w2*W**1.5)+3*F/W**2.5,Qopt=w*Math.abs(Btt)/H,Popt=Qopt*Bst/Btt,G=w**4*H*Btt*V;
   return {v,vt,vtt,va,vaa,vta,W,Bss,Btt,Bst,F,H,V,Qopt,Popt,G};
  });return {fields};
 }
 return {data:{gamma:state.gamma,c:state.cfg},circle,base};
}
export async function observeC4(){
 const replay=await readR487SixthReplayInputs(n=>readFile(new URL(n,import.meta.url),'utf8')),trial=physicalBalancedTrial(replay);
 const angles=256,harmonics=54,parts=3,radialSamples=3072,firstFraction=.001,lastFraction=.998;
 const o=scalarOptics(replay.K,trial,{angles,parts,harmonics,timeWindow:[4.665,6.24]}),halves=[];
 const phase=phaseFromScalarOptics(o,[.002,.0008,.00025],{radialSamples,firstFraction,lastFraction,onAirySlices:s=>{
  const data=collectWeakCoefficients(s),free=matrixRows(data),radial=matrixRows(data,true);
  halves.push({side:s.side,rows:free.map((a,i)=>({n:a.n,freeDiagonal:a.values[0],freeNext:a.values[1],meanPhase:radial[i].radialPhaseShift,meanAmplitude:radial[i].radialAmplitude,meanNext:radial[i].values[0]}))});
 }});
 return {metricEta:replay.state.gamma,metricLambda:0,kwLambda:replay.state.lambda,scalarReplay:'a2a728c05b5b2d4edca0413458aaf2beb98c8c0e',angles,harmonics,parts,radialSamples,firstFraction,lastFraction,optics:phase.optics,firstPhase:phase.phase,halves};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(await observeC4(),null,2));
