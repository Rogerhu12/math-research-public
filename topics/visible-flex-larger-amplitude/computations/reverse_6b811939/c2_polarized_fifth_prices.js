'use strict';
const R=require('./c2_polarized_radius'),A=require('./c2_polarized_amplitude_price'),C=require('./c2_polarized_amplitude_cubic'),Q=require('./c2_polarized_amplitude_quartic');
const pi=Math.PI,dot=(a,b)=>a.reduce((z,t,k)=>z+t*b[k],0),sum=(arr,i)=>[0,1,2].map(k=>arr.reduce((s,y)=>s+y[i][k],0));
function price(w,n,nq=24){const z=Q.solve(w,n),{a,D,quart}=z,out=[0,0],abs=[0,0],sections=[[0,0],[0,0],[0,0],[0,0]];
 for(let i=1;i<a.N-1;i++){const t=a.g[i],ww=t.w,p=t.dir*t.p/ww,v=-t.K/(t.r*ww**3),psi=t.B,dt=t.dir*t.T,dz=(a.z[i+1]-a.z[i-1])/2,model={...t,zbias:t.dir>0?0:a.m.w.H},js=[[0,0,0],[0,0,0]];
 for(let k=0;k<nq;k++){let angle=pi*k/nq,co=Math.cos(2*angle),sn=Math.sin(2*angle),a1=R.geom(model,1,angle,1),s0=R.geom(model,0,angle,1),as=a1.U.map((v,j)=>v-s0.U[j]),aq=a1.W.map((v,j)=>v-s0.W[j]),c=A.field(a,i,angle),d=D.map(h=>C.field(h,i,angle)),qr=quart.map(ks=>ks.map(h=>C.field(h,i,angle))),ds=sum(d,1),dq=sum(d,2);
 for(let m=0;m<2;m++){const vs=sum(qr[m],1),vq=sum(qr[m],2),rr=js[m];rr[0]-=2*co/(nq*t.r)*(dot(aq,vq)+(m?0:dot(c[2],dq)));
 rr[1]-=2*co/(nq*ww*ww)*(dot(as,vs)+(m?0:dot(c[1],ds)));rr[2]-=2*sn/(nq*ww)*(dot(as,vq)+dot(aq,vs)+(m?0:dot(c[1],dq)+dot(c[2],ds)));}
 }
 js.forEach((r,j)=>{const f=dz*(2*v*psi*r[0]+2*psi*r[1]/t.r+(p*psi/(t.r*t.r)-dt/t.r)*r[2]);out[j]+=f;abs[j]+=Math.abs(f);sections[Math.min(3,Math.floor(i/n))][j]+=f;});}
 return {n,nq,price:out,abs,sections,weighted:out.map(x=>x*w.b**5)};}
module.exports={price};