import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {sameScalarStage} from './2026-12-06-e68bc6c3-amplitude-C4-seventh-odd-label-observation.mjs';
import {materialRaysFromScalar} from './2026-12-06-e68bc6c3-amplitude-same-scalar-characteristic-callback.mjs';
const [path,dir,steps='4']=process.argv.slice(2),substeps=Number(steps),angles=32;
const packet=readVerifiedPhysicalCache(path,'089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb');
const head=JSON.parse(readFileSync(join(dir,'directional-head.json'),'utf8')),grid=head.grid,m=Number(head.m),e=m+1,n=grid.length*e+2;
const runtime=packet.makeRuntime(),{state,times}=runtime,trial=runtime.makeTrial(),metric=runtime.K.mesh(state.gamma,state.cfg).metric;
const scalarStage=sameScalarStage(trial,state.warp);
const locate=(a,t)=>{let l=0,r=a.length-1;while(r-l>1){const k=(l+r)>>1;if(a[k]<=t)l=k;else r=k;}return l;};
const prepare=time=>{const i=locate(times,time);return scalarStage({panel:i,fraction:Math.max(0,Math.min(1,(time-times[i])/(times[i+1]-times[i])))});};
function root(a,b){const ka=metric.at(a).k;for(let i=0;i<53;i++){const c=(a+b)/2;if(metric.at(c).k*ka>0)a=c;else b=c;}return(a+b)/2;}
const brackets=[[.0395512,.0397515],[1.599059,1.599263]].map(q=>q.map(t=>t+metric.southJoin));
const roots=brackets.map(q=>root(...q)),mid=(roots[0]+roots[1])/2,span=roots[1]-roots[0];
const union=[...new Set([...times,...grid])].sort((a,b)=>a-b),clock=t=>Math.acos(Math.max(-1,Math.min(1,2*(mid-t)/span)));
const mesh=[0,...union.filter(t=>t>roots[0]&&t<roots[1]).map(clock),Math.PI];
const feet=Float64Array.from({length:angles},(_,i)=>2*Math.PI*i/(3*angles)),jac=new Float64Array(angles).fill(1);
const rows=new Float64Array(angles*n);
function stage(y){
 const t=mid-span*Math.cos(y)/2,dt=span*Math.sin(y)/2,r=metric.at(t),at=prepare(t);
 return {t,dt,at:theta=>{
  const s=at(theta),w2=r.w*r.w,C=s.vaa+r.u*s.p-w2,M=s.pa-r.u*s.va,D=2*w2*s.v-s.p*s.p-s.va*s.va;
  if(!(C<0&&D>0&&r.k<1e-8))throw Error('physical chart');
  const R=Math.sqrt(D),g=Math.sqrt(Math.max(0,-r.k)),c=(-M+g*R)/C;
  const C1=s.vaaa+r.u*s.pa,M1=s.paa-r.u*s.vaa,D1=2*(w2*s.va-s.p*s.pa-s.va*s.vaa);
  const ca=(-M1+g*D1/(2*R)-c*C1)/C;
  // Exact pointwise fixed-metric variation of (-M+sqrt(-k)*sqrt(D))/C.
  const vy=new Float64Array(e),vp=new Float64Array(e);
  for(let j=0;j<e;j++){
   const k=3*j,co=Math.cos(k*theta),si=Math.sin(k*theta);
   vy[j]=(g*w2/R*co-(r.u-g*s.va/R)*k*si+c*k*k*co)/C;
   vp[j]=((-g*s.p/R-c*r.u)*co+k*si)/C;
  }
  return {f:dt*c,ca:dt*ca,vy,vp};
 }};
}
for(let cell=0;cell+1<mesh.length;cell++)for(let sub=0;sub<substeps;sub++){
 const h=(mesh[cell+1]-mesh[cell])/substeps,y=mesh[cell]+sub*h;
 const stages=[stage(y),stage(y+h/2),stage(y+h/2),stage(y+h)];
 const kg=locate(grid,stages[1].t),hg=grid[kg+1]-grid[kg];
 for(let a=0;a<angles;a++){
  const theta=feet[a],j0=jac[a],p0=stages[0].at(theta),d0=p0.ca*j0;
  const t1=theta+h*p0.f/2,j1=j0+h*d0/2,p1=stages[1].at(t1),d1=p1.ca*j1;
  const t2=theta+h*p1.f/2,j2=j0+h*d1/2,p2=stages[2].at(t2),d2=p2.ca*j2;
  const t3=theta+h*p2.f,j3=j0+h*d2,p3=stages[3].at(t3),d3=p3.ca*j3;
  const pp=[p0,p1,p2,p3],jj=[j0,j1,j2,j3],ww=[1,2,2,1],off=a*n;
  for(let q=0;q<4;q++){
   const s=Math.max(0,Math.min(1,(stages[q].t-grid[kg])/hg)),w=h*ww[q]*stages[q].dt/(6*jj[q]);
   for(let k=0;k<e;k++){
    rows[off+kg*e+k]+=w*(pp[q].vy[k]*(1-s)-pp[q].vp[k]/hg);
    rows[off+(kg+1)*e+k]+=w*(pp[q].vy[k]*s+pp[q].vp[k]/hg);
   }
  }
  feet[a]+=h*(p0.f+2*p1.f+2*p2.f+p3.f)/6;jac[a]+=h*(d0+2*d1+2*d2+d3)/6;
 }
}
for(let a=0;a<angles;a++)for(let k=0;k<n-2;k++)rows[a*n+k]*=jac[a];
// The eta column is numerical design only, computed with its moving roots.
// The scalar itself remains fixed. The full product coordinate is 16*eta.
const delta=2**-27,etaFeet=[];
for(const sign of [-1,1]){
 const met=runtime.K.mesh(state.gamma+sign*delta,state.cfg).metric;
 const br=[[.0395512,.0397515],[1.599059,1.599263]].map(q=>q.map(t=>t+met.southJoin));
 const r=materialRaysFromScalar({times:union,metric:t=>met.at(t),prepareStage:({time})=>prepare(time),
  brackets:br,angles,substeps,derivativeStep:0});
 etaFeet.push(r.footRadians);
}
for(let a=0;a<angles;a++)rows[a*n+n-2]=(etaFeet[1][a]-etaFeet[0][a])/(32*delta);
const bytes=Buffer.from(rows.buffer),sha=createHash('sha256').update(bytes).digest('hex');
writeFileSync(join(dir,'physical-foot-rows.bin'),bytes);
const result={status:'Numerical full P1 phase-adjoint design only; exact physical foot in radians, not conjugate rotation',
 input:packet.fileSha256,coefficientHash:head.coefficientHash,m,angles,substeps,roots,dimension:n,
 rowHash:sha,etaStep:delta,zeroKappaColumn:true,feet:Array.from(feet),jacobian:Array.from(jac)};
writeFileSync(join(dir,'physical-foot-rows.json'),JSON.stringify(result)+'\n');
console.log('NEW_PHYSICAL_FOOT_ROWS '+JSON.stringify({...result,feet:undefined,jacobian:undefined}));
