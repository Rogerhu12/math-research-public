'use strict';
const World=require('./four_roll_world'),I=require('./four_roll_receiver'),P=require('./four_roll_positive_port'),B=require('./four_roll_bridge');
// The 160 (or chosen Q) positive quadrature weights are part of the literal
// metric input. True exterior K,r,p are untouched by subsequent cap refinement.
module.exports=function canonical(cap,input,x,m,J,p,Q=160){
 const e=World.freeze(cap,input,x,m,J,p,Q),old=I.oldPolar(input),c=x.slice(1+m*(J+1)),cache=new Map();
 function root(get,r){const a=[];for(let i=0;i<Q;i++){const z=get((i+.5)*Math.PI/(2*Q)),k=z[1],v=z[2]/r,d=1-v*v,b=d+k*z[5]/r;
  if(!(d>0&&b>0))throw Error('metric reference rank');a.push([d,b/d,k*k]);}
  const f=E=>a.reduce((s,[d,b,kk])=>s+b/Math.sqrt(E*d-kk),0)/Q-1;
  let lo=Math.max(...a.map(v=>v[2]/v[0]))+1e-14,hi=Math.max(2,2*lo);if(!(f(lo)>0))throw Error('metric reference bracket');while(f(hi)>0)hi*=2;
  for(let k=0;k<56;k++){let md=(lo+hi)/2;if(f(md)>0)lo=md;else hi=md;}return (lo+hi)/2;
 }
 return r=>{
  if(cache.has(r))return cache.get(r);const t=(r-input.rho)/input.span,H=t**4*(35+t*(-84+t*(70-20*t))),port=P.wrap(cap,r,48);
  if(t< -1e-12||t>1+1e-12)throw Error('outside collar');
  const cc=q=>{let z=new Float64Array(6);for(let j=0;j<c.length;j++){let v=B.rollBasisJet(r,q,input,'x',j,p.deg);for(let k=0;k<6;k++)z[k]+=c[j]*v[k];}return z;};
  let l=0,h=.3;for(let k=0;k<56;k++){let a=(l+h)/2;if(old(a).r<r)l=a;else h=a;}
  const slope=old((l+h)/2).p,ec=root(cc,r),eo=root(q=>{let z=port(q);return [z.z,z.zr,z.zq,z.zrr,z.zrq,z.zqq];},r);
  const E=e(r)+(1-H)*(1-ec)+H*(1/slope**2-eo);if(!(E>0))throw Error('nonpositive frozen E');
  cache.set(r,E);return E;
 };
};
