'use strict';
const B=require('./four_roll_bridge'),W=require('./four_roll_world'),I=require('./four_roll_receiver'),P=require('./four_roll_positive_port'),{gate}=require('./four_roll_flat_gate');
const blend=(raw,core,g)=>B.lift(g,raw.map((v,j)=>v-core[j])).map((v,j)=>v+core[j]);
function rows(cap,inp,m,J,nr,nq,held,p){
 const list=B.rowFactory(cap,inp,m,J,nr,nq,held,p),off=1+m*(J+1),S=inp.span,scale=[S*S,S,S*S,1,S,S*S];
 for(let i=0;i<list.length;i++){let l=list[i],q=(i%nq+.5)*Math.PI/(2*nq),g=gate(l.t,...p.gate);
  l.base=B.lift(g,l.base);for(let j=0;j<off;j++)l.B[j]=B.lift(g,l.B[j]);
  for(let j=0;j<=p.deg;j++){let c=B.rollBasisJet(l.r,q,inp,'x',j,p.deg).map((v,k)=>v/scale[k]);l.B[off+j]=blend(l.B[off+j],c,g);}
 }return list;
}
function heightProvider(cap,inp,coef,m,J,p){
 const get=W.heightProvider(cap,inp,coef,m,J,p),c=coef.slice(1+m*(J+1)),S=inp.span,scale=[S*S,S,S*S,1,S,S*S];
 return r=>{const old=get(r),g=gate((r-inp.rho)/S,...p.gate);
  return q=>{let v=new Float64Array(6);for(let j=0;j<c.length;j++){let b=B.rollBasisJet(r,q,inp,'x',j,p.deg);for(let k=0;k<6;k++)v[k]+=c[j]*b[k]/scale[k];}
   return blend(old(q).map((v,k)=>v/scale[k]),v,g).map((a,k)=>a*scale[k]);};};
}
function finiteRoot(fn,r,Q){
 const a=[];for(let i=0;i<Q;i++){let z=fn((i+.5)*Math.PI/(2*Q)),k=z[1],p=z[2]/r,d=1-p*p,b=d+k*z[5]/r;if(!(d>0&&b>0))throw Error('finite target loses rank');a.push([d,b/d,k*k]);}
 const residual=e=>a.reduce((s,[d,b,kk])=>s+b/Math.sqrt(e*d-kk),0)/Q-1;
 let lo=Math.max(...a.map(w=>w[2]/w[0]))+1e-14,hi=Math.max(2,2*lo);if(!(residual(lo)>0))throw Error('bad squared-speed bracket');
 while(residual(hi)>0)hi*=2;for(let j=0;j<57;j++){let md=(lo+hi)/2;if(residual(md)>0)lo=md;else hi=md;}return (lo+hi)/2;
}
function canonical(cap,inp,x,m,J,p,Q=160){
 const get=heightProvider(cap,inp,x,m,J,p),old=I.oldPolar(inp),c=x.slice(1+m*(J+1)),cache=new Map();
 return r=>{
  if(cache.has(r))return cache.get(r);const t=(r-inp.rho)/inp.span;if(t<=p.gate[0])return 1;
  const chi=gate(t,...p.gate)[0]*t**4*(35+t*(-84+t*(70-20*t))),port=P.wrap(cap,r,48);
  const core=q=>{const z=new Float64Array(6);for(let j=0;j<c.length;j++){let b=B.rollBasisJet(r,q,inp,'x',j,p.deg);for(let k=0;k<6;k++)z[k]+=c[j]*b[k];}return z;};
  const eo=finiteRoot(q=>{let v=port(q);return [v.z,v.zr,v.zq,v.zrr,v.zrq,v.zqq];},r,Q),ei=finiteRoot(core,r,Q);
  let a=0,b=.3;for(let j=0;j<55;j++){let u=(a+b)/2;if(old(u).r<r)a=u;else b=u;}let slope=old((a+b)/2).p;
  const E=finiteRoot(get(r),r,Q)+(1-chi)*(1-ei)+chi*(1/slope**2-eo);if(!(E>0))throw Error('nonpositive metric');cache.set(r,E);return E;
 };
}
module.exports={rows,heightProvider,canonical,gate};
