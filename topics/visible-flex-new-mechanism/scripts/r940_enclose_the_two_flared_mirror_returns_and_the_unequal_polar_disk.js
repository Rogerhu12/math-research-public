"use strict";
// node r940_enclose_the_two_flared_mirror_returns_and_the_unequal_polar_disk.js
// No package dependencies. Integer interval endpoints in units of 10^(-32).
const Q = 10n ** 32n;
const assert = (v,msg) => { if (!v) throw new Error(msg); };
function rat(x,y=1) {
  const v=BigInt(x)*Q,d=BigInt(y);
  assert(v%d===0n,"non-terminating input");
  return [v/d,v/d];
}
const abs=x=>x<0n?-x:x, max=(a,b)=>a>b?a:b, min=(a,b)=>a<b?a:b;
const norm=a=>max(abs(a[0]),abs(a[1]));
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], neg=a=>[-a[1],-a[0]];
const sub=(a,b)=>add(a,neg(b));
const point=(a,b)=>[a[0],b[1]];
const pad=(a,err)=>[a[0]-err,a[1]+err];
function mul(a,b) {
  const p=a[0]*b[0],q=a[1]*b[0],r=a[0]*b[1],s=a[1]*b[1];
  return [min(min(p,q),min(r,s))/Q-1n,max(max(p,q),max(r,s))/Q+1n];
}
function div(a,b) {
  assert(b[0]>0n,"denominator");
  return mul(a,[Q*Q/b[1],Q*Q/b[0]+1n]);
}
const square=a=>mul(a,a), I=rat(1), O=rat(0), half=rat(5,10);
function root(a) {
  assert(a[0]>=0n,"root");
  function isqrt(b) {
    let l=0n,h=1n;
    while(h*h<=b) h<<=1n;
    while(l+1n<h){const m=(l+h)/2n;if(m*m<=b)l=m;else h=m;}
    return l;
  }
  return [isqrt(a[0]*Q),isqrt(a[1]*Q)+1n];
}
// For |x|<=2, the sum after order 40 has tail below 10^(-33)
// even with hyperbolic signs.
function trig(x,start=0,hyper=false) {
  assert(norm(x)<=2n*Q,"argument");
  const w=hyper?square(x):neg(square(x));
  let a=start?x:I, s=a;
  for(let i=start+2;i<=41;i+=2){
    a=div(mul(a,w),rat(i*(i-1)));s=add(s,a);
  }
  return pad(s,1n);
}
const cos=x=>trig(x),sin=x=>trig(x,1);
function asin(x){
  assert(norm(x)<Q*7n/10n,"asin argument");
  let u=O,f=rat(1);
  for(let i=0;i<100;i++){
    const m=mul(add(u,f),half),s=sin(m);
    if(s[1]<x[0])u=m;
    else if(s[0]>x[1])f=m;
    else return pad(m,2n*norm(sub(s,x)));
  }
  return point(u,f);
}
const pi=[314159265358979323846264338327950n,314159265358979323846264338327951n];
const T=rat(1536,1000), y=rat(96,100), r=rat(102,100), p=rat(6,100);
const k=rat(2,10), a=rat(218,1000), b=rat(1,100);
// Integrate sqrt(1-factor*sin(lambda*t)^2) over 0..1, then
// multiply by length. Only even powers of t occur.
// For hyperbolic sine use the corresponding real factor and sign.
function integral(length,lambda,factor,hyper) {
  const q=mul(rat(4),square(lambda)),z=hyper?q:neg(q);
  const n=hyper?110:45,co=[I];
  let v=mul(factor,square(lambda)),zsum=I;
  for(let j=1;j<=n;j++){
    if(j>1)v=div(mul(v,z),rat(2*j*(2*j-1)));
    let w=v;
    for(let i=1;i<j;i++)w=add(w,mul(co[i],co[j-i]));
    co[j]=neg(mul(w,half));
    zsum=add(zsum,div(co[j],rat(2*j+1)));
  }
  // Tails on circles 1.25 and 2, respectively. See the proof.
  return mul(length,pad(zsum,10n**13n));
}
const J=trig(mul(k,y),0,true),v=mul(k,trig(mul(k,y),1,true));
const gap=sub(div(I,p),r),theta=mul(pi,half);
const rad=div(mul(rat(2),add(div(a,p),mul(r,sub(theta,a)))),pi);
const X=add(mul(r,J),mul(gap,sin(a))), U=add(mul(r,J),mul(gap,sub(J,cos(a))));
const Z=integral(y,mul(k,y),square(mul(k,r)),true);
const W=integral(y,mul(k,y),square(div(k,p)),true);
const initialL=neg(asin(mul(r,v))),initialS=neg(asin(div(v,p)));
function move(g,c,len){
  const [t,x,z]=g,h=add(t,mul(c,len));
  return [h,add(x,div(sub(cos(h),cos(t)),c)),add(z,div(sub(sin(h),sin(t)),c))];
}
function ray(g,c,len){
  const [x,d]=g,q=root(c),w=mul(q,len);
  return [add(mul(x,cos(w)),div(mul(d,sin(w)),q)),sub(mul(d,cos(w)),mul(mul(q,x),sin(w)))];
}
let maxSquare=0n;
function checkArc(g,c) {
  for(let j=0;j<=32;j++){
    const [,x,z]=move(g,c,mul(T,rat(j,32)));
    maxSquare=max(maxSquare,add(square(x),square(z))[1]);
  }
}
function F(d,check=false){
  let L=[initialL,X,Z],S=[initialS,U,W],R=[mul(rad,J),mul(rad,v)];
  for(let i=0;i<3;i++){
    if(check){checkArc(L,d[i]);checkArc(S,d[i+4]);}
    L=move(L,d[i],T);S=move(S,d[i+4],T);R=ray(R,mul(d[i],d[i+4]),T);
    if(check)assert(R[0][0]>15n*Q/10n,"radius");
  }
  const K=mul(d[3],b),q=root(K),w=mul(q,T);
  const tilt=asin(div(mul(q,sin(w)),b));
  const Xp=integral(T,w,div(d[3],b),false);
  const Up=div(sin(mul(T,b)),b);
  const H1=add(L[2],div(sub(I,cos(w)),b));
  const H2=add(S[2],div(sub(I,cos(mul(T,b))),b));
  R=ray(R,K,T);
  if(check)assert(H1[0]>449n*Q/100n&&H1[1]<45n*Q/10n,"pole height");
  return [mul(rat(2),sub(add(L[0],tilt),theta)),mul(rat(2),sub(add(S[0],mul(T,b)),theta)),
          sub(L[1],Xp),sub(S[1],Up),sub(H1,H2),R[0],add(R[1],I)];
}
const d0=[490564872134,116023102096,196411430225,239779913671,
          123192574505,548479941714,796473676330].map(v=>rat(v,10**12));
const B=[
 [25613,35414,82772,-41564,-92710,26858,-12017],
 [-52581,-75591,-240344,96636,208529,-61846,48573],
 [26565,29268,121624,-56102,-105851,34609,-72903],
 [30701,10163,33490,960,-9286,353,33861],
 [29467,43871,145679,-48159,-119441,16757,14713],
 [-60762,-98015,-300394,49115,246289,-34553,-30340],
 [31295,86696,154715,-956,-126849,17796,15626]
].map(row=>row.map(v=>rat(v,100000)));
const rowNorm=row=>row.reduce((a,b)=>a+norm(b),0n);
const center=F(d0),maxF=center.map(norm).reduce(max);
const h=rat(1,10**7),radius=Q/10n**8n;
const columns=d0.map((v,j)=>{
  const plus=d0.slice(),minus=d0.slice();
  plus[j]=add(v,h);minus[j]=sub(v,h);
  const a=F(plus),b=F(minus);
  return a.map((x,i)=>div(sub(x,b[i]),mul(rat(2),h)));
});
const maxB=B.map(rowNorm).reduce(max);
const defect=B.map((row,i)=>rowNorm(columns.map((col,j)=>
  sub(rat(+(i===j)),row.reduce((a,v,k)=>add(a,mul(v,col[k])),O))))).reduce(max);
F(d0.map(v=>pad(v,radius)),true);
assert(maxB<9n*Q,"B norm");
assert(maxF<Q/10n**10n,"residual");
assert(defect<Q/100n,"matrix");
assert(maxSquare<square(rat(49,10))[0],"world radius");
for(const [label,bound] of Object.entries({maxF,maxB,defect,maxSquare}))
  console.log(label,String(bound),"x 10^(-32)");
