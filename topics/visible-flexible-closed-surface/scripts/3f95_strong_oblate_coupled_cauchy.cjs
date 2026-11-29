#!/usr/bin/env node
'use strict';
const {anchoredJoin}=require('./3f95_strong_oblate_native.cjs');
const {coastControl}=require('./3f95_strong_oblate_native.cjs');
const {customEllipse,ellgeom,ellRim,weightedTraces}=require('./3f95_strong_oblate_mouth.cjs');
const {fullBoundary,boundaryLift,cauchyGrid,solveCauchy,physicalState,physicalResidual}=require('./3f95_strong_oblate_full_cauchy.cjs');
const {momentOp,conjugate}=require('./3f95_strong_oblate_modal_complete.cjs');
const {solveQuadratic}=require('./3f95_strong_oblate_closure.cjs');
function coupledDesign(options={}){
 const {N=768,M=7,J=8,na=137,epochs=7,coast=2,returns=2,shape=[[3,8],[5,3]],angles=72,radial=144,rings=18}=options,
  E=2+coast,R=E+returns,n=R+shape.length,cache=new Map(),nt=3*J+17,
  ts=Array.from({length:nt},(_,i)=>(1-Math.cos(Math.PI*i/(nt-1)))/2),
  stepSize=[.08,.028,...Array(coast).fill(.28),...Array(returns).fill(.22),...shape.map(()=>.018)],
  lower=[.63,.09,...Array(coast).fill(-2),...Array(returns).fill(-1.6),...shape.map(()=>-.15)],
  upper=[1.20,.37,...Array(coast).fill(2),...Array(returns).fill(1.6),...shape.map(()=>.15)];
 function input(v){const ret=v.slice(E,R),key=ret.join(',');let j=cache.get(key);if(!j){j=anchoredJoin(N,ret);cache.set(key,j);}
  const source=coastControl(j.join,N,[v[1],...v.slice(2,E)],Math.min(65,N/6-1)),ch=source.coeff,
   d=customEllipse(v[0],source.f,source.p),C=.24,bc=fullBoundary(ch,C);d.C=C;d.h=C+Math.sqrt(2*bc[0][0]-d.f*d.f)+v[0];d.c=d.h-d.b;
  const g=ellgeom(1,d),c=Math.cos(d.angle),sn=Math.sin(d.angle),w=g.ae/d.angle,
   z=(d.b+(-source.mu2/g.kt)*w**3/d.a)/(c*sn**2)*(1-c)**2/2;
  d.profile=[[2,8,z],...shape.map(([a,b],i)=>[a,b,v[R+i]*(a+b)**(a+b)/(a**a*b**b)])];
  return {d,lift:boundaryLift(ch,d),ch,K:source.maxK,W:source.minW,low:j.curvatureMin,centralK:j.km};}
 function observed(p,i){const obj=ellRim(physicalState(p),angles,radial,rings,(rs,d)=>{
  const m=physicalResidual(rs,d),res=Array.from(m.v),end=rs.at(-1),err=[0,0,0];for(let j=0;j<end.length;j++){
   const u=Math.PI*j/(3*angles),v=[0,0,0],x=[0,0,0],a=[0,0,0];
   for(const z of i.ch){const co=z.comp===1?Math.sin(z.f*u):Math.cos(z.f*u);x[z.comp]+=z.c[0]*co;v[z.comp]-=z.c[1]*co;a[z.comp]+=z.c[2]*co;}
   const y=end[j];for(let k=0;k<3;k++){const delta=[y[k]-x[k],y[k+3]-v[k],y[12]*y[k+9]-a[k]];for(let q=0;q<3;q++)err[q]=Math.max(err[q],Math.abs(delta[q]));
    res.push(2*delta[0],.65*delta[1],.045*delta[2]);}}
  return {peak:m.peak,err,res,rms:Math.hypot(...res)/Math.sqrt(res.length)};});
  const form=momentOp(cauchyGrid(i.d,i.lift,M,J,ts,na),p.x);
  obj.guards=[8.7-form.Kmax,8.7-i.K,i.W-.115,i.low-.44,8.7-i.centralK,form.h2-.012];
  obj.formK=form.Kmax;return obj;}
 function field(ing,x){return {M,J,d:ing.d,lift:ing.lift,x:Array.from(x)};}
 let v=options.start||[1,.196171875,...Array(n-2).fill(0)],i=input(v),
  p=solveCauchy(i.d,i.lift,M,J,null,{nt,na,steps:7,cg:55}),b=observed(p,i),history=[];
 const snap=()=>({v:[...v],gram:b.peak,rms:b.rms,seam:b.err,scalar:p.scalarRMS,K:b.formK,sourceK:i.K});history.push(snap());
 for(let it=0;it<epochs;it++){const G=cauchyGrid(i.d,i.lift,M,J,ts,na),op=momentOp(G,p.x,true),dxs=[],cols=[],cons=[];
  for(let j=0;j<n;j++){const vv=v.slice(),eps=stepSize[j]*.005;vv[j]+=eps;const a=input(vv),T=cauchyGrid(a.d,a.lift,M,J,ts,na),
   trial=momentOp(T,p.x),res=trial.res.map((e,k)=>e-op.res[k]),dx=conjugate(G,{coef:op.coef,res},8e-6,45).x,
   w=observed(field(a,p.x.map((z,k)=>z+dx[k])),a);dxs.push(dx.map(z=>z/eps));cols.push(w.res.map((x,k)=>(x-b.res[k])/eps));cons.push(w.guards.map((x,k)=>(x-b.guards[k])/eps));}
  const H=new Float64Array(n*n),g=new Float64Array(n);for(let j=0;j<n;j++){for(let k=0;k<b.res.length;k++){
   const y=cols[j][k];g[j]-=y*b.res[k];for(let l=0;l<=j;l++)H[j*n+l]+=y*cols[l][k];}H[j*n+j]+=(.002/stepSize[j])**2;}
  const cc=b.guards.map((a,k)=>({a:cons.map(c=>c[k]),r:-.85*a})).filter(c=>Math.hypot(...c.a)>1e-9);
  for(let j=0;j<n;j++){const a=Array(n).fill(0);a[j]=1;cc.push({a,r:Math.max(lower[j]-v[j],-stepSize[j])},{a:a.map(x=>-x),r:Math.max(v[j]-upper[j],-stepSize[j])});}
  const dx=solveQuadratic(H,g,cc);let accepted=false;for(const step of [1,.5,.25,.1,.035]){
   const vn=v.map((x,j)=>x+step*dx[j]);if(vn.some((x,j)=>x<lower[j]-1e-7||x>upper[j]+1e-7))continue;
   const a=input(vn),seed=field(a,p.x.map((x,k)=>x+step*dx.reduce((s,y,j)=>s+y*dxs[j][k],0))),
    pp=solveCauchy(a.d,a.lift,M,J,seed,{nt,na,steps:5,cg:55}),bb=observed(pp,a);
   if(bb.rms<b.rms*.99995&&bb.peak<b.peak*1.04&&bb.guards.every(x=>x>0)){v=vn;i=a;p=pp;b=bb;accepted=true;break;}}
  history.push(snap());if(!accepted)break;}
 return {history,solution:p,ch:i.ch};
}

if(require.main===module){const fit=coupledDesign({N:768,M:7,J:8,epochs:7});
 console.log(JSON.stringify({stage:'joint-inlet-metric-design',trajectory:fit.history}));
 let p=fit.solution;for(const [M,J,na] of [[7,8,0],[12,11,151],[18,14,165],[25,17,175]]){
  if(na)p=solveCauchy(p.d,p.lift,M,J,p,{na,steps:8,cg:75});const v=ellRim(physicalState(p),144,384,64,null,144);
  console.log(JSON.stringify({stage:'same-design-independent',M,J,scalarRMS:p.scalarRMS,gram:v.gram,
    reconstructedFormCurvature:v.maxAbsK,trace:weightedTraces(fit.ch,v.co,p.d.C,512)}));}}
