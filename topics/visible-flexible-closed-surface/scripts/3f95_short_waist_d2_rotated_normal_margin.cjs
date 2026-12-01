'use strict';
// A second test of cap I ± II on the same native tangent plane.
// A literal change of material basis precedes the vector contractions.
const I=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
const G=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs').geometry;
const {add,sub,mul,neg,scale,sqrtLo,sqrtUp,zero,c,constant}=I;
const mid=a=>(a[0]+a[1])/2;
const dot=(a,b)=>a.reduce((z,x,i)=>add(z,mul(x,b[i])),zero);
const norm2=a=>a.reduce((z,x)=>add(z,G.sq(x)),zero);
const cross=(a,b)=>a.map((q,i)=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
const ip=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);
function bound(six,radius=.3833){
 const [,v,u,a,b,d]=six,w=cross(v,u).map(neg),a2=norm2(w),area=[sqrtLo(a2[0]),sqrtUp(a2[1])];
 if(area[0]<=0)return -Infinity;
 const n=w.map(z=>G.intervalDiv(z,area)),nmid=n.map(mid),v0=v.map(mid),u0=u.map(mid);
 const e=ip(v0,v0),f=ip(v0,u0),g=ip(u0,u0),z=g-f*f/e;
 if(!(e>0&&z>0))return -Infinity;
 const L=1/Math.sqrt(e),M=-f/(e*Math.sqrt(z)),N=1/Math.sqrt(z),det=e*g-f*f;
 const n0=nmid.map(x=>x/Math.hypot(...nmid)),nc=n0.map(c);
 const nDelta=n.map((q,i)=>sub(q,nc[i]));
 const dotLoss=scale(.5,sub(sub(norm2(nc),c(1)),norm2(nDelta)));
 function projected(curv) {
   const midc=curv.map(mid),av=ip(midc,v0),au=ip(midc,u0),
    cv=(g*av-f*au)/det,cu=(e*au-f*av)/det;
   const r=curv.map((p,i)=>sub(sub(p,scale(cv,v[i])),scale(cu,u[i])));
   // For each true unit normal n, n.n0-1=(|n0|²-1-|n-n0|²)/2.
   const b=ip(n0,r.map(mid)),res=r.map((p,i)=>sub(p,scale(b,nc[i])));
   return add(add(c(b),scale(b,dotLoss)),dot(n,res));
 }
 const l=ip(n0,a.map(mid)),m=ip(n0,b.map(mid)),h=ip(n0,d.map(mid));
 const h11=L*L*l,h12=L*(M*l+N*m),h22=M*M*l+2*M*N*m+N*N*h;
 const theta=.5*Math.atan2(2*h12,h11-h22),cs=Math.cos(theta),sn=Math.sin(theta);
 const x=L*cs+M*sn,y=N*sn,t=-L*sn+M*cs,s=N*cs;
 if(sub(mul(c(x),c(s)),mul(c(y),c(t)))[0]<=0)return -Infinity;
 const tan=(x,y)=>v.map((z,i)=>add(scale(x,z),scale(y,u[i])));
 const acc=(x,y,t,s)=>a.map((z,i)=>add(add(mul(mul(c(x),c(t)),z),
   mul(add(mul(c(x),c(s)),mul(c(y),c(t))),b[i])),mul(mul(c(y),c(s)),d[i])));
 const w1=tan(x,y),w2=tan(t,s),cap=G.intervalDiv(c(1),constant(radius)),
  q1=projected(acc(x,y,x,y)),q2=projected(acc(x,y,t,s)),q3=projected(acc(t,s,t,s));
 let lower=Infinity;
 for(const sign of [-1,1]){
   const A=add(mul(cap,norm2(w1)),scale(sign,q1)),B=add(mul(cap,dot(w1,w2)),scale(sign,q2)),D=add(mul(cap,norm2(w2)),scale(sign,q3));
   lower=Math.min(lower,Math.max(A[0],D[0]),sub(mul(A,D),G.sq(B))[0]);
 }
 return lower;
}
module.exports={bound};
