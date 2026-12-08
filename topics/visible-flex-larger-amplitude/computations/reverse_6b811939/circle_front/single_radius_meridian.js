'use strict';
function quintic(y,z,h){const a=y[0],b=h*y[1],c=h*h*y[2]/2,A=(z[0]-a)-b-c,B=h*z[1]-b-2*c,C=h*h*z[2]-2*c;return [a,b,c,10*A-4*B+C/2,-15*A+7*B-C,6*A-3*B+C/2];}
function evaluate(co,t,h){let a=0,b=0,c=0;for(let j=co.length-1;j>=0;j--){c=c*t+2*b;b=b*t+a;a=a*t+co[j];}return[a,b/h,c/(h*h)];}
function step(t,h){if(t<=0||t>=1)return[t<=0?0:1,0,0];const a=Math.exp(-1/t),b=Math.exp(-1/(1-t)),w=a/(a+b);if(w===0||w===1)return[w,0,0];const f=t**-2+(1-t)**-2,g=-2/t**3+2/(1-t)**3;return[w,w*(1-w)*f/h,w*(1-w)*((1-2*w)*f*f+g)/(h*h)];}
function mix(a,b,e){const x=b[0]-a[0],d=b[1]-a[1];return[a[0]+e[0]*x,a[1]+e[0]*d+e[1]*x,a[2]+e[0]*(b[2]-a[2])+2*e[1]*d+e[2]*x];}
function create(seed,{N=3072,tip,kSphere,omega=.88*(1.28/(.88*.88*3.4)),waist=.88,firstC=3.4,first=.045,firstWidth=.008,capGap=.014,capWidth=.004,overlap=.16}){
 if(!(N>=100&&Number.isInteger(N)&&kSphere>0&&overlap>0&&overlap<.5&&tip>first+firstWidth+capGap+capWidth))throw Error('invalid meridian dimensions');
 const max=tip-(capGap-capWidth)/2,ds=max/N,raw=Array.from({length:N+1},(_,i)=>seed.at(i*ds)),Y=raw.map(v=>Math.log(v.h)),field=[],poly=[],k=Math.sqrt(kSphere);
 const left=t=>[[waist+omega*(1-Math.cos(firstC*t))/firstC,omega*Math.sin(firstC*t),omega*firstC*Math.cos(firstC*t)],[0,0,0]],right=t=>{const u=k*(tip-t),r=Math.sin(u)/k;return[[r,-Math.cos(u),-kSphere*r],[0,0,0]];};
 for(let i=0;i<=N;i++){const g=raw[i],dl=g.dhLog??(i===0||i===N?0:(Y[i+1]-Y[i-1])/(2*ds)),dd=i>1&&i<N-1?(-Y[i+2]+16*Y[i+1]-30*Y[i]+16*Y[i-1]-Y[i-2])/(12*ds*ds):0;field.push([[g.r,g.h*g.p,g.h*dl*g.p-g.h*g.h*g.K*g.r],[Y[i],dl,dd]]);}
 let positiveLower=Infinity;for(let i=0;i<N;i++){const v=field[i].map((row,j)=>quintic(row,field[i+1][j],ds));poly.push(v);const lo=v[0][0]-v[0].slice(1).reduce((a,x,j)=>a+Math.abs(x)*(1+overlap)**(j+1),0);positiveLower=Math.min(positiveLower,lo);}
 if(!(positiveLower>0))throw Error('radius positivity check failed');
 function rawJet(t){const s=t/ds,i=Math.max(0,Math.min(N-1,Math.floor(s))),j=Math.round(s),at=v=>poly[v].map(row=>evaluate(row,s-v,ds));if(j<=0||j>=N||Math.abs(s-j)>=overlap)return at(i);const e=step((s-j+overlap)/(2*overlap),2*overlap*ds),a=at(j-1),b=at(j);return a.map((z,k)=>mix(z,b[k],e));}
 function at(t){if(!(t>=0&&t<=tip))throw Error('outside meridian');let v;if(t<=first)v=left(t);else if(t>=tip-capGap+capWidth)v=right(t);else{v=rawJet(t);if(t<first+firstWidth){const e=step((t-first)/firstWidth,firstWidth),old=left(t);v=old.map((z,j)=>mix(z,v[j],e));}else if(t>tip-capGap){const e=step((t-tip+capGap)/capWidth,capWidth),old=right(t);v=v.map((z,j)=>mix(z,old[j],e));}}
 const [[r,rp,rpp],[a,ap]]=v,h=Math.exp(a);return{r,h,p:rp/h,K:t>=tip-capGap+capWidth?kSphere:(ap*rp-rpp)/(h*h*r),dhLog:ap};}
 return {at,positiveLower,tip,optical(w){let sum=0,last=0;for(let j=0;j<N;j++){const t=(j+.5)*ds,z=at(t);if(z.K>=0)return{A:sum,first:t,previous:last};if(Math.abs(z.p)>=w)return{A:Infinity,first:t};sum+=ds*z.h*Math.sqrt(-z.K)/Math.sqrt(w*w-z.p*z.p);last=t;}return{A:sum,first:Infinity};}};}
module.exports={create};