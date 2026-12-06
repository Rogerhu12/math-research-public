import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {materialTrial} from './2026-12-06-e68bc6c3-R487-46-scalar-optics.mjs';
import {rationalRay} from './2026-12-06-e68bc6c3-R487-46-scalar-ordered-rays.mjs';
import {readMicroScalarNodes} from './2026-12-06-e68bc6c3-R487-46-micro-scalar-nodes.mjs';
import {readMicrophase} from './2026-12-06-e68bc6c3-amplitude-R487-microphase-scalar-provider.mjs';
import {createFrozenMetric} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
import {widePhysicalColumn} from './2026-12-06-e68bc6c3-amplitude-constant-amplitude-physical-branch-solver.mjs';
import {createFocusedPolarComputation} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-threefold-solver.mjs';
import {makeFrozenScalarTrial} from './2026-12-06-e68bc6c3-frozen-scalar-fourier-quintic-evaluator.mjs';
export function evenReturnPhase(turns,H=64) {
 const N=turns.length,L=2*Math.PI/3,M=N/2+1,phi=Array.from({length:M},(_,i)=>turns[i]*L),neg=Array.from({length:M},(_,i)=>i===0?turns[0]*L:(turns[N-i]-1)*L);
 const cols=Array.from({length:H+1},(_,j)=>Float64Array.from(phi,(f,i)=>j===H?-1:(Math.sin(3*(j+1)*f)+Math.sin(3*(j+1)*neg[i]))/2));
 const rhs=Float64Array.from(phi,(x,i)=>-(x+neg[i])/2),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),R=Array.from({length:H+1},()=>new Float64Array(H+1)),Q=[];
 for(let j=0;j<=H;j++){const a=cols[j];for(let pass=0;pass<2;pass++)for(let k=0;k<j;k++){const v=dot(a,Q[k]);R[k][j]+=v;for(let i=0;i<M;i++)a[i]-=v*Q[k][i];}const d=Math.sqrt(dot(a,a));if(d<1e-12)throw Error('small label column');R[j][j]=d;Q[j]=a.map(x=>x/d);}
 const x=Q.map(a=>dot(a,rhs));for(let j=H;j>=0;j--){for(let i=j+1;i<=H;i++)x[j]-=R[j][i]*x[i];x[j]/=R[j][j];}
 const h=t=>x.slice(0,H).reduce((s,b,j)=>s+b*Math.sin(3*(j+1)*t),t),dh=t=>x.slice(0,H).reduce((s,b,j)=>s+3*(j+1)*b*Math.cos(3*(j+1)*t),1);
 const a=phi.map((t,i)=>(h(t)+h(neg[i]))/L),d=Array.from({length:512},(_,j)=>dh(j*L/512));
 return {rho:2*x[H]/L,sampledBounds:[Math.min(...a),Math.max(...a)],labelDerivative:[Math.min(...d),Math.max(...d)],coefficients:x.slice(0,H)};
}
export async function microTrial(){
 const [{data,c,z},nodes]=await Promise.all([readMicrophase(),readMicroScalarNodes()]);
 const original=createFrozenMetric(data),metric=createFrozenMetric(data,{eta:z.eta,lambda:z.lambda,logBump:widePhysicalColumn(original.southJoin)});
 const K=createFocusedPolarComputation({frozenMetric:metric,radialOrder:6,angularOrder:4,warp:.43}),rows=K.mesh(z.gamma,c).R;
 const T=makeFrozenScalarTrial(K,{mode:3,angularDegree:128,constant:0,c,gamma:z.gamma,lengths:rows.map(r=>r.dt),nodes:nodes.map(row=>[0,1,2].map(k=>row.map(v=>v[k])))});
 return {K,T};
}
export async function observe(tag='base',angleCount=256,subdivisions=4,labelModes=64){
 const {K,T}=tag==='base'?await materialTrial():await microTrial(),feet=Array.from({length:angleCount},(_,i)=>i/angleCount),v=rationalRay(K,T,0,feet,0,subdivisions);
 return {x:v.plusEndpointInTurns,phase:evenReturnPhase(v.plusEndpointInTurns,labelModes)};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(await observe(process.argv[2]||'base',Number(process.argv[3]||256),Number(process.argv[4]||4),Number(process.argv[5]||64))));
