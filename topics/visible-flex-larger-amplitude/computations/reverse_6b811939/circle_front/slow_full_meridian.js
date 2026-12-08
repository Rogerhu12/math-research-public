'use strict';
const mod=require('./material'),{segment,jet}=require('./coherent_d2_strip');
const pi=Math.PI,gate=x=>x<=0?0:x>=1?1:1/(1+Math.exp(1/x-1/(1-x)));
const cut=.5086536726266938;
function make({N=7200,peak=1.88,on=.60,rise=.19,hold=.40,fall=.22}={}){
 const shape=mod.material({alpha:1.28,upper:3,low:1.28/(.88**2*3.4),sigma:.065,width:.28,eps:.008}),omega=.88*shape.low,last=on+rise+hold+fall,h=last/N,
 v=s=>1.3*(1-1.5*gate((s-.40)/.18)),hard=s=> s<=on,add=(a,b,d)=>a.map((w,i)=>w+d*b[i]);
 function rate(s,Y){const [r,th,z]=Y,p=Math.cos(th),b=Math.sin(th),t=Y[3],w=v(s),base=-omega*Math.cos(t)*w/Math.sqrt(1-(omega*Math.sin(t))**2),u=gate((s-on)/rise),f=gate((s-on-rise-hold)/fall),ell=(1-f)*((1-u)*base+u*peak)+f*b/r;return[p,ell,b,w];}
 let y=[.88,pi/2,0,0],ended;const intervals=[];for(let i=0;i<N;i++){const s=i*h,k1=rate(s,y),k2=rate(s+h/2,add(y,k1,h/2)),k3=rate(s+h/2,add(y,k2,h/2)),k4=rate(s+h,add(y,k3,h)),next=y.map((a,j)=>a+h*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6),k5=rate(s+h,next),raw=(Y,k)=>[Y[0],Math.cos(Y[1]),-Math.sin(Y[1])*k[1]];
 intervals.push(segment(raw(y,k1),raw(next,k5),h));y=next;}const [r,a,z]=y,rho=r/Math.sin(a),pole=last+(pi-a)*rho;
 function at(s){let R,p,K;if(s>=last){const u=(pole-s)/rho;R=rho*Math.sin(u);p=-Math.cos(u);K=1/(rho*rho);}else{const i=Math.min(N-1,Math.max(0,Math.floor(s/h))),q=jet(intervals[i],(s-i*h)/h,h);R=q[0];p=q[1];K=-q[2]/R;}
 return{r:R,p,K,h:1,dhLog:0,rp:p,A:1,logAp:0,lapse:1/R,s,tau:s};}
 return{at,shape,pole,cut,last,refPoleHeight:z+rho*(1+Math.cos(a)),rho};}
module.exports={make,cut};
