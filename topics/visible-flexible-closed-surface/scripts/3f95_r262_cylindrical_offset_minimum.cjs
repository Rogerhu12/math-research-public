'use strict';
const I = require('./3f95_r262_binary_interval.cjs');
const {offsetSupport} = require('./3f95_r262_cylindrical_offset_support.cjs');
const zero = I.rat(0), one = I.rat(1);
const max = (a,b) => a>b?a:b;
const min = (a,b) => a<b?a:b;
function integerCubeRoot(a) {
  if (a < 0n) throw RangeError('negative radicand');
  if (a < 2n) return a;
  let x = 1n << BigInt(Math.ceil(a.toString(2).length/3));
  for (;;) {
    const y = (2n*x + a/(x*x))/3n;
    if (y >= x) return x;
    x = y;
  }
}
function cubeRoot(x) {
  if (x[0]<0n) throw RangeError('negative radicand');
  const l = integerCubeRoot(x[0]*I.S*I.S);
  const b = x[1]*I.S*I.S, u=integerCubeRoot(b);
  return [l,u*u*u===b?u:u+1n];
}
// For a unit outward normal (a,b,c), write p=a²+b², t³=R rho² b².
// The support C(s) at offset s satisfies C'(s)=1-t³/d(s)³, with
// d(s)²=rho²+2 rho a s+p s². If t=0, only endpoints matter.
// An interior local minimum with t>0 has d=t and rho*a+p*s >= 0.
// Since p d²=(rho*a+p*s)²+rho² b², this gives v=p-t/R >= 0,
// s=(t sqrt(v)-rho*a)/p and C=zc-(rho*a*c²+R v sqrt(v))/p.
// A constant or coincident double root is handled by the endpoints too.
// For interval arguments we omit a candidate only when a necessary
// condition fails on the entire box. The input rho must exceed r.
function minimumSupport(rho,z,n,R,r,panels=2) {
  const old=offsetSupport(rho,z,n,R,r,panels);
  const [a,b,c]=n.map(([l,u])=>[max(l,-I.S),min(u,I.S)]);
  const base=I.add(I.mul(I.sub(rho,R),a),I.mul(z,c));
  const sqB=I.sq(b), ratio=I.sq(c);
  const p1=I.add(I.sq(a),sqB), p2=I.sub(one,ratio);
  const p=[max(p1[0],p2[0]),min(p1[1],p2[1])];
  if(p[0]>p[1])throw Error('unit normal component intervals incompatible');
  function endpoint(s){
    const radial=I.add(rho,I.mul(s,a));
    const d=I.sqrt(I.add(I.sq(radial),I.mul(I.sq(s),sqB)));
    const k=I.div(I.mul(I.mul(R,sqB),I.add(d,rho)), I.mul(d,I.add(d,radial)));
    return I.add(base,I.mul(s,I.sub(one,k)));
  }
  let lower=min(endpoint(I.neg(r))[0],endpoint(r)[0]);
  const t=cubeRoot(I.mul(R,I.mul(I.sq(rho),sqB)));
  let state='endpoints';
  if(t[1]>0n && p[1]>0n && I.sub(rho,r)[0]<=t[1]){
    if(p[0]<=0n) {lower=old.offset_support_lower;state='panel';}
    else{
      const v=I.sub(p,I.div(t,R));
      if(v[1]>=0n){
        const vp=[max(0n,v[0]),v[1]],w=I.sqrt(vp);
        const s=I.div(I.sub(I.mul(t,w),I.mul(rho,a)),p);
        if(s[0]<=r[1] && s[1]>=-r[1]){
          const numer=I.add(I.mul(I.mul(rho,a),ratio),I.mul(R,I.mul(vp,w)));
          const candidate=I.sub(I.mul(z,c),I.div(numer,p));
          lower=min(lower,candidate[0]);state='stationary_or_endpoint';
        }
      }
    }
  }
  lower=max(lower,old.offset_support_lower);
  return {offset_support_lower:lower,positive:lower>0n,state,panels_per_side:panels};
}
module.exports={minimumSupport, cubeRoot};

if(require.main===module){
  const q=I.rat, major=q(69,80), tube=q(739,2000), rho=q(1,2), z=q(1,2);
  const n=[q(-4,13),q(12,13),q(3,13)];
  const old=offsetSupport(rho,z,n,major,tube,2);
  const fresh=minimumSupport(rho,z,n,major,tube,2);
  if(old.positive || !fresh.positive || fresh.offset_support_lower<=q(3037,1000000)[1])
    throw Error('stationary support regression');
  console.log(JSON.stringify({units:'2^-128',old:String(old.offset_support_lower),
    stationary:String(fresh.offset_support_lower),case:fresh.state}));
}
