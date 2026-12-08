'use strict';
const {solve}=require('./positive_polar_dirichlet'),{world}=require('./squared_radius_cap_world'),{response}=require('./positive_polar_seed'),{FFT}=require('../r389_receiver_core');
const T=2*Math.PI,dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),ss=[0,1,0,2,1,0],qs=[0,0,1,0,1,2],cs=(v,c,s)=>[c*v[0]+s*v[1],-s*v[0]+c*v[1],v[2]];
function run(g,front,{M=140,J=12,Q=128,smooth=0,width=.52,originZ=0,zShift=0}={},collect=null){
 const {cut,pole:tip}=g,F=front.Q,raw=Array.from({length:F},(_,i)=>{const k=12*i;return(front.v[k]**2+front.v[k+1]**2+(front.v[k+2]-originZ)**2)/2;});
 const wb=smooth?Array.from({length:F},()=>0):raw;if(smooth)for(let j=0;j<=F/4;j++){const a=raw.reduce((s,y,i)=>s+y*Math.cos(T*2*j*i/F),0)*(j&&j!==F/4?2:1)/F*Math.exp(-((j/smooth)**6));if(Math.abs(a)>1e-16)for(let i=0;i<F;i++)wb[i]+=a*Math.cos(T*2*j*i/F);}
 const E=Array.from({length:Q},(_,j)=>{const k=12*j*F/Q,a=z=>front.v.slice(k+z,k+z+3);return{X:a(0),U:a(3),T:a(6),N:a(9).map(x=>-x)};});
 const r=solve(g.at,cut,tip,wb,M,J,Q,[.08,.18,.32,.48,.65,.81,.92,1]);if(r.portion<1)return{cut,tip,M,J,Q,width,smooth,portion:r.portion,last:r.hist.at(-1)};const rs=[],xyz=world(g.at,cut,tip,wb,r.field,{Q,sub:2,trueRim:E.map(e=>({...e,X:[e.X[0],e.X[1],e.X[2]-originZ]})),collect:v=>rs.push({...v,X:v.X.map(f=>[f[0],f[1],f[2]+originZ+zShift])})});delete xyz.edge;
 const dm=r.slopes.at(-1).map((a,i)=>a-dot([E[i].X[0],E[i].X[1],E[i].X[2]-originZ],E[i].U)),edge=rs.at(-1),z=g.at(cut),diff=Array.from({length:3},()=>[]),gap=[0,0,0],spectrum=[],fft=new FFT(Q);
 for(let i=0;i<Q;i++){const k=i*F/Q,e=(z.K+front.m[k]**2)/front.n[k],N=E[i].N.map(x=>-x),hard=[E[i].X,E[i].U,N.map(x=>x*e)],soft=[edge.X[i],edge.U[i],edge.A[i]];
 for(let j=0;j<3;j++){const v=hard[j].map((a,l)=>a-soft[j][l]);diff[j].push(v);gap[j]=Math.max(gap[j],Math.hypot(...v));}}
 const bands=[[0,3,width],[4,7,.83*width],[8,15,.59*width],[16,31,.41*width],[32,Q/2,.30*width]];
 for(const [lo,hi,w] of bands){const group=diff.map(arr=>Array.from({length:3},(_,d)=>Array.from({length:Q/4+1},()=>[0,0,0])));for(let j=0;j<3;j++){const arr=diff[j];for(let k=lo;k<=Math.min(Q/2,hi);k++){const co=[0,0,0],si=[0,0,0],a=(k===0||2*k===Q?1:2)/Q;for(let i=0;i<Q;i++){const phi=T*k*i/Q,c=Math.cos(phi)*a,s=Math.sin(phi)*a;for(let l=0;l<3;l++){co[l]+=arr[i][l]*c;si[l]+=arr[i][l]*s;}}
 for(let d=0;d<=2;d++)for(let i=0;i<=Q/4;i++){const phi=T*k*i/Q+d*Math.PI/2,c=k**d*Math.cos(phi),s=k**d*Math.sin(phi);for(let l=0;l<3;l++)group[j][d][i][l]+=c*co[l]+s*si[l];}}}spectrum.push([w,group]);}
 const polys=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]],coef=(p,u,d)=>p.reduce((s,a,k)=>k<d?s:s+a*(d===2?k*(k-1):d===1?k:1)*u**(k-d),0),gs=[];
 for(const v of rs.reverse()){const t=v.t,rad=v.r,pts=[];for(let i=0;i<=Q/4;i++){const q=T*i/Q,c=Math.cos(q),s=Math.sin(q),a=[v.X[i],v.U[i],v.Vcols.map(c=>c[i]),v.A[i],v.Bcols.map(c=>c[i]),v.Ccols.map(c=>c[i])].map(z=>Array.from(z));
 for(const [w,D] of spectrum){const u=(t-cut)/w;if(u>=1)continue;for(let j=0;j<3;j++)for(let b=0;b<6;b++){const sc=coef(polys[j],u,ss[b])*w**(j-ss[b])*rad**-qs[b];for(let l=0;l<3;l++)a[b][l]+=sc*D[j][qs[b]][i][l];}}
 pts.push({w:(i===0||i===Q/4)?.5:1,base:a.map(v=>cs(v,c,s))});}gs.push({s:t,r:rad,pts});}
 const d={Q,gs,release:cut,blendFinish:cut+width,base:{hardD:front.budget.hardD,hardS:front.budget.net,world:{Gpre:front.budget.allG,Cpre:front.budget.C,D:1,waistMark:g.shape.A-g.shape.B}}};
 const ref=response(g.at,cut,tip,wb,M,J,6*J+2).G[0],height=Math.sqrt(2*(ref.w+r.field[0][0])),dt=(tip-cut)/M,d2=j=>{const f=r.field[j];return(-2*f[2]+32*f[1]-30*f[0])/(12*dt*dt);};
 const pole={height:height+originZ+zShift,acc0:(-ref.z*Math.sqrt(ref.K)+d2(0))/height,acc2:d2(1)/height};if(collect)collect(d,pole);
 return{cut,tip,M,J,Q,width,smooth,originZ,zShift,axisRim:[0,Q/4].map(i=>[E[i].X,edge.X[i],E[i].U,edge.U[i]]),meanHeightMismatch:diff[0].reduce((s,v)=>s+v[2]/Q,0),portion:r.portion,wbChange:Math.max(...wb.map((v,i)=>Math.abs(v-raw[i]))),maxNeumann:Math.max(...dm.map(Math.abs)),dSlope:[0,1,2,3,4].map(k=>dm.reduce((s,v,i)=>s+v*Math.cos(T*2*k*i/Q),0)*(k?2:1)/Q),seam:xyz.seam,gap,capG:xyz.maxG,capC:xyz.maxC,capSupportAboutOffset:xyz.minSupport,cap2RAboutOffset:xyz.maxD,cap2R:Math.max(2*Math.abs(pole.height),...rs.map(s=>s.X.reduce((a,p)=>Math.max(a,2*Math.hypot(...p)),0))),ellipticity:r.hist.at(-1).lowB,fullScalar:r.hist.at(-1).raw,pole};}
module.exports={run};
