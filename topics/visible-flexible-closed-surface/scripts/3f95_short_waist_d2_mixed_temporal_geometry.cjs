'use strict';
// Bernstein controls for simultaneous independent time groups sharing spatial coordinates.
const I = require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
const G = require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs').geometry;
const {c,add,sub,mul,scale,div,zero,one,hull}=I;

function choose(n,k) {
  let z=1;for(let i=1;i<=k;i++)z=z*(n-i+1)/i;
  if(!Number.isSafeInteger(z))throw Error('unverified integer binomial coefficient');
  return z;
}
function product(a,b,bilinear,dimensions) {
  const p=a.length-1,q=b.length-1;
  return Array.from({length:p+q+1},(_,k)=>{
    const out=Array(dimensions).fill(zero);
    for(let i=Math.max(0,k-q);i<=Math.min(k,p);i++){
      const z=bilinear(a[i],b[k-i]),w=choose(p,i)*choose(q,k-i);
      if(!Number.isSafeInteger(w))throw Error('binomial product exceeds exact binary64 integers');
      for(let j=0;j<dimensions;j++)out[j]=add(out[j],scale(w,z[j]));
    }
    return out.map(v=>div(v,choose(p+q,k)));
  });
}
const dot=(v,w)=>v.reduce((z,a,i)=>add(z,mul(a,w[i])),zero);
const cross=(a,b)=>a.map((_,i)=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));
const mid=z=>(z[0]+z[1])/2;
const ns=(a,b)=>a.reduce((v,z,i)=>v+z*b[i],0);
const scalar=(a,b)=>product(a,b,(x,y)=>[dot(x,y)],1).map(z=>z[0]);

function weights(count,cell,denom) {
  if(!Number.isInteger(count)||count<2||!Number.isSafeInteger(denom)||denom<1||
     denom%(count-1)!==0||!Number.isSafeInteger(cell)||cell<0||cell>=denom)throw Error('incorrect common time partition');
  const spacing=denom/(count-1),left=Math.floor(cell/spacing),
    a=div(c(cell-left*spacing),spacing),b=div(c(cell+1-left*spacing),spacing);
  // The six restricted coefficients are the five-argument blossom.
  const w=[];
  for(let k=0;k<=5;k++){
    let v=[zero,zero,zero,one,one,one];
    for(let j=0;j<5;j++){
      const t=j<5-k?a:b;
      v=v.slice(1).map((y,i)=>add(v[i],mul(t,sub(y,v[i]))));
    }
    w.push([Math.max(0,v[0][0]),Math.min(1,v[0][1])]);
  }
  return {left,w};
}
function controls(base,increments,cell,denom) {
  const groups=increments.map(z=>({...weights(z.length,cell,denom),z}));
  return Array.from({length:6},(_,k)=>base.map((row,d)=>row.map((a,j)=>{
    let v=a;
    for(const {z,left,w}of groups){
      const x=z[left][d][j],y=z[left+1][d][j],t=w[k];
      v=add(v,add(mul(sub(one,t),x),mul(t,y)));
    }
    return v;
  })));
}
// Each of the six entries is an enclosure for a complete space two-jet on the same cell.
function curvature(jets,radius) {
  if(jets.length!==6||!(radius>0))throw Error('expected six temporal Bernstein controls and a positive radius');
  const v=jets.map(j=>j[1]),u=jets.map(j=>j[2]),n=product(v,u,cross,3);
  const nh=n[0].map((_,i)=>n.reduce((v,a)=>hull(v,a[i]),n[0][i]));
  const area=c(I.sqrtLo(nh.reduce((s,z)=>add(s,G.sq(z)),zero)[0]));
  if(area[0]<=0)return -1;
  const unit=Array.from({length:6},()=>[one]);
  const M=[scalar(v,v),scalar(v,u),scalar(u,u)].map(row=>product(row.map(a=>[a]),unit,(x,y)=>[mul(x[0],y[0])],1).map(z=>z[0]));
  const vm=v[2].map(mid),um=u[2].map(mid),e=ns(vm,vm),f=ns(vm,um),g=ns(um,um),det=e*g-f*f;
  const B=[3,4,5].map(k=>{
    const a=jets.map(z=>z[k]),am=a[2].map(mid),p=ns(am,vm),q=ns(am,um);
    const al=det>1e-24?(g*p-f*q)/det:0,be=det>1e-24?(e*q-f*p)/det:0;
    const raw=scalar(n,a),projected=scalar(n,a.map((z,s)=>z.map((r,i)=>sub(sub(r,scale(al,v[s][i])),scale(be,u[s][i])))));
    return raw.map((r,j)=>{
      const common=[Math.max(r[0],projected[j][0]),Math.min(r[1],projected[j][1])];
      if(common[0]>common[1])throw Error('time-polynomial tangent subtraction mismatch');
      return common;
    });
  });
  let score=Infinity;
  for(let k=0;k<=15;k++)for(const sign of [-1,1]){
    const [a,b,d]=M.map((m,i)=>add(mul(area,m[k]),scale(sign,mul(I.constant(radius),B[i][k]))));
    score=Math.min(score,Math.max(a[0],d[0]),sub(mul(a,d),G.sq(b))[0]);
  }
  return score;
}
module.exports={product,weights,controls,curvature};
