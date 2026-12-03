"use strict";
/* Euclidean vector posterior accounting. Actual F is orthogonal; the single
 * frame bound controls its operator distance from the finite Fhat. A/B and
 * Au/Bu are the paid Euclidean body-vector bounds, never per-coordinate balls.
 * Arithmetic enclosures of the original finite centers remain independent.
 */
const fr=require("./common_finite_collar_frenet.cjs"),dev=require("./certified_developable_terminal_series.cjs"),u=require("./uniform_shoulder_terminal_jets.cjs");
const q=fr.q,parse=u.parse,zero=()=>u.constant(q(0));
function posteriorSixJetBundles(input,target,options={}){
 const post=Object.fromEntries(["frame","position","A","B","Au","Bu"].map(k=>[k,parse(input.posterior[k])]));
 for(const [key,value]of Object.entries(post))if(value.n<0n)throw Error("Negative original vector posterior: "+key);
 const weightedCache=new Map(),uniformCache=new Map(),key=(x,d)=>JSON.stringify({trace:x,order:d});
 const rawWeighted=options.composeTrace||u.composeTrace;
 const weighted=(trace,phase,d=0)=>{const k=key(trace,d);if(!weightedCache.has(k))weightedCache.set(k,rawWeighted(trace,phase,d));return weightedCache.get(k);};
 const rawUniform=options.composeUniformTrace||((trace,phase,d=0)=>u.fromWeighted(weighted(trace,phase,d)));
 const uniform=(trace,phase,d=0)=>{const k=key(trace,d);if(!uniformCache.has(k))uniformCache.set(k,rawUniform(trace,phase,d));const v=uniformCache.get(k);if(!(v instanceof u.Uniform))throw Error("Finite trace lost C0 semantics");return v;};
 const exactCenters={...input,posterior:Object.fromEntries(Object.keys(post).map(k=>[k,"0/1"]))};
 const base=u.posteriorSixJetBundles(exactCenters,target,{composeTrace:weighted,composeUniformTrace:uniform});
 const r=dev.intervalScalar(input.radius_center,input.radius_error),ri=dev.inverse(r);
 const M=weighted(input.M,target.phase),Mu=weighted(input.M,target.phase,1),Muu=weighted(input.M,target.phase,2);
 const N=weighted(input.N,target.phase),Nu=weighted(input.N,target.phase,1),Nuu=weighted(input.N,target.phase,2),Ni=dev.inverse(N.neg()).neg();
 const L=M.mul(M).mul(Ni),Lu=M.mul(Mu).mul(Ni).scale(q(2)).sub(M.mul(M).mul(Nu).mul(Ni).mul(Ni));
 const Luu=Mu.mul(Mu).add(M.mul(Muu)).mul(Ni).scale(q(2))
  .sub(M.mul(Mu).mul(Nu).mul(Ni).mul(Ni).scale(q(4)))
  .sub(M.mul(M).mul(Nuu).mul(Ni).mul(Ni))
  .add(M.mul(M).mul(Nu).mul(Nu).mul(Ni).mul(Ni).mul(Ni).scale(q(2)));
 const body=input.body.map(x=>uniform(x,target.phase)),bodyU=input.body.map(x=>uniform(x,target.phase,1));
 const [a,b,c,P,Qb,Sb]=body,[au,bu,cu,Pu,Qu,Su]=bodyU;
 const R=u.fromWeighted(r),RI=u.fromWeighted(ri),RP=u.fromWeighted(dev.intervalScalar(input.radial_slope_center,input.radial_slope_error));
 const MM=u.fromWeighted(M),NN=u.fromWeighted(N),MU=u.fromWeighted(Mu),NU=u.fromWeighted(Nu);
 const alpha=RP.add(c),beta=MM.sub(b),gamma=NN.mul(RI).add(a);
 const W=R.add(Qb),w=[P,W,Sb],omega=u.vectorBound([alpha,beta,gamma]),wn=u.vectorBound(w);
 const Aone=[zero(),alpha,beta];
 const Atwo=[alpha.mul(alpha).add(beta.mul(beta)).neg(),cu.sub(beta.mul(gamma)),alpha.mul(gamma).add(MU).sub(bu)];
 const none=[beta.neg(),gamma.neg(),zero()];
 const ntwo=[MU.neg().add(bu).add(gamma.mul(alpha)),beta.mul(alpha).neg().sub(NU.mul(RI)).sub(au),beta.mul(beta).add(gamma.mul(gamma)).neg()];
 const Xtwo=[Pu.sub(alpha.mul(W)).sub(beta.mul(Sb)),Qu.add(alpha.mul(P)).sub(gamma.mul(Sb)),Su.add(beta.mul(P)).add(gamma.mul(W))];
 const LL=u.fromWeighted(L),LU=u.fromWeighted(Lu),LUU=u.fromWeighted(Luu);
 const Xssone=u.vectorAdd(u.vectorScale(LL,none),[zero(),zero(),LU]);
 const Xsstwo=u.vectorAdd(u.vectorAdd(u.vectorScale(LL,ntwo),u.vectorScale(LU.scale(q(2)),none)),[zero(),zero(),LUU]);
 const {frame:E,position:Z,A,B,Au,Bu}=post;
 const connectionSecond=Au.add(A.mul(omega.mul(q(2)).add(A)));
 const positionSecond=Bu.add(omega.add(A).mul(B)).add(A.mul(wn));
 const l=LL.bound(),lu=LU.bound();
 const posterior=[
  [Z,B.add(E.mul(wn)),positionSecond.add(E.mul(u.vectorBound(Xtwo)))],
  [E,A.add(E.mul(u.vectorBound(Aone))),connectionSecond.add(E.mul(u.vectorBound(Atwo)))],
  [l.mul(E),l.mul(A).add(E.mul(u.vectorBound(Xssone))),lu.mul(A).mul(q(2)).add(l.mul(connectionSecond)).add(E.mul(u.vectorBound(Xsstwo)))]
 ];
 return {...base,posterior_vectors:posterior.map(row=>row.map(v=>v.toString())),
  posterior_vector_scope:"Euclidean bounds for each explicit jet; frame input is an operator norm upper bound, including any Frobenius upper bound",
  posterior_coefficients:{connection_norm:omega.toString(),position_body_norm:wn.toString(),connection_second_error:connectionSecond.toString(),position_second_error:positionSecond.toString()},
  scope:"Original finite centers plus one paid Euclidean posterior per vector; no posterior differentiation"};
}
module.exports={posteriorSixJetBundles};
