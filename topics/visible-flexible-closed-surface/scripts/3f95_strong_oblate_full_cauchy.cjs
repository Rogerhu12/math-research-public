#!/usr/bin/env node
'use strict';
const crypto=require('node:crypto');
const {r327Meridian,quarticIntegrate,coastControl}=require('./3f95_strong_oblate_native.cjs');
const {ellgeom,ellipseDirs,ellRim,weightedTraces,capDesign,boundaryData}=require('./3f95_strong_oblate_mouth.cjs');
const {momentOp,conjugate}=require('./3f95_strong_oblate_modal_complete.cjs');
const {dsolve}=require('./3f95_strong_smyth_darboux_cap.cjs');
// The dot product in a rotating frame is an ordinary dot product in its
// three coordinates. Products of sines and cosines give all 2L harmonics.
function fullBoundary(inlet,C){
 const L=Math.max(...inlet.map(z=>z.f/3)),out=Array.from({length:2*L+1},()=>[0,0,0]);
 for(let axis=0;axis<3;axis++){const a=inlet.filter(q=>q.comp===axis).map(q=>({m:q.f/3,
  p:q.c[0]-(axis===2&&q.f===0?C:0),v:-q.c[1],acc:q.c[2]}));
  for(const q of a)for(const r of a){const k=Math.abs(q.m-r.m),l=q.m+r.m,sgn=axis===1?-1:1,
   prod=[.25*q.p*r.p,.5*q.p*r.v,.5*(q.v*r.v+q.p*r.acc)];
   for(let j=0;j<3;j++){out[k][j]+=prod[j];out[l][j]+=sgn*prod[j];}}
 }
 return out;
}
function boundaryLift(inlet,d){
 const g=ellgeom(1,d),data=fullBoundary(inlet,d.C),rho=.5*(g.r*g.r+(g.z-d.C)**2);
 return data.map(([r,a,acc],m)=>{const beta=r-(m?0:rho),slope=a-(m?0:g.g1);
  return [beta,(3*m*beta-g.ae*slope)/2,acc];});
}
function shapeJet(t,m,J,g,free){
 const e=1-t*t,er=-2*t/g.ae,err=(-2+2*t*g.l)/(g.ae*g.ae),eaa=t?g.fp*er/g.B:err,
  basis=ellipseDirs(t,m,free?J:1,false,g),base=ellipseDirs(t,m,1,true,g)[0];
 const B=free?basis.map(([y,r,a,rr,ra,aa])=>[e*y,e*r+er*y,e*a,e*rr+2*er*r+err*y,e*ra+er*a,e*aa+eaa*y]):[];
 return {B,base,edge:basis[0]};
}
function cauchyGrid(d,lift,M,J,ts,na){
 const L=lift.length-1,nm=M+1,n=nm*J,maxM=Math.max(M,L),
  cosine=Array.from({length:na},(_,j)=>Float64Array.from({length:maxM+1},(_,m)=>Math.cos(m*Math.PI*j/(na-1)))),
  sine=Array.from({length:na},(_,j)=>Float64Array.from({length:maxM+1},(_,m)=>Math.sin(m*Math.PI*j/(na-1))));
 const rings=ts.map(t=>{const geo=ellgeom(t,d),base=Array.from({length:na},()=>new Float64Array(6)),B=[];
  for(let m=0;m<=maxM;m++){const b=shapeJet(t,m,J,geo,m<=M);if(m<=M)B.push(b.B);
   if(m> L)continue;const [v,s]=lift[m];for(let k=0;k<6;k++){const amp=v*b.base[k]+s*b.edge[k],angular=k===2||k===4?sine:cosine;
    for(let j=0;j<na;j++)base[j][k]+=amp*angular[j][m];}}
  return {t,geo,B,base};});
 return {d,M,J,n,nm,na,nr:ts.length,cosine,sine,rings};
}
function solveCauchy(d,lift,M,J,prior=null,options={}){
 const {steps=8,cg=65,na=147,nt=3*J+21,damping=2e-6}=options,
  ts=Array.from({length:nt},(_,i)=>(1-Math.cos(Math.PI*i/(nt-1)))/2),grid=cauchyGrid(d,lift,M,J,ts,na);
 let x=new Float64Array((M+1)*J);if(prior)for(let m=0;m<=Math.min(prior.M,M);m++)for(let j=0;j<Math.min(prior.J,J);j++)x[m*J+j]=prior.x[m*prior.J+j];
 const history=[];for(let i=0;i<steps;i++){const a=momentOp(grid,x,true),dx=conjugate(grid,a,damping,cg);let ok=false;
  for(const step of [1,.65,.35,.16,.07,.025,.01]){const xx=x.map((v,j)=>v+step*dx.x[j]),b=momentOp(grid,xx);
   if(b.rms<a.rms*.999999&&b.h2>.01){x=xx;history.push([b.rms,b.max,b.Kmax,dx.it]);ok=true;break;}}
  if(!ok)break;}
 const ve=cauchyGrid(d,lift,M,J,[0,1,...Array.from({length:nt+8},(_,i)=>(i+.317)/(nt+8))],na+14),v=momentOp(ve,x);
 return {M,J,x:Array.from(x),lift,d,history,scalarMax:v.max,scalarRMS:v.rms,curvatureForm:v.Kmax,h2:v.h2};
}
function physicalState(p){
 return {M:Math.max(p.M,p.lift.length-1),J:p.J,x:p.x,d:p.d,amount:[],
  prepareMode(t,m,g){const z=shapeJet(t,m,p.J,g,m<=p.M),[a,b]=p.lift[m]||[0,0],out=Float64Array.from(z.base,(v,k)=>a*v+b*z.edge[k]);
    if(m<=p.M)for(let j=0;j<p.J;j++)for(let k=0;k<6;k++)out[k]+=p.x[m*p.J+j]*z.B[j][k];return out;}};
}
function physicalResidual(rings,d){
 const nr=rings.length-1,nu=rings[0].length-1,V=[],co=Array.from({length:nu+1},(_,m)=>Float64Array.from({length:nu+1},(_,j)=>Math.cos(m*Math.PI*j/nu))),
 si=Array.from({length:nu+1},(_,m)=>Float64Array.from({length:nu+1},(_,j)=>Math.sin(m*Math.PI*j/nu)));
 let peak=0;for(let h=1;h<=nr;h++){const q=rings[h],g=ellgeom(h/nr,d),modes=Array.from({length:nu+1},()=>[0,0,0]);
  for(let m=0;m<=nu;m++)for(let j=0;j<=nu;j++){const w=(m===0||m===nu?1:2)*(j===0||j===nu?.5:1)/nu;
   for(let k=0;k<3;k++)modes[m][k]+=w*q[j][k]*(k===1?(m===nu?0:si[m][j]):co[m][j]);}
  for(let j=0;j<=nu;j++){const Y=q[j],U=[-Y[1],Y[0],0];for(let m=1;m<=nu;m++){const k=3*m;
   U[0]-=k*si[m][j]*modes[m][0];U[1]+=k*co[m][j]*modes[m][1];U[2]-=k*si[m][j]*modes[m][2];}
   const E=Y[3]**2+Y[4]**2+Y[5]**2-1,F=U.reduce((v,y,k)=>v+y*Y[k+3],0)/g.B,H=U.reduce((v,y)=>v+y*y,0)/g.B**2-1;
   peak=Math.max(peak,.5*Math.abs(E+H)+Math.hypot(.5*(E-H),F));V.push(E,Math.SQRT2*F,H);}
 }return {v:Float64Array.from(V),peak};
}
function metricDesign(d0,ch,opts={}){
 const {M=8,J=9,na=137,nt=3*J+17,epochs=3,angles=72,radial=144,rings=18,initial=null}=opts,
  ts=Array.from({length:nt},(_,i)=>(1-Math.cos(Math.PI*i/(nt-1)))/2),
  // Multipliers are normalized to peak 1. All vanish at least cubically
  // at the joining rim, preserving the prescribed curvature there.
  terms=opts.terms||[[3,9],[3,4],[4,2],[7,3]],n=terms.length;
 function geometry(v){return {...d0,profile:[...d0.profile,...terms.map(([j,k],i)=>[j,k,v[i]*(j+k)**(j+k)/(j**j*k**k)])]};}
 function level(d,p){return {M,J,d,lift:boundaryLift(ch,d),x:Array.from(p)};}
 function obs(s){const b=ellRim(physicalState(s),angles,radial,rings,physicalResidual);
  const w=s.lift.length,g=ellgeom(1,s.d);return {v:b.v,peak:b.peak,objective:Math.hypot(...b.v)/Math.sqrt(b.v.length)};}
 let v=Array(n).fill(0),d=geometry(v),p=solveCauchy(d,boundaryLift(ch,d),M,J,initial,{nt,na,steps:7,cg:50}),
  base=obs(p),hist=[];
 const snapshot=()=>({v:[...v],gram:base.peak,rms:base.objective,scalarMax:p.scalarMax,scalarRMS:p.scalarRMS,K:p.curvatureForm});hist.push(snapshot());
 for(let it=0;it<epochs;it++){const grid=cauchyGrid(d,p.lift,M,J,ts,na),op=momentOp(grid,p.x,true),sx=[],columns=[];
  for(let j=0;j<n;j++){const vp=v.slice(),eps=7e-5;vp[j]+=eps;const dn=geometry(vp),lift=boundaryLift(ch,dn),G=cauchyGrid(dn,lift,M,J,ts,na),
    z=momentOp(G,p.x),res=z.res.map((q,i)=>q-op.res[i]),dx=conjugate(grid,{coef:op.coef,res},1e-5,40).x,
    trial=level(dn,p.x.map((q,i)=>q+dx[i])),b=obs(trial);sx.push(dx.map(q=>q/eps));columns.push(b.v.map((q,i)=>(q-base.v[i])/eps));}
  const H=new Float64Array(n*n),g=new Float64Array(n);
  for(let j=0;j<n;j++){for(let i=0;i<base.v.length;i++){const a=columns[j][i];g[j]-=a*base.v[i];for(let k=0;k<=j;k++)H[j*n+k]+=a*columns[k][i];}H[j*n+j]+=.002*base.v.length;}
  const direction=dsolve(H,g,1e-8),scale=Math.min(1,.035/Math.max(...direction.map(Math.abs)));
  let accepted=false;for(const step of [scale,scale*.5,scale*.20,scale*.07,scale*.025]){
   const vv=v.map((q,j)=>q+step*direction[j]);if(vv.some(x=>Math.abs(x)>.18))continue;
   const next=geometry(vv),lift=boundaryLift(ch,next),seed=level(next,p.x.map((q,i)=>q+step*direction.reduce((s,y,j)=>s+y*sx[j][i],0))),
    b=solveCauchy(next,lift,M,J,seed,{nt,na,steps:5,cg:50}),a=obs(b);
   if(a.objective<base.objective*.99999&&a.peak<base.peak*1.02&&b.curvatureForm<8.72&&b.h2>.01){v=vv;d=next;p=b;base=a;accepted=true;break;}
  }hist.push(snapshot());if(!accepted)break;
 }return {solution:p,history:hist,terms};
}

function main(argv){
 const N=768,center=r327Meridian(N),up=quarticIntegrate(center,N,.11,N/6),
  source=coastControl(up,N,[.196171875,0,0],65),ch=source.coeff,
  d=capDesign(ch,{D:1,input:source,neg:1,decay:8,modes:6,bands:7,K:5}).d,
  lift=boundaryLift(ch,d),data=fullBoundary(ch,d.C),dct=boundaryData(ch,d,384,130),
  hash=a=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(a).buffer)).digest('hex');
 const diff=Math.max(...dct.map((r,i)=>Math.max(...r.map((v,j)=>Math.abs(v-data[i][j])))));
 if(diff>2e-13)throw Error('Product and DCT traces differ');
 console.log(JSON.stringify({stage:'complete-Cauchy-input',N,left:hash(ch.flatMap(q=>q.c)),lift:hash(lift.flat()),modes:lift.length,cosineCheck:diff}));
 let p=null,first=null;for(const [M,J,na,steps,cg] of [[7,8,139,7,45],[12,11,151,8,60],[18,14,159,8,70]]){
  p=solveCauchy(d,lift,M,J,p,{na,steps,cg});if(!first)first=p;
  const z=ellRim(physicalState(p),144,384,64,null,144),tr=weightedTraces(ch,z.co,d.C,512);
  console.log(JSON.stringify({stage:'same-metric-complete-Cauchy',M,J,na,accepted:p.history.length,state:hash(p.x),gram:z.gram,
    scalar:p.scalarMax,rms:p.scalarRMS,formK:p.curvatureForm,cauchy:tr.coefficientL1Derivatives,positionVelocity:tr.physicalPositionVelocityMax}));}
 if(argv.includes('--design')){const out=metricDesign(d,ch,{M:8,J:9,na:137,epochs:5,initial:first});
  console.log(JSON.stringify({stage:'metric-design',terms:out.terms,history:out.history,state:hash(out.solution.x)}));}
}
module.exports={fullBoundary,boundaryLift,shapeJet,cauchyGrid,solveCauchy,physicalState,physicalResidual,metricDesign};
if(require.main===module)main(process.argv.slice(2));
