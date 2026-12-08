'use strict';
const R=require('./coherent_d2_strip');
function angular(q){const c=Math.cos(q),s=Math.sin(q),u=-s;
 const H=(5*c**3-3*c**5)/2,Hp=7.5*c*c*(1-c*c),Hpp=15*c-30*c**3;
 const Z=c**4*(3-2*c*c),Zp=12*c**3*(1-c*c),Zpp=36*c*c-60*c**4;
 return [[H,Hp*u,Hpp*u*u-Hp*c],[Z,Zp*u,Zpp*u*u-Zp*c],[s*c**4,c**5-4*s*s*c**3,-13*s*c**4+12*s**3*c*c]];}
const sd=[0,1,0,2,1,0],qd=[0,0,1,0,1,2];
function patch(strip,g,{full=.041,end=.44,sub=32}={}){
 const t0=strip.lo,t1=t0+full,te=t0+end,nodes=Array.from({length:sub+1},(_,i)=>t0+full*i/sub),zero=[0,0,0];let denom=Infinity,last=null;
 function geometry(t,k){if(!last||last.t!==t)last={t,at:strip.prepare(t),g:g.at(t),cache:[]};if(last.cache[k])return last.cache[k];const q=k*Math.PI/2,op=last.at,G=last.g,A=op(q,0,2);
 const radial=v=>[v[k],v[2]],angularV=v=>k?-v[0]:v[1];const z={G,normal:radial(A),pos:radial(op(q,0,0)),u:radial(op(q,1,0)),v:radial(op(q,2,0)),tan:[0,1,2].map(j=>angularV(op(q,j,1)))};last.cache[k]=z;return z;}
 function rate(t,k,y){const {G,normal}=geometry(t,k),c=Math.cos(y[2]),s=Math.sin(y[2]),n=-s*normal[0]+c*normal[1];denom=Math.min(denom,n);if(n<=1e-7)throw Error('axis normal curvature vanishes');return [G.h*c,G.h*s,G.h*G.K*G.r*G.r/n];}
 function displacement(t,k,y){
 const {G,pos,u,v,tan}=geometry(t,k),[vx,vz,db]=rate(t,k,y),aa=[G.dhLog*vx-db*vz,G.dhLog*vz+db*vx];return [[y[0]-pos[0],vx-u[0],aa[0]-v[0]],[y[1]-pos[1],vz-u[1],aa[1]-v[1]],[G.r-tan[0],G.h*G.p-tan[1],G.h*G.dhLog*G.p-G.h**2*G.K*G.r-tan[2]]];}
 const cells=[];for(let k=0;k<2;k++){const Z=geometry(t0,k);let y=[...Z.pos,Math.atan2(Z.u[1],Z.u[0])],old=displacement(t0,k,y);const row=[];
  for(let i=1;i<nodes.length;i++){const x=nodes[i-1],h=nodes[i]-x,inc=(a,f)=>y.map((v,j)=>v+f*h*a[j]);const a=rate(x,k,y),b=rate(x+h/2,k,inc(a,.5)),c=rate(x+h/2,k,inc(b,.5)),d=rate(x+h,k,inc(c,1));y=y.map((v,j)=>v+h*(a[j]+2*b[j]+2*c[j]+d[j])/6);const now=displacement(nodes[i],k,y);row.push(old.map((v,j)=>R.segment(v,now[j],h)));old=now;}
  row.push(old.map(v=>R.segment(v,zero,te-t1)));cells.push(row);
 }
 function at(t){const baseline=strip.prepare(t),g0=g.at(t),dt=t<=t1?full/sub:te-t1,i=t<=t1?Math.max(0,Math.min(sub-1,Math.floor((t-t0)/dt))):sub,start=i<sub?nodes[i]:t1;
 const coeff=t>=te?null:cells.map(row=>row[i].map(p=>R.jet(p,(t-start)/dt,dt)));
 return q=>{const co=Math.cos(q),si=Math.sin(q),a1=coeff?[angular(q),angular(q-Math.PI/2)]:null;return sd.map((m,l)=>{const n=qd[l],p=baseline(q,m,n);if(coeff)for(let k=0;k<2;k++){const [H,Z,B]=a1[k],d=coeff[k],x=d[0][m]*H[n],v=d[2][m]*B[n];p[0]+=k?-v:x;p[1]+=k?x:v;p[2]+=d[1][m]*Z[n];}const ir=g0.r**-n;return [ir*(co*p[0]+si*p[1]),ir*(-si*p[0]+co*p[1]),ir*p[2]];});};}
 return {at,t0,t1,te,minDenom:denom};
}
module.exports={patch,angular};
