'use strict';
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){const t=a%b;a=b;b=t;}return a;};
function r(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error('zero divisor');if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return[n/g,d/g];}
const add=(a,b)=>r(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>r(a[0]*b[0],a[1]*b[1]),div=(a,b)=>r(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1];
const I=a=>[a,a],plus=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],minus=(a,b)=>[sub(a[0],b[1]),sub(a[1],b[0])];
function times(a,b){const v=[mul(a[0],b[0]),mul(a[0],b[1]),mul(a[1],b[0]),mul(a[1],b[1])];return[v.reduce((x,y)=>cmp(x,y)<0n?x:y),v.reduce((x,y)=>cmp(x,y)>0n?x:y)];}
function over(a,b){if(cmp(b[0],r(0))<=0n)throw Error('interval divisor not positive');return times(a,[div(r(1),b[1]),div(r(1),b[0])]);}
function square(a){if(cmp(a[0],r(0))<=0n&&cmp(a[1],r(0))>=0n){const u=mul(a[0],a[0]),v=mul(a[1],a[1]);return[r(0),cmp(u,v)>0n?u:v];}const u=mul(a[0],a[0]),v=mul(a[1],a[1]);return cmp(u,v)<0n?[u,v]:[v,u];}
function atan(x,n){let sum=r(0),power=x;const x2=mul(x,x);for(let k=0;k<n;k++){const v=div(power,r(2*k+1));sum=add(sum,k%2?neg(v):v);power=mul(power,x2);}const tail=div(power,r(2*n+1)),other=add(sum,n%2?neg(tail):tail);return cmp(sum,other)<0n?[sum,other]:[other,sum];}
function trigPoint(x,n,cos){let term=cos?r(1):x,sum=r(0),x2=mul(x,x);for(let k=0;k<n;k++){sum=add(sum,k%2?neg(term):term);const a=2*k+(cos?1:2);term=div(mul(term,x2),r(a*(a+1)));}const other=add(sum,n%2?neg(term):term);return cmp(sum,other)<0n?[sum,other]:[other,sum];}
const sin=a=>[trigPoint(a[0],12,false)[0],trigPoint(a[1],12,false)[1]],cos=a=>[trigPoint(a[1],12,true)[0],trigPoint(a[0],12,true)[1]];
function floor(a){let q=a[0]/a[1];if(a[0]<0n&&a[0]%a[1])q--;return q;}
function out(a){const scale=r(1000000000000000n);return[a[0],a[1]].map((v,i)=>{const z=mul(v,scale),n=i?-floor(neg(z)):floor(z),sg=n<0n?'-':'',s=String(n<0n?-n:n).padStart(16,'0');return sg+s.slice(0,-15)+'.'+s.slice(-15);});}
function certificate(sigma=r(13,200),low=r(20561,34000)){
 const one=I(r(1)),half=I(r(1,2)),R=I(r(22,25)),hi=I(r(17,5)),lo=I(low),eps=I(r(1,125)),delta=minus(hi,lo),pi=minus(times(I(r(16)),atan(r(1,5),12)),times(I(r(4)),atan(r(1,239),4))),L=times(pi,half);
 const A=times(L,over(minus(over(one,R),lo),delta)),H=plus(A,I(r(7,25))),mu=over(minus(A,times(eps,times(H,half))),minus(one,eps)),b=minus(H,mu),theta=times(times(R,hi),A);
 for(const x of [b,minus(mu,b),minus(L,H)])if(cmp(x[0],r(0))<=0n)throw Error('support containment');
 if(cmp(theta[0],r(0))<=0n||cmp(theta[1],L[0])>=0n)throw Error('trig monotonicity');
 const V=plus(times(minus(one,eps),plus(I(mul(sigma,sigma)),square(minus(mu,A)))),times(eps,plus(square(over(H,I(r(5)))),square(minus(times(H,half),A)))));
 const step=times(minus(over(one,lo),over(one,hi)),minus(plus(cos(theta),sin(theta)),one)),invroot=r(707106781186548n,1000000000000000n);
 if(cmp(mul(r(2),mul(invroot,invroot)),r(1))<=0n)throw Error('sqrt bound');
 const axis=minus(plus(over(minus(one,cos(theta)),hi),over(cos(theta),lo)),times(half,times(square(R),times(delta,V))));
 const lower=minus(step,times(I(invroot),times(square(R),times(delta,V)))),window=times(I(r(2)),minus(L,H));
 if(cmp(lower[0],r(271,500))<=0n||cmp(window[0],L[1])<=0n)throw Error('macro or circle budget');
 return {sigma:out(I(sigma)),low:out(lo),turn:out(theta),varianceUpper:out(V),longAxisLowerExpression:out(axis),bangGap:out(step),provedGapLowerExpression:out(lower),diameterGate:out(times(I(r(5)),lower)),materialWindow:out(window),macroForDStrictBelow:'2.71',capOrWholeSurfaceCertified:false};
}
if(require.main===module)console.log(JSON.stringify([certificate(),certificate(r(73,1000)),certificate(r(13,200),r(1000,2057)),certificate(r(13,200),r(8625,16456))]));
module.exports={certificate,r};
