'use strict';
const V=require('./c2_polarized_continuation'),Q=require('./c2_polarized_quadratic_rotation'),R=require('./c2_polarized_radius');
const pi=Math.PI,dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
function price(w,n,qcount=12,ph=pi/2,sol=null){
 const g=sol||Q.solve(w,n),terms=[0,0],mass=[0,0],parts=[[0,0],[0,0],[0,0],[0,0]],largest=[0,0];let pAt=[];
 for(let i=1;i<g.N-1;i++){const t=g.g[i],z=g.z[i],d=(g.z[i+1]-g.z[i-1])/2,p=t.dir*t.p/t.w,v=-t.K/(t.r*t.w**3),psi=t.B,psip=t.dir*t.T,model={...t,zbias:t.dir>0?0:g.m.w.H},force=[[0,0,0],[0,0,0]];
 for(let j=0;j<qcount;j++){const q=pi*j/qcount,c=Math.cos(2*q),s=Math.sin(2*q),a=R.geom(model,1,q-ph/2,1),b=R.geom(model,0,q,1),s1=a.U.map((x,i)=>(x-b.U[i])/t.w),q1=a.W.map((x,i)=>x-b.W[i]),y=Q.profile(g,i,q,ph),sz=y[1].map(x=>x/t.w),sq=y[2],zz=-2*dot(s1,sz),zq=-dot(s1,sq)-dot(q1,sz),qq=-2*dot(q1,sq),f=2/qcount;
 force[0][0]+=f*c*qq/(2*t.r);force[0][1]+=f*c*zz/2;force[0][2]+=f*s*zq;
 force[1][0]+=f*s*qq/(2*t.r);force[1][1]+=f*s*zz/2;force[1][2]-=f*c*zq;}
 for(let h=0;h<2;h++){const [a,b,l]=force[h],FF=2*v*psi*a+2*b*psi/t.r+(p*psi/(t.r*t.r)-psip/t.r)*l;terms[h]+=d*FF;mass[h]+=d*Math.abs(FF);parts[Math.min(3,Math.floor(i/n))][h]+=d*FF;if(Math.abs(FF)>largest[h]){largest[h]=Math.abs(FF);pAt[h]=t.s;}}
 }
 return {n,qcount,ph,terms,mass,parts,largest,pAt};
}
module.exports={price};if(require.main===module){for(const n of [60,120,240]){const d=Q.solve(V.word,n);for(let a of [1/8,1/4,3/8,1/2])console.log(JSON.stringify(price(V.word,n,20,pi*a,d)));}}