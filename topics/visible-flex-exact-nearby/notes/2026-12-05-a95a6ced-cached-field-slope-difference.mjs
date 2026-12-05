/** Audit the original pre-6f86d9c three-foot cached-time distinction without
 * integrating any feet or repeating the continuous residual verification. */
import {calculate} from './2026-12-05-a95a6ced-frozen-waist-integer-fourier.mjs';
import {beginRun,rk,slope,rowNorm,ivMetric} from './2026-12-05-a95a6ced-continuous-negative-zero-residual.mjs';
const M=2048,J=4096,c=2/3-.0000993993685275221,w=calculate(17),d=beginRun(M,J,c,w),h=d.h;
let state=d.state,maxU=0,maxV=0,total=0,previous=[0,0],different=0;
for(let i=0;i<J;i++){
 const t=i*h;if(i)state=rk(state,d.clock.grid,t,h,c);
 const old=(i+1)*h,actual=t+h;
 let e=[0,0];
 if(i&&old!==actual){
  different++;const A=slope(state,d.clock.grid,old,c),B=slope(state,d.clock.grid,actual,c);
  e=A.map((row,j)=>rowNorm(row.map((x,k)=>x-B[j][k]),0)*(1+8*Number.EPSILON)+1e-280);
 }
 maxU=Math.max(maxU,e[0]);maxV=Math.max(maxV,e[1]);
 const r=ivMetric(t,t+h,c),u=Math.max(e[0],previous[0]),v=Math.max(e[1],previous[1]);
 // h10+h01 in absolute value is z(1-z) <= 1/4 for slope basis functions
 // z(1-z)^2 and -z^2(1-z). Both reconstructions have identical endpoint data.
 const term=(1+30*Number.EPSILON)*(h*h/4)*r.coef[0][1]*(u+r.n[1]*v);
 total=(total+term)*(1+8*Number.EPSILON)+1e-280;previous=e;
}
console.log(JSON.stringify({M,J,different,maxU,maxV,integratedMaterialSpeedPerturbation:total}));
