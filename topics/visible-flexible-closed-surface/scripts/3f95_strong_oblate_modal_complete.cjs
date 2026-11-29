#!/usr/bin/env node
'use strict';

const crypto=require('node:crypto');
const native=require('./3f95_strong_oblate_native.cjs');
const mouth=require('./3f95_strong_oblate_mouth.cjs');
const {ellgeom,ellipseDirs}=mouth;
function scalarGrid(d,beta,M,J,ts,na){
 const K=beta.length,maxM=Math.max(M,K),nm=M+1,n=nm*J;
 const cosine=Array.from({length:na},(_,j)=>Float64Array.from({length:maxM+1},(_,m)=>Math.cos(m*Math.PI*j/(na-1)))),
 sine=Array.from({length:na},(_,j)=>Float64Array.from({length:maxM+1},(_,m)=>Math.sin(m*Math.PI*j/(na-1)))),
 rings=ts.map(t=>{const geo=ellgeom(t,d),B=Array.from({length:nm},(_,m)=>ellipseDirs(t,m,J,false,geo)),
 base=Array.from({length:na},()=>new Float64Array(6));
 for(let m=1;m<=K;m++){const v=ellipseDirs(t,m,J,true,geo)[0];for(let j=0;j<na;j++)for(let k=0;k<6;k++)base[j][k]+=beta[m-1]*v[k]*(k===2||k===4?sine[j][m]:cosine[j][m]);}
 return {t,geo,B,base};});
 return {d,M,J,n,nm,na,nr:ts.length,cosine,sine,rings};
}
function jetsRing(grid,x,r){
 const {nm,J,na,cosine,sine}=grid,mode=new Float64Array(nm*6),res=r.base.map(a=>Float64Array.from(a));
 for(let m=0;m<nm;m++)for(let j=0;j<J;j++)for(let k=0;k<6;k++)mode[m*6+k]+=r.B[m][j][k]*x[m*J+j];
 for(let a=0;a<na;a++)for(let m=0;m<nm;m++)for(let k=0;k<6;k++)res[a][k]+=mode[m*6+k]*(k===2||k===4?sine[a][m]:cosine[a][m]);
 return res;
}
function momentOp(grid,x,deriv=false){
 const {rings,na,nr}=grid,rr=new Float64Array(nr*na),coef=deriv?new Float64Array(nr*na*6):null;
 let max=0,ss=0,hh=100,Kmax=0;
 for(let i=0;i<nr;i++){const r=rings[i],rows=jetsRing(grid,x,r),g=r.geo,ar0=g.ht*g.kr,az0=g.ht*g.kt;
 for(let j=0;j<na;j++){const [w,a,b,ar,au,az]=rows[j],base=2*w-2*g.g1*a-a*a-b*b,h2=g.ht**2+base;
 const v=az0*ar+ar0*az+ar*az-au*au-g.K*base,idx=i*na+j;
 rr[idx]=v;max=Math.max(max,Math.abs(v));ss+=v*v;hh=Math.min(hh,h2);
 if(h2>0){const l=(ar0+ar)/Math.sqrt(h2),n=(az0+az)/Math.sqrt(h2),m=au/Math.sqrt(h2);Kmax=Math.max(Kmax,Math.abs(n+l)*.5+Math.hypot((l-n)/2,m));}else Kmax=Infinity;
 if(deriv)coef.set([-2*g.K,2*g.K*(g.g1+a),2*g.K*b,az0+az,-2*au,ar0+ar],idx*6);}}
 return {res:rr,coef,max,rms:Math.sqrt(ss/rr.length),h2:hh,Kmax};
}
function directions(grid,coef,dx,trans=false){
 const {rings,na,nr,nm,J,n,cosine,sine}=grid,out=new Float64Array(trans?n:nr*na),mode=new Float64Array(nm*6);
 for(let i=0;i<nr;i++){const r=rings[i];mode.fill(0);
 if(trans){for(let a=0;a<na;a++){const id=i*na+a,w=dx[id];for(let m=0;m<nm;m++){const c=cosine[a][m],s=sine[a][m];for(let k=0;k<6;k++)mode[6*m+k]+=w*coef[6*id+k]*(k===2||k===4?s:c);}}
 for(let m=0;m<nm;m++)for(let j=0;j<J;j++){const b=r.B[m][j];let t=0;for(let k=0;k<6;k++)t+=b[k]*mode[m*6+k];out[m*J+j]+=t;}}
 else{for(let m=0;m<nm;m++)for(let j=0;j<J;j++){const w=dx[m*J+j],b=r.B[m][j];for(let k=0;k<6;k++)mode[m*6+k]+=w*b[k];}
 for(let a=0;a<na;a++){let val=0,idx=i*na+a;for(let m=0;m<nm;m++){const c=cosine[a][m],s=sine[a][m];for(let k=0;k<6;k++)val+=mode[6*m+k]*coef[6*idx+k]*(k===2||k===4?s:c);}out[idx]=val;}}
 }return out;
}
function precondition(grid,cf,damping){
 const {rings,nr,nm,na,J,n,cosine,sine}=grid,blocks=Array.from({length:nm},()=>new Float64Array(J*J)),mom=new Float64Array(36),v=new Float64Array(6),tmp=new Float64Array(6);
 for(let i=0;i<nr;i++)for(let m=0;m<nm;m++){mom.fill(0);
  for(let a=0;a<na;a++){const q=6*(i*na+a),c=cosine[a][m],s=sine[a][m];for(let k=0;k<6;k++)v[k]=cf[q+k]*(k===2||k===4?s:c);
   for(let k=0;k<6;k++)for(let l=0;l<6;l++)mom[k*6+l]+=v[k]*v[l];}
  const B=rings[i].B[m],H=blocks[m];for(let j=0;j<J;j++){tmp.fill(0);
   for(let k=0;k<6;k++)for(let l=0;l<6;l++)tmp[k]+=mom[k*6+l]*B[j][l];
   for(let l=0;l<=j;l++)for(let k=0;k<6;k++)H[j*J+l]+=tmp[k]*B[l][k];}}
 const diag=new Float64Array(n);
 for(let m=0;m<nm;m++){const H=blocks[m];for(let j=0;j<J;j++){const y=Math.max(1e-20,H[j*J+j]);H[j*J+j]+=damping*y;diag[m*J+j]=y*damping;}
   for(let j=0;j<J;j++)for(let l=0;l<=j;l++){let v=H[j*J+l];for(let k=0;k<l;k++)v-=H[j*J+k]*H[l*J+k];if(j===l){if(v<=0)throw Error('singular scalar preconditioner');H[j*J+l]=Math.sqrt(v);}else H[j*J+l]=v/H[l*J+l];}}
 function apply(b){const x=Float64Array.from(b);for(let m=0;m<nm;m++){const H=blocks[m],id=m*J;
  for(let j=0;j<J;j++){let v=x[id+j];for(let k=0;k<j;k++)v-=H[j*J+k]*x[id+k];x[id+j]=v/H[j*J+j];}
  for(let j=J-1;j>=0;j--){let v=x[id+j];for(let k=j+1;k<J;k++)v-=H[k*J+j]*x[id+k];x[id+j]=v/H[j*J+j];}}return x;
 }return {apply,diag};
}
function conjugate(grid,op,damping,limit=85){
 const cf=op.coef,b=directions(grid,cf,op.res,true).map(t=>-t),P=precondition(grid,cf,damping),x=new Float64Array(grid.n),r=Float64Array.from(b),z=P.apply(r),p=Float64Array.from(z);
 const dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
 let rz=dot(r,z),initial=rz,sum=0;
 for(let it=0;it<limit;it++){const jp=directions(grid,cf,p),y=directions(grid,cf,jp,true);for(let j=0;j<y.length;j++)y[j]+=P.diag[j]*p[j];const den=dot(p,y);if(!(den>0))break;
 const a=rz/den;for(let j=0;j<x.length;j++){x[j]+=a*p[j];r[j]-=a*y[j];}const z=P.apply(r),nz=dot(r,z);sum=it+1;if(nz<=initial*1e-10)break;
 const ratio=nz/rz;for(let j=0;j<p.length;j++)p[j]=z[j]+ratio*p[j];rz=nz;
 }return {x,it:sum};
}
function modalCap(d,beta,M,J,prior=null,opts={}){
 const nt=opts.nt||3*J+15,na=opts.na||2*Math.max(M,beta.length)+15,
 ts=Array.from({length:nt},(_,i)=>(1-Math.cos(Math.PI*i/(nt-1)))/2),grid=scalarGrid(d,beta,M,J,ts,na),
 ve=scalarGrid(d,beta,M,J,[0,...Array.from({length:4*J+11},(_,i)=>(i+.31)/(4*J+11)),1],na+8);
 let x=new Float64Array(grid.n);if(prior)for(let m=0;m<=Math.min(M,prior.M);m++)for(let k=0;k<Math.min(J,prior.J);k++)x[m*J+k]=prior.x[m*prior.J+k];
 let history=[];for(let it=0;it<(opts.iter||12);it++){const cur=momentOp(grid,x,true),dx=conjugate(grid,cur,opts.damp||2e-6,opts.cg||65);
  let accepted=false;for(let a of [1,.6,.3,.15,.06,.025,.01]){const q=x.map((v,i)=>v+a*dx.x[i]),v=momentOp(grid,q);if(v.rms<cur.rms*.999999&&v.h2>.008){x=q;history.push([v.rms,v.max,v.h2,v.Kmax,dx.it]);accepted=true;break;}}
  if(!accepted)break;
 }
 const v=momentOp(ve,x),mf=Math.max(M,beta.length);const full=Array((mf+1)*J).fill(0);x.forEach((v,i)=>full[i]=v);
 return {d,amount:beta,M:mf,solveM:M,J,x:full,hist:history,err:v.max,rms:v.rms,mH:v.h2,fieldCurvature:v.Kmax};
}
function main(argv){
 const pos=argv.indexOf('--controls'),K=pos<0?20:Number(argv[pos+1]),N=768;
 if(!Number.isInteger(K)||K<5||K>64)throw Error('Prescribe between 5 and 64 physical harmonics');
 const core=native.r327Meridian(N);
 const join=native.quarticIntegrate(core,N,.11,N/6);
 const inlet=native.coastControl(join,N,[.196171875,0,0],65);
 // The reference depends on the mean of rho, not on the number of
 // prescribed nonzero modes. It is identical to the published oblate pilot.
 const ref=mouth.capDesign(inlet.coeff,{D:1,input:inlet,neg:1,decay:8,modes:6,bands:7,K:5});
 const d=ref.d,beta=mouth.boundaryData(inlet.coeff,d,256,K).slice(1).map(q=>q[0]);
 const hash=a=>crypto.createHash('sha256').update(Buffer.from(Float64Array.from(a).buffer)).digest('hex');
 const left=hash(inlet.coeff.flatMap(q=>q.c));let previous=null;
 const basic=[[7,9,9,45],[12,12,10,60],[20,16,12,85]];
 if(argv.includes('--deep'))basic.push([28,19,10,100],[36,22,10,100]);
 for(const [M,J,iter,cg] of basic){
  // Recompute each of the first three levels from zero. Only the two
  // additional matrix-free levels use the previous converged position seed.
  const prior=M>20?previous:null,p=modalCap(d,beta,M,J,prior,{iter,cg}),n=M>20?120:104,nr=M>20?288:240,
        rings=M>20?48:40,physical=mouth.ellRim(p,n,nr,rings),tr=mouth.weightedTraces(inlet.coeff,physical.co,d.C);
  const common=mouth.ellRim(p,144,384,64,null,144),rim35=common.co.slice(0,36);
  console.log(JSON.stringify({stage:'full-fixed-Dirichlet-scalar',N,K,M,J,leftSHA:left,
   fixedDirichletSHA:hash(beta),stateSHA:hash(p.x),rimSHA:hash(rim35.flat(3)),completeRimSHA:hash(common.co.flat(3)),
   accepted:p.hist.length,scalarMax:p.err,scalarRMS:p.rms,minimumSquaredSupport:p.mH,
   curvatureFromForms:p.fieldCurvature,physicalGram:physical.gram,physicalSample:[rings+1,n+1],
   commonGram:common.gram,commonMaterialSample:[65,145],commonRim35:mouth.weightedTraces(inlet.coeff,rim35,d.C),completeRim:mouth.weightedTraces(inlet.coeff,common.co,d.C,512),
   originalSampleRim35:tr,finalNewton:p.hist.at(-1)||null}));previous=p;
 }
}
module.exports={scalarGrid,momentOp,directions,precondition,conjugate,modalCap};
if(require.main===module)main(process.argv.slice(2));
