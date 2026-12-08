'use strict';
const S=require('./coherent_d2_strip'),C=require('./local_cartesian_rows'),P=require('./positive_polar_dirichlet'),A=require('./squared_radius_cap_world');
const dot=(a,b)=>a.reduce((s,x,k)=>s+x*b[k],0),len=a=>Math.hypot(...a),unit=a=>a.map(v=>v/len(a)),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function rim(base,g,x,cfg,t,Q){const get=S.make(base).prepare(t),z=g.at(t),edge=[],wb=[],wt=[];for(let i=0;i<Q;i++){const p=i*2*Math.PI/Q,j=Math.min(i% (Q/2),Q/2-i%(Q/2)),q=j*2*Math.PI/Q,c=Math.cos(q),s=Math.sin(q),xr=(i<=Q/4||i>=3*Q/4)?1:-1,yr=i<=Q/2?1:-1;
 const a=[get(q,0,0),get(q,1,0),get(q,0,1)].map(v=>[c*v[0]+s*v[1],-s*v[0]+c*v[1],v[2]]);
 for(const u of C.support(t,q,base.release,cfg.finish,cfg.nr,cfg.na,z.r)){const v=x[u.id];for(let k=0;k<3;k++)for(let l=0;l<3;l++)a[k][l]+=v*u.jets[k][l]*(k===2?z.r:1);}
 const [X,Ft,Xq]=a.map((v,k)=>[xr*(c*v[0]-s*v[1]),yr*(s*v[0]+c*v[1]),v[2]].map(w=>w*(k===2?xr*yr:1))),U=Ft.map(w=>w/z.h),T=unit(Xq);let N=unit(cross(U,T));if(dot(N,X)<0)N=N.map(v=>-v);
 edge.push({X,U,T,N});wb.push(dot(X,X)/2);wt.push(dot(X,Ft));}return{edge,wb,wt};}
function solve(base,g,x,cfg,tip,{cut=1.3,M=128,J=9,Q=128,edgeQ=512,sub=2,smooth=0}={},collect=null){if(edgeQ%Q)throw Error('angular budget');const e=rim(base,g,x,cfg,cut,edgeQ),metric=t=>{const z=g.at(t);return{r:z.r,rp:z.p*z.h,A:z.h,logAp:z.dhLog,K:z.K};},targets=[.22,.52,.78,1],coeff=smooth?Array.from({length:edgeQ/4+1},(_,j)=>e.wb.reduce((s,w,i)=>s+w*Math.cos(4*Math.PI*j*i/edgeQ),0)/edgeQ*(j&&4*j!==edgeQ?2:1)*Math.exp(-((j/smooth)**6))):null,wb=coeff?e.wb.map((w,i)=>coeff.reduce((s,a,j)=>s+a*Math.cos(4*Math.PI*j*i/edgeQ),0)):e.wb,out=P.solve(metric,cut,tip,wb,M,J,Q,targets),diff=out.slopes.at(-1).map((v,i)=>v-e.wt[i*edgeQ/Q]),modes=Array.from({length:Math.min(9,J+1)},(_,j)=>diff.reduce((s,v,i)=>s+v*Math.cos(4*Math.PI*j*i/Q),0)*(j?2:1)/Q);
 const cap=A.world(metric,cut,tip,wb,out.field,{Q,sub,trueRim:e.edge.filter((_,i)=>i%(edgeQ/Q)===0),collect});delete cap.edge;
 const ref=require('./positive_polar_seed').response(metric,cut,tip,wb,M,J,6*J+2).G[0],zp=Math.sqrt(2*(ref.w+out.field[0][0])),ds=(tip-cut)/M,d2=j=>{const f=out.field[j];return (-2*f[2]+32*f[1]-30*f[0])/(12*ds*ds);},pole={height:zp,acc0:(-ref.z*Math.sqrt(ref.K)+d2(0))/zp,acc2:d2(1)/zp};
 return{cut,M,J,Q,smooth,pole,boundaryChange:Math.max(...wb.map((v,i)=>Math.abs(v-e.wb[i]))),portion:out.portion,maxNeumann:Math.max(...diff.map(Math.abs)),modes,cap,scalar:out.hist.at(-1)};}
module.exports={rim,solve};
