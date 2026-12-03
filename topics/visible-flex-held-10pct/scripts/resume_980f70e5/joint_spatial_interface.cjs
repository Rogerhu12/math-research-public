"use strict";
const g=require("./joint_positive_annulus_guard.cjs"),{algebra}=require("./joint_interface_wiener.cjs"),{hex}=require("./raw100_inward_height.cjs");
function verify(inside,outer,raw,geo,options={}){
 const original="988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278",oldJet=options.refined?"cca2eedd0b9fb53a7df4981121497ea516e5945e3df9f3aed52bc45cb2447566":"c0a415ba0c14f4547e745039472dd44d989d8a7addc19da345c2c5fc22b569c4";
 if(!options.test&&(inside.jet!==oldJet||inside.canonical!==original||outer.canonical_curve!==original||outer.exact_radius!==(options.inner?"9/500":"1283/5000")))throw Error("Different material port");
 const K=options.order||384,H=algebra(K,g),{unit,add,mul,sc,inverse,upper,sup,dsup,d2sup,primitive}=H,{q,Q,fl,dec,SCALE}=g;
 const neg=a=>sc(a,q(-1)),sub=(a,b)=>add(a,b,-1n),sum=xs=>xs.slice(1).reduce((a,b)=>add(a,b),xs[0]);
 const radius=options.inner?q(9,500):q(1283,5000),R=fl(hex(raw.R_hex)),W=fl(hex(raw.W_hex)),co=geo.coefficients_hex.map(w=>fl(hex(w))),metric=g.metricRange(radius,R,W,co,options.inner ? .0179 : .2565),E=metric[1],Ep=metric[2].mul(q(2)).div(radius);
 const cv=a=>typeof a==="string"?q(...a.split("/")):typeof a==="number"?fl(a):a;
 function wave(a,axis,d){const sine=axis===1,ks=a.map((_,i)=>2*i+(axis<2?1:0)),toSin=(sine+d)%2,negate=(sine?(d%4>=2):(d%4===1||d%4===2));
  return H.series(a.map((v,i)=>cv(v).mul(q(ks[i]).pow(d)).mul(q(negate?-1:1))),ks,toSin);}
 const C=(i,b,d=0)=>wave(outer.jet[i][b],i,d),w=(options.inner?inside.first:inside.last).map(a=>a.map(cv)),height=w[0].slice();height[0]=height[0].add(cv(inside.base));
 const Z=wave(height,2,0),s=wave(w[1],2,0),sr=wave(w[2],2,0),sTheta=wave(w[1],2,1),t=sc(wave(height,2,1),q(1).div(radius)),u=sc(wave(height,2,2),q(1).div(radius)),tr=sc(sub(sTheta,t),q(1).div(radius));
 const l2=sub(unit,mul(t,t)),il2=inverse(l2,false),il=inverse(l2,true),l=mul(l2,il),D=sub(l2,sc(mul(s,s),q(1).div(E))),iS=sc(inverse(D,false),q(1).div(E)),iRootS=sc(inverse(D,true),q(1).div(E.sqrt())),rootS=mul(sc(D,E),iRootS);
 const L=sc(l,radius),iL=sc(il,q(1).div(radius)),A=neg(mul(mul(s,t),il)),B=mul(rootS,il),om=mul(add(unit,mul(mul(s,u),il2)),iRootS);
 const bt=mul(B,add(mul(neg(add(mul(s,sTheta),sc(mul(t,u),E))),iS),mul(mul(t,u),il2)));
 const c=mul(sub(mul(A,om),bt),iL);
 const Ar=neg(add(mul(mul(sr,t),il),mul(mul(s,tr),mul(il,il2))));
 const halfSr=sub(sc(l2,Ep.div(q(2))),add(mul(s,sr),sc(mul(t,tr),E)));
 const Br=mul(B,add(mul(halfSr,iS),mul(mul(t,tr),il2)));
 const phase=primitive(om),[sp,cp]=H.sincos(phase);
 const ct=H.series([q(1)],[1],false),st=H.series([q(1)],[1],true);
 const real=sub(mul(ct,cp),mul(st,sp)),imag=add(mul(st,cp),mul(ct,sp)),T=[neg(imag),real],N=[real,imag];
 const vec=(a,b)=>T.map((x,j)=>add(mul(a,x),mul(b,N[j])));
 const Xs=vec(A,B),Xss=vec(add(Ar,mul(B,c)),sub(Br,mul(A,c)));
 const D0t=T.map((x,j)=>sub(mul(L,x),C(j,0,1))),D0=D0t.map(primitive),D1=Xs.map((x,j)=>sub(x,C(j,1))),D2=Xss.map((x,j)=>sub(x,C(j,2)));
 D0.push(sub(Z,C(2,0)));D1.push(sub(s,C(2,1)));D2.push(sub(sr,C(2,2)));
 const cr=[0,1,2].map(i=>C(i,1)),cth=[0,1,2].map(i=>sc(C(i,0,1),q(1).div(radius))),dot=(a,b)=>sum(a.map((v,i)=>mul(v,b[i])));
 const normal=[0,1,2].map(i=>sub(mul(cr[(i+1)%3],cth[(i+2)%3]),mul(cr[(i+2)%3],cth[(i+1)%3])));
 const invN=inverse(dot(normal,normal),true),nh=normal.map(a=>mul(a,invN));
 const length=(a,fun)=>a.reduce((z,v)=>z.add(fun(v).pow(2)),q(0)).sqrt(),nTheta=length(nh,dsup),nThetaTheta=length(nh,d2sup),vmax=(options.test||options.inner)?q(0):dec(options.refined?".000000000001688168":".00000000000511947"),xmax=(options.test||options.inner)?q(0):dec(options.refined?".0000000000004176342":".000000000000850542");
 const phaseError=vmax.mul(q(355,226)),phaseDerivative=vmax.mul(q(2)),deltaT=radius.mul(phaseError.add(xmax));
 const se=dec("1.003"),vtheta=(options.test||options.inner)?q(0):dec("1.011").mul(q(400)).mul(dec(options.refined?".0000000002504112":".000000001199469")).mul(radius.pow(2).sub(q(9,500).pow(2))).div(q(2)),tangent=T.map(a=>mul(L,a));
 const step=length(tangent,dsup).mul(phaseError).add(radius.mul(phaseDerivative)).add(radius.sub(q(9,500)).mul(se.mul(vtheta).add(q(20).mul(vmax))));
 const err=[[deltaT.mul(q(355,226)),deltaT,step],...[Xs,Xss].map(v=>[length(v,sup).mul(phaseError),length(v,dsup).mul(phaseError).add(length(v,sup).mul(phaseDerivative)),length(v,d2sup).mul(phaseError).add(length(v,dsup).mul(phaseDerivative).mul(q(2))).add(length(v,sup).mul(vtheta.add(phaseDerivative.pow(2))))])];
 const number=x=>Number(x.h)/Number(SCALE),records=[];
 for(const [i,d]of [D0,D1,D2].entries()){
  const a=dot(d,nh),tan=d.map((z,k)=>sub(z,mul(a,nh[k]))),[e,et,ett]=err[i],theta=length(d,dsup).add(et);
  const nn2=d2sup(a).add(ett).add(nTheta.mul(et).mul(q(2))).add(nThetaTheta.mul(e));
  const tt2=length(tan,d2sup).add(ett).add(nTheta.mul(et).mul(q(4))).add(nThetaTheta.add(nTheta.pow(2)).mul(e).mul(q(2)));
  const at=d.map(z=>{const value=z.ph?0n:z.c.reduce((a,b)=>a+b,0n);const exact=g.Q.box((value-z.e)*H.B-e.h,(value+z.e)*H.B+e.h);return [exact.l.toString(),exact.h.toString()];});
  records.push({radial_derivative:i,vector:number(length(d,sup).add(e)),theta:number(theta),normal:number(sup(a).add(e)),normal_theta_theta:number(nn2),tangent_theta_theta:number(tt2),normal_theta:number(dsup(a).add(et).add(nTheta.mul(e))),tangent:number(length(tan,sup).add(e)),tangent_theta:number(length(tan,dsup).add(et).add(nTheta.mul(e).mul(q(2)))),components:d.map(z=>number(sup(z).add(e))),origin:at});
 }
 return {canonical:inside.canonical,inside:inside.jet,outer_R:outer.exact_radius,order:K,phase_error:number(phaseError),frame_normal_theta:number(nTheta),frame_normal_theta_theta:number(nThetaTheta),metric_E:[Number(E.l)/Number(SCALE),number(E)],scale:SCALE.toString(),origin_enclosures:"directed integer endpoints divided by scale",records};
}
module.exports={verify};
if(require.main===module){
 const fs=require("node:fs"),path=require("node:path"),[work,base,geom,out]=process.argv.slice(2),read=x=>JSON.parse(fs.readFileSync(x)),kit=require("./joint_positive_height.cjs"),id=require("./joint_988d_positive_annulus.cjs").ids;
 for(const [p,sha]of [[base,id.raw],[geom,id.geo],[path.join(work,"collar","collar.json"),"64c172799c2c89520ca91ea2e611dabfce906844de205349d5b01c2752c9658b"]])if(kit.hash(fs.readFileSync(p))!==sha)throw Error("Changed original source "+p);
 const full=read(path.join(work,"626.json")),edge=read(path.join(work,"626-edge.json")),original=read(path.join(work,"outer-rational.json"));
 if(kit.hash(kit.words(full.jets.flat(2)))!==edge.jet||edge.jet!=="c0a415ba0c14f4547e745039472dd44d989d8a7addc19da345c2c5fc22b569c4"||full.canonical!==id.canonical||full.base!==edge.base||JSON.stringify(edge.last)!==JSON.stringify(full.jets.at(-1)))throw Error("Different inner field or edge");
 const originalRaw=read(path.join(work,"collar","raw.json"));
 if(kit.hash(Buffer.from(JSON.stringify(require("./joint_cap_extended_dirichlet.cjs").canonical(originalRaw))+"\n"))!==id.canonical)throw Error("Different outer marked raw");
 const direct=require("./common_finite_collar_verify.cjs").exactInner(originalRaw,read(path.join(work,"collar","collar.json")));
 if(JSON.stringify(direct.jet)!==JSON.stringify(original.jet)||original.exact_radius!==direct.exact_radius)throw Error("Different rational outer field restriction");
 const result=verify(edge,original,read(base),read(geom));fs.writeFileSync(out,JSON.stringify(result)+"\n");console.log(JSON.stringify(result));
}
