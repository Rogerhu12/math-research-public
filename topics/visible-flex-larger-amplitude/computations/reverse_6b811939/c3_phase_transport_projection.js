'use strict';
// Numerical pointwise projection for a transported common material field A.
// The normalization is held at the original form during this screen.
// Integrability of the six gradient components is imposed later by the B-splines.
const T=require('./c3_coherent_transport_movie'),D=require('./c3_direct_geometric_phase');
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function project(A,r){const work=A.map(a=>Float64Array.from(a)),orth=[],norm=work.map(v=>Math.sqrt(dot(v,v))),pivot=[],sc=Math.max(1e-30,...norm);let min=Infinity;for(let k=0;k<work.length;k++){let ix=0,m=0;for(let j=0;j<work.length;j++){const z=dot(work[j],work[j]);if(z>m){m=z;ix=j;}}if(Math.sqrt(m)<sc*1e-9)break;min=Math.min(min,Math.sqrt(m)/sc);const v=work[ix].map(x=>x/Math.sqrt(m));orth.push(v);pivot.push(ix);for(const w of work)for(let twice=0;twice<2;twice++){const p=dot(w,v);for(let j=0;j<w.length;j++)w[j]-=p*v[j];}}const y=Float64Array.from(r);for(const v of orth){const p=dot(v,y);for(let j=0;j<y.length;j++)y[j]-=p*v[j];}return {rank:orth.length,pivotRatio:min,remaining:Array.from(y),rms:Math.sqrt(dot(y,y)/r.length),max:Math.max(...y.map(Math.abs))};}
function whiten(g,e,f,k){const [E,F,G]=g,d=E*G-F*F,a=e/E;return [a,Math.SQRT2*(f-F*a)/Math.sqrt(d),(E*k-2*F*f+F*F*a)/d];}
function select(b,geom,{N=21,Q=16,nt=8,lambdas=[-3,-2.5,-2,-1.5,-1,-.5,0,.5,1,1.5,2,2.5,3]}={}){
 const stats=lambdas.map(lambda=>({lambda,sq:0,raw:0,max:0,rank:{}}));let count=0;
 for(const s of T.radialGrid(b,N)){const c=D.clock(geom,s);for(let j=0;j<Q;j++){const p=2*Math.PI*j/(3*Q),Y=c.at(p).v,U=Y.U,V=Y.V,g=Y.g,ph=[];const rv=[];
 for(let k=1;k<=nt;k++){const h=Math.PI*k/(3*nt),z=c.at(p+h).v;ph.push({h,z});rv.push(...whiten(g,z.g[0]-g[0],z.g[1]-g[1],z.g[2]-g[2]));}
 for(const a of stats){const A=Array.from({length:6},()=>[]);for(const {h,z} of ph){const u=T.rot(z.U,-h*a.lambda),v=T.rot(z.V,-h*a.lambda);for(let i=0;i<3;i++){const du=u[i]-U[i],dv=v[i]-V[i];A[i].push(...whiten(g,2*du,dv,0));A[3+i].push(...whiten(g,0,du,2*dv));}}const out=project(A,rv);a.sq+=out.remaining.reduce((t,x)=>t+x*x,0);a.raw+=rv.reduce((t,x)=>t+x*x,0);a.max=Math.max(a.max,out.max);a.rank[out.rank]=(a.rank[out.rank]||0)+1;}count+=rv.length;}}
 const choices=stats.map(({lambda,sq,raw,max,rank})=>({lambda,rms:Math.sqrt(sq/count),fraction:Math.sqrt(sq/raw),max,rank}));
 return {N,Q,nt,count,choices,best:choices.reduce((a,b)=>a.rms<=b.rms?a:b)};}
module.exports={select};