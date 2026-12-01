'use strict';

const I = require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
const G = require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs').geometry;
const {add, sub, mul, scale, hull, zero} = I;
const dot = (v,w) => v.reduce((z,a,i)=>add(z,mul(a,w[i])),zero);
const cross = (v,w) => v.map((_,i)=>sub(mul(v[(i+1)%3],w[(i+2)%3]),mul(v[(i+2)%3],w[(i+1)%3])));
const midpoint = a => (a[0]+a[1])/2;
const pair = (a,b) => scale(.5,add(a,b));
const midVector = (a,b) => a.map((z,i)=>midpoint(pair(z,b[i])));
const ndot = (v,w) => v.reduce((s,a,i)=>s+a*w[i],0);

function quadraticProduct(a,b,f,average) {
  return [f(a[0],b[0]),average(f(a[0],b[1]),f(a[1],b[0])),f(a[1],b[1])];
}
function elevate(rows) {
  return [rows[0],I.div(add(rows[0],scale(2,rows[1])),3),
    I.div(add(scale(2,rows[1]),rows[2]),3),rows[2]];
}
function cubicDot(n,a) {
  return [dot(n[0],a[0]),I.div(add(dot(n[0],a[1]),scale(2,dot(n[1],a[0]))),3),
    I.div(add(scale(2,dot(n[1],a[1])),dot(n[2],a[0])),3),dot(n[2],a[1])];
}
function positivity(A,B,D) {
  const det = sub(mul(A,D),G.sq(B))[0];
  let score = Math.min(Math.max(A[0],D[0]),det);
  if(score>0)return score;
  const th=.5*Math.atan2(2*midpoint(B),midpoint(A)-midpoint(D));
  const a=I.c(Math.cos(th)),b=I.c(Math.sin(th)),aa=G.sq(a),bb=G.sq(b),ab=mul(a,b);
  if(add(aa,bb)[0]<=0)return score;
  const first=I.sum(mul(aa,A),scale(2,mul(ab,B)),mul(bb,D));
  const second=I.sum(mul(bb,A),scale(-2,mul(ab,B)),mul(aa,D));
  const off=add(mul(ab,sub(D,A)),mul(sub(aa,bb),B));
  return Math.max(score,Math.min(Math.max(first[0],second[0]),sub(mul(first,second),G.sq(off))[0]));
}

function bound(x,y,radius) {
  if (!(radius>0))throw Error('invalid normal radius');
  const v=[x[1],y[1]],u=[x[2],y[2]],n=quadraticProduct(v,u,cross,(a,b)=>a.map((z,i)=>pair(z,b[i])));
  const nh=n[0].map((z,i)=>hull(hull(z,n[1][i]),n[2][i]));
  const area2=nh.reduce((s,z)=>add(s,G.sq(z)),zero);
  if(area2[0]<=0)return -1;
  const area=I.c(I.sqrtLo(area2[0])),rad=I.constant(radius);
  const M=[quadraticProduct(v,v,dot,pair),quadraticProduct(v,u,dot,pair),quadraticProduct(u,u,dot,pair)].map(elevate);
  const vm=midVector(...v),um=midVector(...u),e=ndot(vm,vm),f=ndot(vm,um),g=ndot(um,um),d=e*g-f*f;
  const II=[3,4,5].map(k=>{
    const a=[x[k],y[k]],am=midVector(...a),av=ndot(am,vm),au=ndot(am,um);
    const p=d>1e-24?(g*av-f*au)/d:0,q=d>1e-24?(e*au-f*av)/d:0;
    const norm=cubicDot(n,a),alt=cubicDot(n,a.map((z,s)=>z.map((w,j)=>sub(sub(w,scale(p,v[s][j])),scale(q,u[s][j])))));
    return norm.map((z,i)=>{
      const bound=[Math.max(z[0],alt[i][0]),Math.min(z[1],alt[i][1])];
      if(bound[0]>bound[1])throw Error('disjoint signed curvature coefficient enclosures');
      return bound;
    });
  });
  let score=Infinity;
  for(const s of [-1,1])for(let j=0;j<4;j++) {
    const t=M.map((m,i)=>add(mul(area,m[j]),scale(s,mul(rad,II[i][j]))));
    score=Math.min(score,positivity(...t));
  }
  return score;
}

function split(x,y) {
  return x.map((d,k)=>d.map((z,j)=>pair(z,y[k][j])));
}
module.exports={bound,split};
