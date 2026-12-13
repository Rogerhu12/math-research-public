'use strict';
// Chord comparison on the limiting piecewise circular material profiles.
// The two angular constants and b are bounded in the accompanying proof.
// Each exit compares strict enclosures. Positive guards exceed the
// stated arithmetic errors even for a box reduced to a point.
const s=1.003,C=2.02,rho=C-s,H=2.07,r=1.001,pi=3.141592653589793;
const theta0=1.0189801587071303,b=2.075999450242513,theta1=1.1489261823796404;
const a0=3.3381694085231803,a1=4.625486599547423;
const pad=2e-9, round=2e-10, guard=2e-11;
function series(x,shift){
 if(!(Math.abs(x)<3.15))throw Error('angle range');
 const v=x*x;
 let c=1;
 for(let n=16;n>0;n--){let k=2*n+shift;c=1-v*c/(k*(k-1))}
 return c;
}
const sinc=x=>series(x,1),sin=x=>x*sinc(x),cos=x=>series(x,0);
const cache=new Map();
function value(axis,t){
 const key=t+(axis?3:0);if(cache.has(key))return cache.get(key);
 const h=axis ? .25:.075+.32*t,D=axis?1.9098+(b-3.92)*t:.0448+3.015*t,L=axis?2.95:4.01;
 const F=m=>h+C*m+Math.sqrt((D+C*(1-cos(m)))**2+(H-h-C*sin(m))**2)-L;
 let lo=0,hi=1.32;
 for(let i=0;i<45;i++){
   const m=(lo+hi)/2;
   if(F(m)<0)lo=m;else hi=m;
 }
 lo-=pad;hi+=pad;
 if(!(F(lo)<-guard&&F(hi)>guard&&h+C*sin(hi)<H-guard))throw Error('unbracketed profile root');
 const p={h,D,lo,hi};cache.set(key,p);return p;
}
const boxes=new Map();
function dynamics(axis,t0,t1){
 const key=(axis?'y':'x')+t0+','+t1;
 if(boxes.has(key))return boxes.get(key);
 const x=value(axis,t0),y=value(axis,t1);
 const beta0=Math.min(x.lo,y.lo),beta1=Math.max(x.hi,y.hi);
 function slope(high){
  const angle=high?beta1:beta0, z=H-(high?y:x).h-C*sin(angle);
  const X=(high?Math.max(x.D,y.D):Math.min(x.D,y.D))+C*(1-cos(angle));
  if(z<.005&&high)return pi/2+round;
  if(!(z>guard&&X>guard))throw Error('slope sign');
  const side=v=>z*sin(v)-X*cos(v);
  let a=0,d=pi/2;
  for(let i=0;i<40;i++){const m=(a+d)/2;if(side(m)<0)a=m;else d=m}
  const p=high?d+pad:a-pad;
  if(!(high?side(p)>guard:side(p)<-guard))throw Error('slope angle');
  return p;
 }
 const result={axis,t0,t1,beta0,beta1,h0:x.h,h1:y.h,phi0:slope(false),phi1:slope(true)};
 boxes.set(key,result);return result;
}
// Rows contain latest and earliest start station, minimum and maximum
// length, signed turning radii (zero for a line), and initial angle bounds.
function contributions(spec,v0,v1){
 const T=[];
 for(const [a,b,c,d,e,f,g,h] of spec){
   let l=Math.max(0,Math.min(c,v0-a)-round),u=Math.max(0,Math.min(d,v1-b)+round);
   if(u<=0)continue;
   let q=e>0?l/f*.5:0,Q=e>0?u/e*.5:0;
   let theta=g+(e>0?q:e<0?-u/(-e)*.5:0),Theta=h+(e>0?Q:e<0?-l/(-f)*.5:0);
   if(e<0){q=l/(-f)*.5;Q=u/(-e)*.5}
   T.push([l,u,Math.max(0,q-round),Q+round,theta-round,Theta+round]);
 }return T;
}
function segmentSummary(parts){
 let A=0,a=0,B=0,del=0,Del=0;
 for(let i=0;i<parts.length;i++){
   let [l,u,q,Q,v,V]=parts[i];const p=sinc(Q),P=sinc(q);
   let tv=sin(Math.max(-pi/2,v)),tV=sin(Math.min(pi/2,V));
   let minB=cos(Math.max(Math.abs(v),Math.abs(V)));
   A+=(tV>=0?u*P:l*p)*tV;a+=(tv>=0?l*p:u*P)*tv;B+=(minB>=0?l*p:u*P)*minB;
   del+=l*l*(1-P*P);Del+=u*u*(1-p*p);
   for(let j=0;j<i;j++){
     const [m,n,x,y,h,H,b0,b1]=parts[j], c=cos(Math.min(pi,Math.max(Math.abs(v-H),Math.abs(V-h)))),C=cos(Math.max(0,v-H,h-V));
     del+=2*l*m*(1-C*(C>0?P*b1:p*b0));Del+=2*u*n*(1-c*(c>0?p*b0:P*b1));
   }
   parts[i][6]=p;parts[i][7]=P;
 }
 return {lo:a-pad,hi:A+pad,straight:B-pad,def0:Math.max(0,del-pad),def1:Del+pad};
}
// M = waist arclength minus .012. The x and y traversals use
// opposite orders of the circular and straight pieces.
function W(o,m0,m1){
 const {axis,t0,t1}=o, D=.003,R=1.004, P=R+3.92*(1-t1),Q=R+3.92*(1-t0);
 const b0=pi/2-theta1,b1=pi/2-theta0;
 let spec;
 if(axis===0){
   let l=D+a0*(1-t1),u=D+a0*(1-t0),l0=l+R*theta0,u0=u+R*theta0;
   spec=[[0,0,l,u,0,0,0,0],[u,l,R*theta0,R*theta0,R,R,0,0],[u0,l0,P*(theta1-theta0),Q*(theta1-theta0),P,Q,theta0,theta0],[u0+Q*(theta1-theta0),l0+P*(theta1-theta0),a1*t0,a1*t1,0,0,theta1,theta1]];
 }else{
   const M=P+b*t1,N=Q+b*t0;
   spec=[[0,0,D,D,0,0,0,0],[D,D,M*b0,N*b0,M,N,0,0],[D+N*b0,D+M*b0,a1*t0,a1*t1,0,0,b0,b0],[D+N*b0+a1*t1,D+M*b0+a1*t0,P*(b1-b0),Q*(b1-b0),P,Q,b0,b0]];
 }
 return segmentSummary(contributions(spec,m0,m1));
}
// U = arm arclength minus .060. Split the return turn at angle zero.
function P(o,u0,u1){
 const {h0,h1,phi0,phi1,beta0,beta1}=o, l=h0-.06,u=h1-.06;
 const spec=[[0,0,l,u,0,0,0,0],[u,l,rho*beta0,rho*beta1,rho,rho,0,0],
 [u+rho*beta1,l+rho*beta0,s*beta0,s*beta1,-s,-s,beta0,beta1],
 [u+C*beta1,l+C*beta0,s*phi0,s*phi1,-s,-s,0,0],
 [u+C*beta1+s*phi1,l+C*beta0+s*phi0,6,6,0,0,-phi1,-phi0]];
 return segmentSummary(contributions(spec,u0,u1));
}
// Test d^2 > f(Q) and, where Q <= (pi*r)^2, d^2 < Q.
// The first inequality gets the analytic mixed estimate if d >= 0,
// where the local d variable denotes the radial shift, not the chord.
function test(o,m,n,u,v,k){
 const Wc=W(o,m,n),Pc=P(o,u,v),a=Wc.lo,A=Wc.hi,d=Pc.lo,D=Pc.hi,g=2*r,S=m*m+u*u,K=m*m*u*u,smax=n*n+v*v,Kmax=n*n*v*v;
 const z=Pc.straight,y=Wc.straight;
 const jump=Math.max(0,a+d,-A-D);
 const lowerDist=Math.max(0,z)**2+Math.max(0,y)**2+jump*jump;

 let kin=k*K,cap0=S+kin,cap1=smax+k*Kmax;
 let noNegative=v<=o.h0-.06+C*o.beta0-pad;
 let straight=v<o.h0-.06-pad||n<.003+(o.axis?0:a0*(1-o.t1))-pad;
 let okLow=true;
 if(!noNegative&&d<=0){
    const lim=g*sin(Math.min(pi/2,Math.sqrt(cap1)/g));
    if(lowerDist<=lim*lim+pad){
     let c=g*sin(Math.min(pi/2,Math.sqrt(cap0)/g));
     okLow=cap0-c*c>k*Kmax+Wc.def1+Pc.def1+2*A*Math.max(0,-d)+pad;
    }
 }
 let okHigh=(k>0&&straight)||S>(pi*r)**2+pad||Wc.def0+Pc.def0+kin>2*A*Math.max(0,D)+pad;
 return [okLow,okHigh];
}
function sweep(axis,k,lowU,highU,upperM=3.99){
 let leaves=0,maxDepth=0;
 function visit(t0,t1,m,n,u,v,depth){
  const z=dynamics(axis,t0,t1),[a,b]=test(z,m,n,u,v,k);
  if(a&&b){leaves++;maxDepth=Math.max(maxDepth,depth);return}
  if(depth>=19)throw Error(JSON.stringify({axis,k,t0,t1,m,n,u,v,a,b,depth}));
  let h=(m+n)/2,l=(u+v)/2,o=(t0+t1)/2;
  for(let i=0;i<8;i++)visit(i&1?t0:o,i&1?o:t1,i&2?m:h,i&2?h:n,i&4?u:l,i&4?l:v,depth+1);
 }
 visit(0,1,.002,upperM,lowU,highU,0);
 return {axis,k,lowU,highU,upperM,leaves,maxDepth};
}
function tail(axis){
 let z=8;
 for(let i=0;i<2048;i++)z=Math.min(z,P(dynamics(axis,i/2048,(i+1)/2048),3.14,3.14).straight);
 if(!(z>2.01))throw Error('vertical tail');
 return z;
}
function full(){return {height:[tail(0),tail(1)],covers:[sweep(0,.08,.014,1.1),sweep(0,0,1.1,3.14),sweep(1,.08,.189,3.14,2.5)]}}
console.log(JSON.stringify(full()));
