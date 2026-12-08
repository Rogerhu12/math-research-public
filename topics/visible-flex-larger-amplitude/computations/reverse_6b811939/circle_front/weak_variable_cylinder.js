'use strict';
const {segment,jet}=require('./coherent_d2_strip'),{capJet,defaults}=require('./weak_variable_cold_boundary'),{rim}=require('./explicit_flexible_cap'),{rise}=require('./weak_variable_smooth_radius');
const P=Math.PI/2,TAU=4*P;
const gNodes=[.09501250983763744,.2816035507792589,.4580167776572274,.6178762444026438,.755404408355003,.8656312023878318,.9445750230732326,.9894009349916499],gWeights=[.1894506104550685,.1826034150449236,.16915651939500254,.14959598881657673,.12462897125553387,.09515851168249278,.06225352393864789,.027152459411754096];
function gauss(a,b,f){if(b<=a)return 0;let z=0;for(let j=0;j<8;j++){const c=gNodes[j]*(b-a)/2,m=(a+b)/2;z+=gWeights[j]*(f(m+c)+f(m-c));}return z*(b-a)/2;}
const S=t=>t<=0?0:t>=1?1:t**3*(10+t*(-15+6*t)),I=t=>t<=0?0:t>=1?t-.5:t**4*(2.5+t*(-3+t));
function waist({radius=.47,rhoLo=.20,rhoHi=3.5,d=.017,eps=.005}={}){
 const theta=P*(rhoHi-radius)/(rhoHi-rhoLo),mu=(theta-eps*d/2)/(1-eps/2),H=mu+d,a=mu-d;if(!(0<a&&H<P))throw Error('The circular window is empty');
 const rho=x=>rhoLo+(rhoHi-rhoLo)*((1-eps)*S((x-a)/(2*d))+eps*S(x/H)),arc=x=>rhoLo*x+(rhoHi-rhoLo)*((1-eps)*2*d*I((x-a)/(2*d))+eps*H*I(x/H)),br=[0,a,H,P],partial=(x,f)=>[0,1,2].reduce((v,i)=>v+gauss(br[i],Math.min(x,br[i+1]),t=>rho(t)*f(t)),0),A=partial(P,Math.sin),B=partial(P,Math.cos),W=2*rhoHi*(P-H)/radius;
 function at(q){q=(q%TAU+TAU)%TAU;const j=Math.floor(q/P),u=j%2?(j+1)*P-q:q-j*P,sx=j===1||j===2?-1:1,sy=j>1?-1:1,an=j%2?-1:1;let l=0,h=P;for(let i=0;i<58;i++){const v=(l+h)/2;if(arc(v)<u*radius)l=v;else h=v;}const v=(l+h)/2,c=Math.cos(v),s=Math.sin(v),r2=radius*radius/rho(v);
 return [[sx*(A-partial(v,Math.sin)),sy*partial(v,Math.cos),0],[-an*sx*radius*s,an*sy*radius*c,0],[-sx*r2*c,-sy*r2*s,0]];}
 return {at,rho,arc,H,W,A,B,materialRadius:radius};}
function mix(a,b,x,w){const d=rise(x),s=[d[0],d[1]/w,d[2]/(w*w)],c=b.map((v,i)=>v-a[i]);return [a[0]+s[0]*c[0],a[1]+s[0]*c[1]+s[1]*c[0],a[2]+s[0]*c[2]+2*s[1]*c[1]+s[2]*c[0]];}
function build(input={}){const o={...defaults,rhoLo:.20,rhoHi:3.5,d:.017,eps:.005,front:.13,grow:.31,...input},cov=waist(o),cap=rim(o.a,o.y,400,o.Kp),lo=o.cut,hi=lo+o.L,L=o.L,r0=o.radius,capT=2*(o.y-o.y**3/3)/Math.sqrt(o.Kp),cache=new Map(),W=cov.W;
 const capR=t=>{const u=capT+L-t,y=2*Math.sin(Math.asin(3*Math.sqrt(o.Kp)*u/4)/3),k=1-y*y,R=2*y*k/Math.sqrt(o.Kp);return[R,-(1-3*y*y)/k,-o.Kp*R/k**4];};
 const quad=(u,f)=>{let sum=0;for(let i=0;i<4;i++)sum+=gauss(u*i/4,u*(i+1)/4,f);return sum;};
 const b=.027,start=o.bendStart??.177,stop=L-.055,v=o.grow;function grow(t){const u=Math.min(t,b),p=v*quad(u,s=>rise(s/b)[0])+Math.max(0,t-b)*v,r=r0+v*quad(u,s=>(t-s)*rise(s/b)[0])+.5*v*Math.max(0,t-b)**2;return[r,p,v*rise(t/b)[0]];}
 const rr=segment(grow(start),capR(stop),stop-start);
 const g={at(s){const t=s-lo;let r;if(t<=start)r=grow(t);else if(t>=stop)r=capR(t);else {r=jet(rr,(t-start)/(stop-start),stop-start);const w=.018;if(t<start+w)r=mix(grow(t),r,(t-start)/w,w);else if(t>stop-w)r=mix(r,capR(t),(t-stop+w)/w,w);}
 return {r:r[0],p:r[1],K:-r[2]/r[0],h:1,dhLog:0};}};
 function table(q){if(cache.has(q))return cache.get(q);const X=cov.at(q),b=capJet(o,q),cols=X.map((v,j)=>v.map((x,k)=>segment([x+(j===0&&k===2?lo:0),j===0&&k===2?1:0,0],b.map(row=>row[k][j]),L)));cache.set(q,cols);return cols;}
 const strip={prepare(s){return(q,d,a)=>table(q)[a].map(v=>jet(v,(s-lo)/L,L)[d]);}};let mark=0;for(let i=0;i<2048;i++){const q=TAU*i/2048,X=cov.at(q)[0],Y=cov.at(q+o.shift)[0];mark=Math.max(mark,Math.abs(Math.hypot(...X)-Math.hypot(...Y)));}
 const C=Math.max(1/o.rhoLo,...cap.records.map(v=>Math.abs((v.l+v.n)/2)+Math.hypot((v.l-v.n)/2,v.m))),D=Math.max(2*o.Z,2*Math.hypot(cov.A,lo),2*Math.hypot(cov.B,lo),...cap.records.map(v=>2*Math.hypot(v.X[0],v.X[1],v.X[2]+o.Z)));
 return {o,lo,hi,g,cov,strip,hardC:C,hardD:D,prefixGram:0,mark,W};}
module.exports={waist,build};