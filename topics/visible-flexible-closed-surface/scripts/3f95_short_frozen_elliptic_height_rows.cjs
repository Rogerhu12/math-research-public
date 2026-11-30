"use strict";

// Target-only Gram connection and Gaussian curvature from a literal native jet list.
// This evaluator receives sampled physical jets. It provides no interval certificate.
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function metric(physical){
 if(physical.length!==48)throw Error("all 48 native material phases are required");
 const z=Array(10).fill(0);
 for(const [,v,u,a,b,c] of physical){
  const r=[dot(v,v),dot(v,u),dot(u,u),dot(a,c)-dot(b,b),dot(a,v),dot(a,u),dot(b,v),dot(b,u),dot(c,v),dot(c,u)];
  r.forEach((q,i)=>z[i]+=q/48);
 }
 const [E,F,G,d,...w]=z,det=E*G-F*F;
 if(!(det>0))throw Error("positive frozen metric");
 const gamma=Array.from({length:3},(_,i)=>[(G*w[2*i]-F*w[2*i+1])/det,(E*w[2*i+1]-F*w[2*i])/det]);
 const kdet=d-dot(gamma[2],w.slice(0,2))+dot(gamma[1],w.slice(2,4));
 return {E,F,G,det,gamma,K:kdet/det};
}
function covariant(m,z){
 return z.slice(3).map((v,i)=>v-m.gamma[i][0]*z[1]-m.gamma[i][1]*z[2]);
}
function price(m,z,sign,rho){
 const h=covariant(m,z),k=m.F/m.E,d=m.G-k*m.F;
 const l=sign*h[0]/m.E,b=sign*(h[1]-k*h[0])/Math.sqrt(m.E*d),n=sign*(h[2]-2*k*h[1]+k*k*h[0])/d;
 const g=(m.G*z[1]-m.F*z[2])/m.det,j=(m.E*z[2]-m.F*z[1])/m.det;
 const nz=Math.sqrt(1-g*z[1]-j*z[2]);
 if(!(nz>0)||!(rho>0)||!(m.K>0)||Math.abs(sign)!==1)throw Error("elliptic upward graph");
 const angle=Math.atan2(-2*b,n-l)/2,sv=Math.sin(angle),cu=Math.cos(angle);
 const v=cu/Math.sqrt(m.E)-k*sv/Math.sqrt(d),u=sv/Math.sqrt(d),q=[v*v,2*v*u,u*u];
 const rhs=m.K*nz/rho,shape=sign*dot(q,h),r=m.K/(rho*nz);
 const J=[0,sign*dot(q,m.gamma.map(i=>i[0]))-r*g,sign*dot(q,m.gamma.map(i=>i[1]))-r*j,...q.map(a=>-sign*a)];
 return {K:m.K,nz,sense:sign,H:h,lambda:shape,line:[v,u],lower:rhs,deficiency:rhs-shape,Jac:J};
}
function main(){
 const outer=require("./3f95_r262_spatial_wing_ring_rotations.cjs");
 const F=require("./3f95_strong_unequal_packet_cooriented_first_moment.cjs");
 const native=require("./3f95_strong_unequal_packet_cooriented_gauss_atlas.cjs");
 const xs=[.114,.12238,.15,.17,.22,.23864,.252,.3,.35,.358865,.395,.415];
 const ys=Array.from({length:8},(_,j)=>[.0002,.00357,.00714,.015,.03,.238,.46886,.476,.5,.524,.53114,.762,.98969,.99286,.99643,.9998].map(u=>.0097*(j-4+u))).flat();
 const ts=[0,Math.PI/4,Math.PI/2,3*Math.PI/4,Math.PI];
 const actual=outer.create({ys,phases:ts,ng:5,held:false}),S=F.source();
 const ref=Array.from({length:48},(_,k)=>native.nativePhase(S,k*Math.PI/48,ys,4,5));
 let count=0,yyViolation=0,matrixViolation=0,best=null;
 for(const x of xs){
  const ring=actual.ring(x);const source=ref.map(p=>p.sample(x));
  for(let i=0;i<ys.length;i++){
   const m=metric(source.map(v=>v[i]));
   if(m.K<=.001)continue;
   const first=ring.jets[0][i].map(v=>v[2]);const sg=covariant(m,first)[2]<0?-1:1;
   for(let k=0;k<ts.length;k++){
    const z=ring.jets[k][i].map(v=>v[2]),p=price(m,z,sg,9.033);
    count++;if(p.lower*m.G>sg*p.H[2])yyViolation++;if(p.deficiency>0)matrixViolation++;
    if(!best||p.deficiency>best.p.deficiency)best={x,y:ys[i],t:ts[k],p,z,m};
   }
  }
 }
 const q=best.p,delta=[0,.73,-.24,.31,-.19,.16],ep=1e-7;
 const get=s=>price(best.m,best.z.map((v,i)=>v+s*delta[i]),q.sense,9.033).deficiency;
 const fd=(get(ep)-get(-ep))/(2*ep),j=dot(q.Jac,delta);
 if(Math.abs(fd-j)>3e-8)throw Error("true active elliptic eigenline derivative");
 return {sites:count,transverse_deficient:yyViolation,matrix_deficient:matrixViolation,worst:best,active_jacobian:j,central_difference:fd};
}
module.exports={metric,covariant,price,main};
if(require.main===module)console.log(JSON.stringify(main()));
