"use strict";
// Full-cell directed Cartan compatibility and Cartesian Gram bounds.
const {SCALE,q,Q,fl,dec,measure,endTurns,closure,metricRange}=require('./joint_positive_annulus_guard.cjs');
const {hex}=require('./raw100_inward_height.cjs');
const {hash,words}=require('./joint_positive_height.cjs');
function metricUpper(rat,raw,geo){
 const R=fl(hex(raw.R_hex)),W=fl(hex(raw.W_hex)),co=geo.coefficients_hex.map(x=>fl(hex(x)));let bound=0n;
 for(let i=0;i<rat.length-1;i++){const a=q(...rat[i]),b=q(...rat[i+1]),mid=(rat[i][0]/rat[i][1]+rat[i+1][0]/rat[i+1][1])/2;
 const e=metricRange(Q.box(a.l,b.h),R,W,co,mid)[1];if(e.h>bound)bound=e.h;}
 if(bound>=dec(".005").add(q(1)).l)throw Error("Original metric span");return Number(bound)/Number(SCALE);
}
function transfer(w,raw,geo){
 const rat=w.radial,j=w.jets,n=j[0][0].length-1,L=rat.length-1,N=2**Math.ceil(Math.log2(1024*n/96));
 const rows=measure(j,rat,raw,geo,hex,Array.from({length:L},(_,k)=>k),N,128);
 const [zero]=endTurns(j,rat,raw,geo,hex,[[0,"0"]]);
 const g=closure(rows,rat,j).trial_gradient_upper;
 return {...integrate(w,rows,zero,g),target_E_upper:metricUpper(rat,raw,geo)};
}
function integrate(w,rows,spin,grad){
 const rat=w.radial;
 if(!(grad<.083&&rows.every((x,i)=>x[0]===i&&x[2]>0))||rat.length!==rows.length+1)throw Error("Gradient, convex direction, or grid");
 let turn=Q.box(BigInt(spin.scaled_lower),BigInt(spin.scaled_upper)).abs();
 const C=dec("1.011"),sqrtE=dec("1.003"),zero=q(0);
 let error=zero,worst=zero,peak=0;
 if(C.pow(2).mul(q(1).sub(dec(".083").pow(2)).pow(3)).l<=SCALE)throw Error("Curvature conversion");
 for(let i=0;i<rows.length;i++){
  const a=q(...rat[i]),b=q(...rat[i+1]),h=b.sub(a),f=fl(rows[i][1]).mul(C);
  // Integral_a^b[(t^2-a^2)/2]dt = a*h^2/2 + h^3/6.
  error=error.add(sqrtE.mul(turn.mul(h).add(f.mul(a.mul(h.pow(2)).div(q(2)).add(h.pow(3).div(q(6)))))));
  turn=turn.add(f.mul(h).mul(a.add(b)).div(q(2)));
  const bound=error.div(a);if(bound.h>worst.h){worst=bound;peak=i;}
 }
 const display=v=>Number(v.h)/Number(SCALE),x=worst;
 return {jet_sha256:hash(words(w.jets.flat(2))),row_sha256:hash(words(rows.flat())),gradient_upper:grad,
  maximum_abs_EF:Math.max(...rows.map(v=>v[1])),inner_mean_spin_upper:Math.max(Math.abs(spin.lo),Math.abs(spin.hi)),
  maximum_connection_error:display(turn),maximum_normalized_tangent_error:display(x),maximum_normalized_cross_gram:display(x),maximum_normalized_angular_gram:display(q(2).mul(x).add(x.pow(2))),
  maximum_relative_spectral_gram:display(q(3).mul(x).add(x.pow(2))),peak};
}
function chartPoints(w,raw,geo,angles,indices,splits){
 const kernel=require('./raw100_inward_height.cjs'),lat=kernel.lattice(angles);
 if(angles<512||!Number.isInteger(Math.log2(angles))||!Number.isInteger(splits)||splits<1||indices.some(i=>!Number.isInteger(i)||i<0||i>=angles))throw Error("Sampling request");
 const rat=w.radial,r=rat.map(x=>x[0]/x[1]),M=w.jets[0][0].length-1;
 const R=hex(raw.R_hex),W=hex(raw.W_hex),co=geo.coefficients_hex.map(hex);
 const polys=[];for(let i=0;i+1<r.length;i++){const h=r[i+1]-r[i],left=w.jets[i],right=w.jets[i+1],cc=[];
  for(let k=0;k<=M;k++){const a=left[0][k],b=h*left[1][k],c=h*h*left[2][k]/2,D=(right[0][k]-a)-b-c,V=h*right[1][k]-b-2*c,A=h*h*right[2][k]-2*c;
   cc.push([a,b,c,10*D-4*V+A/2,-15*D+7*V-A,6*D-3*V+A/2]);}polys.push(cc);}
 function wave(theta){return Array.from({length:M+1},(_,k)=>[Math.cos(2*k*theta),Math.sin(2*k*theta)]);}
 function values(i,t,cs){const h=r[i+1]-r[i],radius=r[i]+h*t,E=kernel.radial(radius,R,W,co)[0];let z=0,s=0,dz=0,ddz=0,st=0;
  for(let k=0;k<=M;k++){const [a,b,c,d,e,f]=polys[i][k],u=a+t*(b+t*(c+t*(d+t*(e+t*f)))),v=(b+t*(2*c+t*(3*d+t*(4*e+t*5*f))))/h,[C,S]=cs[k],j=2*k;
   z+=u*C;s+=v*C;dz-=j*u*S;ddz-=j*j*u*C;st-=j*v*S;}
  const tau=dz/radius,tt=ddz/radius,l2=1-tau*tau,l=Math.sqrt(l2),ed=E-s*s-E*tau*tau,sq=Math.sqrt(ed),a=-s*tau/l,b=sq/l;
  const omega=(1+s*tt/l2)/sq,bt=b*((-s*st-E*tau*tt)/ed+tau*tt/l2);
  return {z:z+w.base,a,b,L:radius*l,omega,c:(a*omega-bt)/(radius*l)};
 }
 const omega=new Float64Array(angles),L=new Float64Array(angles);
 for(let i=0;i<angles;i++){const v=values(0,0,wave(i*2*Math.PI/angles));omega[i]=v.omega;L[i]=v.L;}
 const corr=lat.antiderivative(omega),phase=Array.from(corr,(v,i)=>Math.PI/2+2*Math.PI*i/angles+v);
 const X=lat.antiderivative(phase.map((v,i)=>L[i]*Math.cos(v))),Y=lat.antiderivative(phase.map((v,i)=>L[i]*Math.sin(v)));
 const out=[];for(const j of indices){const theta=2*Math.PI*j/angles,cs=wave(theta);let phi=phase[j],x=X[j]-X[angles/2]/2,y=Y[j]-Y[angles/2]/2;
  const curve=[[r[0],x,y,values(0,0,cs).z,phi]];
  function direction(v,p){return [v.a*Math.cos(p)+v.b*Math.sin(p),v.a*Math.sin(p)-v.b*Math.cos(p)];}
  for(let i=0;i<polys.length;i++){const h=(r[i+1]-r[i])/splits;
   for(let j=0;j<splits;j++){const u=values(i,j/splits,cs),v=values(i,(j+.5)/splits,cs),t=values(i,(j+1)/splits,cs);
    const k1=direction(u,phi),k2=direction(v,phi+h*u.c/2),k3=direction(v,phi+h*v.c/2),k4=direction(t,phi+h*v.c);
    x+=h*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6;y+=h*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6;phi+=h*(u.c+4*v.c+t.c)/6;}
   curve.push([r[i+1],x,y,values(i,1,cs).z,phi]);
  }out.push({theta,curve});
 }return {angular_nodes:angles,radial_substeps:splits,samples:out};
}
function coarse(w,raw,geo){
 const id=hash(words(w.jets.flat(2)));
 if(!['85a26b4256e3ec26a7d375f6b69850c9fdf74f8e9300a5428e78e57e9c34a8a2','c0a415ba0c14f4547e745039472dd44d989d8a7addc19da345c2c5fc22b569c4'].includes(id))throw Error("Different fine mean or curve");
 const radial=w.radial.filter((_,i)=>i%2===0),jets=w.jets.filter((_,i)=>i%2===0);
 const {collocationTrial}=require('./joint_quintic_equation.cjs');
 const z=collocationTrial({rat:radial,jets},raw,geo,require('./raw100_inward_height.cjs'),{angles:256,steps:20});
 return {...w,radial,jets:z.jets,coarse_return:{input_jet:id,history:z.history}};
}
module.exports={transfer,integrate,metricUpper,chartPoints,coarse};
if(require.main===module){
 const fs=require('node:fs'),[action,ri,gi,wi,oi,sub]=process.argv.slice(2),read=(p,id)=>{const x=fs.readFileSync(p);if(id&&hash(x)!==id)throw Error("Scientific input "+p);return JSON.parse(x);};
 const w=read(wi),raw=read(ri,'9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7'),geo=read(gi,'acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5');
 if(![require('./joint_cbb_positive_annulus.cjs').ids.canonical,require('./joint_988d_positive_annulus.cjs').ids.canonical,require('./joint_common_positive_annulus.cjs').ids.canonical].includes(w.canonical))throw Error("Unknown annulus");
 const z=action==="verify"?transfer(w,raw,geo):action==="coarse"?coarse(w,raw,geo):action==="points"?chartPoints(w,raw,geo,1024,[0,64,128,256,512],Number(sub||2)):null;
 if(!z)throw Error("Expected coarse, verify or points");fs.writeFileSync(oi,JSON.stringify(z)+"\n");
}

