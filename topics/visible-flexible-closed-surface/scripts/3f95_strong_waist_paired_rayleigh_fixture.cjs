'use strict';
const dot=(x,y)=>x.reduce((s,v,j)=>s+v*y[j],0),plus=(x,y,a)=>x.map((v,j)=>v+a*y[j]);
function values(V,U,v,u){
 const A=dot(V,V),B=dot(V,U),C=dot(U,U),E=dot(v,v),F=dot(v,u),G=dot(u,u),det=E*G-F*F;
 const rt=Math.sqrt(E),st=Math.sqrt(det/E),i=1/rt,j=-F/(rt*rt*st),k=1/st;
 const p=i*i*A,r=i*(j*A+k*B),s=j*j*A+2*j*k*B+k*k*C;
 const angle=.5*Math.atan2(2*r,p-s),ca=Math.cos(angle),si=Math.sin(angle);
 return [[-si,ca],[ca,si]].map(([a,b])=>{const x=i*a+j*b,y=k*b;return{x,y,lambda:A*x*x+2*B*x*y+C*y*y-1};});
}
function test(){
 let seed=11;function rand(){seed=(1664525*seed+1013904223)>>>0;return (seed/4294967296-.5)*.8;}
 let absolute=0,relative=0,h=3e-6;for(let z=0;z<128;z++){
 let rows=Array.from({length:8},(_,i)=>[0,0,0].map((_,j)=>rand()+((i<4&&i%2===j)?1:0)));
 const [V,U,v,u,dV,dU,dv,du]=rows;
 const lv=values(V,U,v,u),f=t=>values(plus(V,dV,t),plus(U,dU,t),plus(v,dv,t),plus(u,du,t));
 const a=f(h),b=f(-h);
 for(let i=0;i<2;i++){const {x,y,lambda}=lv[i],sum=(V,U)=>V.map((w,j)=>w*x+U[j]*y);
 const delta=2*dot(sum(V,U),sum(dV,dU))-2*(1+lambda)*dot(sum(v,u),sum(dv,du));
 const fd=(a[i].lambda-b[i].lambda)/(2*h);
 absolute=Math.max(absolute,Math.abs(fd-delta));relative=Math.max(relative,Math.abs(fd-delta)/(1+Math.abs(delta)));}}
 if(relative>3e-8)throw Error('paired physical Rayleigh derivative failure');return{cases:256,absolute,relative,h};}
module.exports={values,test};