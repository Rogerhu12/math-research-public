"use strict";
/*
 * C0-only terminal jet enclosures. A Uniform value encloses a real function by
 * a finite Laurent center plus an absolute SUPREMUM error. Its error is never
 * passed to composeFinite, differentiated, or called a weighted C2 remainder.
 * The inherited integer Ball multiplication is still valid here: weighted
 * center norms bound the uniform norms in every cross-error product.
 */
const fr=require("./common_finite_collar_frenet.cjs");
const dev=require("./certified_developable_terminal_series.cjs");
const {Q}=require("./keep_macro_variable_anisotropy.cjs");
const SCALE=dev.SCALE,LIMIT=dev.LIMIT,LENGTH=dev.LENGTH,q=fr.q;
const abs=x=>x<0n?-x:x,ceil=(n,d)=>n>=0n?(n+d-1n)/d:-((-n)/d);
const parse=x=>typeof x==="string"?new Q(...x.split("/")):x;
function sqrtUp(x,bits=160){
 x=parse(x);if(x.n<0n)throw Error("Negative squared error");if(!x.n)return q(0);
 const d=1n<<BigInt(bits),n=(x.n*d*d+x.d-1n)/x.d;
 let y=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const z=(y+n/y)/2n;if(z>=y)break;y=z;}
 return q(y*y<n?y+1n:y,d);
}
const max=(a,b)=>a.cmp(b)>=0?a:b;
const SUP_ONLY=new WeakSet();
class Uniform{
 constructor(centerAndSup){this.value=new fr.Ball(centerAndSup.re,centerAndSup.im,centerAndSup.err);SUP_ONLY.add(this.value);}
 add(b){return new Uniform(this.value.add(b.value));}
 sub(b){return new Uniform(this.value.sub(b.value));}
 neg(){return new Uniform(this.value.neg());}
 mul(b){return new Uniform(this.value.mul(b.value));}
 scale(c){return new Uniform(this.value.scale(parse(c)));}
 center(){return new Uniform(this.value.center());}
 addSup(radius){radius=parse(radius);if(radius.n<0n)throw Error("Negative C0 radius");const a=this.value;return new Uniform(new fr.Ball(a.re,a.im,a.err+ceil(radius.n*SCALE,radius.d)));}
 bound(){return fr.dnorm(this.value,0);}
 error(){return q(this.value.err,SCALE);}
}
const fromWeighted=a=>{if(SUP_ONLY.has(a))throw Error("A C0-only remainder is not a weighted input");return new Uniform(a);};
const constant=a=>fromWeighted(dev.scalar(parse(a)));
const vectorAdd=(a,b)=>a.map((x,i)=>x.add(b[i]));
const vectorNeg=a=>a.map(x=>x.neg());
const vectorSub=(a,b)=>vectorAdd(a,vectorNeg(b));
const vectorScale=(c,a)=>a.map(x=>c.mul(x));
const dot=(a,b)=>a.reduce((s,x,i)=>s.add(x.mul(b[i])),constant(q(0)));
const vectorBound=a=>sqrtUp(a.reduce((s,x)=>s.add(x.bound().pow(2)),q(0)));
const vectorError=a=>sqrtUp(a.reduce((s,x)=>s.add(x.error().pow(2)),q(0)));
function weightedDerivativeToUniform(a,order){
 if(SUP_ONLY.has(a))throw Error("Cannot differentiate a C0-only posterior remainder");
 if(![0,1,2].includes(order))throw Error("Only two derivatives of the weighted input are paid");
 const re=[],im=[];
 for(let k=-LIMIT;k<=LIMIT;k++){
  const r=a.re[k+LIMIT],s=a.im[k+LIMIT],K=BigInt(k);
  re.push(order===0?r:order===1?-K*s:-K*K*r);
  im.push(order===0?s:order===1?K*r:-K*K*s);
 }
 return new Uniform(new fr.Ball(re,im,16n**BigInt(order)*a.err));
}
function physicalBundle(weightedVector,V){
 const v=fromWeighted(V),vt=weightedDerivativeToUniform(V,1),a=weightedVector.map(x=>weightedDerivativeToUniform(x,0)),at=weightedVector.map(x=>weightedDerivativeToUniform(x,1)),att=weightedVector.map(x=>weightedDerivativeToUniform(x,2));
 return [a,vectorScale(v,at),vectorAdd(vectorScale(v.mul(v),att),vectorScale(v.mul(vt),at))];
}
function finiteDerivative(input,order){
 if(![0,1,2].includes(order))throw Error("Finite physical trace derivative order");
 const modes=input.modes.slice(),coefficients=input.coefficients.map(parse),sine=!!input.sine;
 if(order===0)return {modes,coefficients,sine};
 if(order===2)return {modes,coefficients:coefficients.map((c,i)=>c.mul(q(-(BigInt(modes[i])**2n)))),sine};
 return {modes,coefficients:coefficients.map((c,i)=>c.mul(q(BigInt(modes[i])*(sine?1n:-1n)))),sine:!sine};
}
function composeTrace(input,phase,order=0){
 const f=finiteDerivative(input,order);
 if(f.sine&&f.modes.includes(0)){
  const i=f.modes.indexOf(0);if(f.coefficients[i].n!==0n)throw Error("A nonzero sine constant was introduced");
  f.modes.splice(i,1);f.coefficients.splice(i,1);
 }
 return dev.composeFinite(f.modes,f.coefficients,f.sine,phase).value;
}
function posteriorSixJetBundles(input,target,options={}){
 if(input.chart_inactive!==true||input.rpp_exact_zero!==true)throw Error("The true constant-slope and inactive material chart must be paid");
 const compose=options.composeTrace||composeTrace;
 const composeUniform=options.composeUniformTrace||((trace,phase,order=0)=>fromWeighted(compose(trace,phase,order)));
 const uniform=(trace,order=0)=>{const value=composeUniform(trace,target.phase,order);if(!(value instanceof Uniform))throw Error("A body trace must retain explicit C0 semantics");return value;};
 const state=input.posterior;
 for(const key of ["frame","position","A","B","Au","Bu"])if(parse(state[key]).n<0n)throw Error("Negative posterior bound");
 const r=dev.intervalScalar(input.radius_center,input.radius_error),ri=dev.inverse(r),rp=dev.intervalScalar(input.radial_slope_center,input.radial_slope_error);
 const M=compose(input.M,target.phase),Mu=compose(input.M,target.phase,1),Muu=compose(input.M,target.phase,2);
 const N=compose(input.N,target.phase),Nu=compose(input.N,target.phase,1),Nuu=compose(input.N,target.phase,2),Ni=dev.inverse(N.neg()).neg();
 const L=M.mul(M).mul(Ni),Lu=M.mul(Mu).mul(Ni).scale(q(2)).sub(M.mul(M).mul(Nu).mul(Ni).mul(Ni));
 const Luu=Mu.mul(Mu).add(M.mul(Muu)).mul(Ni).scale(q(2))
  .sub(M.mul(Mu).mul(Nu).mul(Ni).mul(Ni).scale(q(4)))
  .sub(M.mul(M).mul(Nuu).mul(Ni).mul(Ni))
  .add(M.mul(M).mul(Nu).mul(Nu).mul(Ni).mul(Ni).mul(Ni).scale(q(2)));
 const finite=input.cartesian.map(x=>compose(x,target.phase));
 const X=finite.slice(0,3).map(x=>fromWeighted(x).addSup(state.position));
 const A=finite.slice(3,6).map(x=>fromWeighted(x).addSup(state.frame)),T=finite.slice(6,9).map(x=>fromWeighted(x).addSup(state.frame)),normal=finite.slice(9,12).map(x=>fromWeighted(x).addSup(state.frame));
 const body=input.body.map(x=>uniform(x)),bodyU=input.body.map(x=>uniform(x,1));
 const e=body.slice(0,3).map(x=>x.addSup(state.A)),v=body.slice(3).map(x=>x.addSup(state.B));
 const eu=bodyU.slice(0,3).map(x=>x.addSup(state.Au)),vu=bodyU.slice(3).map(x=>x.addSup(state.Bu));
 const [a,b,c]=e,[P,Qb,Sb]=v,[au,bu,cu]=eu,[Pu,Qu,Su]=vu;
 const R=fromWeighted(r),RI=fromWeighted(ri),RP=fromWeighted(rp),MM=fromWeighted(M),NN=fromWeighted(N),MU=fromWeighted(Mu),NU=fromWeighted(Nu);
 const alpha=RP.add(c),beta=MM.sub(b),gamma=NN.mul(RI).add(a),W=R.add(Qb);
 const A_u=vectorAdd(vectorScale(alpha,T),vectorScale(beta,normal));
 const T_u=vectorAdd(vectorScale(alpha.neg(),A),vectorScale(gamma,normal));
 const n_u=vectorAdd(vectorScale(beta.neg(),A),vectorScale(gamma.neg(),T));
 const A_uu=vectorAdd(vectorAdd(vectorScale(alpha.mul(alpha).add(beta.mul(beta)).neg(),A),vectorScale(cu.sub(beta.mul(gamma)),T)),vectorScale(alpha.mul(gamma).add(MU).sub(bu),normal));
 const n_uu=vectorAdd(vectorAdd(vectorScale(MU.neg().add(bu).add(gamma.mul(alpha)),A),vectorScale(beta.mul(alpha).neg().sub(NU.mul(RI)).sub(au),T)),vectorScale(beta.mul(beta).add(gamma.mul(gamma)).neg(),normal));
 const X_u=vectorAdd(vectorAdd(vectorScale(P,A),vectorScale(W,T)),vectorScale(Sb,normal));
 const X_uu=vectorAdd(vectorAdd(vectorAdd(vectorScale(Pu,A),vectorScale(P,A_u)),vectorAdd(vectorScale(Qu,T),vectorScale(W,T_u))),vectorAdd(vectorScale(Su,normal),vectorScale(Sb,n_u)));
 const LL=fromWeighted(L),LU=fromWeighted(Lu),LUU=fromWeighted(Luu);
 const Xss=vectorScale(LL,normal),Xssu=vectorAdd(vectorScale(LU,normal),vectorScale(LL,n_u));
 const Xssuu=vectorAdd(vectorAdd(vectorScale(LUU,normal),vectorScale(LU.scale(q(2)),n_u)),vectorScale(LL,n_uu));
 return {bundles:[[X,X_u,X_uu],[A,A_u,A_uu],[Xss,Xssu,Xssuu]],composed_finite_components:finite.length+12+6,scope:"C0 bounds for each explicit jet; no differentiation of a posterior radius"};
}

function physicalMean(value,phase){
 if(!(value instanceof Uniform))throw Error("A physical mean requires a C0 enclosure");
 const jacobian=constant(q(1)).add(weightedDerivativeToUniform(phase,1));
 const product=value.mul(jacobian).value;
 const re=Array(LENGTH).fill(0n),im=Array(LENGTH).fill(0n);
 re[LIMIT]=product.re[LIMIT];
 // The integral is real. Charge any nonreal numerical zero coefficient too.
 return new Uniform(new fr.Ball(re,im,product.err+abs(product.im[LIMIT])));
}
function projectDifferenceBundles(shoulder,target,translation=q(0),options={}){
 const centered=options.center_physical_vertical_mean===true;
 if(centered&&parse(translation).n!==0n)throw Error("Exact mean placement is separate from a binary display translation");
 if(centered&&shoulder.position_posterior_is_physically_centered!==true)throw Error("A centered placement needs a paid centered position posterior");
 let finiteVerticalMean=null;
 const targetBundles=[target.jets[0],target.jets[1],target.jets[3]].map(v=>physicalBundle(v,target.V)),normal=physicalBundle(target.normal,target.V);
 targetBundles[0][0][2]=targetBundles[0][0][2].add(constant(parse(translation)));
 const n1=vectorBound(normal[1]),n2=vectorBound(normal[2]),results=[];
 for(let j=0;j<3;j++){
  const differences=shoulder.bundles[j].map((row,d)=>vectorSub(row,targetBundles[j][d]));
  if(centered&&j===0){
   finiteVerticalMean=physicalMean(differences[0][2],target.phase);
   differences[0][2]=differences[0][2].sub(finiteVerticalMean);
  }
  // Enclose each complete vector error once, then use the operator norm 1 of
  // both orthogonal projections. This avoids counting the same C0 error twice.
  if(shoulder.posterior_vectors&&(!Array.isArray(shoulder.posterior_vectors[j])||shoulder.posterior_vectors[j].length!==3))throw Error("Incomplete vector posterior bundle");
  const rho=differences.map((v,d)=>{const extra=shoulder.posterior_vectors?parse(shoulder.posterior_vectors[j][d]):q(0);if(extra.n<0n)throw Error("Negative vector posterior");return vectorError(v).add(extra);}),center=differences.map(v=>v.map(x=>x.center()));
  const scalar=[
   dot(center[0],normal[0]),
   dot(center[1],normal[0]).add(dot(center[0],normal[1])),
   dot(center[2],normal[0]).add(dot(center[1],normal[1]).scale(q(2))).add(dot(center[0],normal[2]))
  ];
  const scalarError=[rho[0],rho[1].add(n1.mul(rho[0])),rho[2].add(n1.mul(rho[1]).mul(q(2))).add(n2.mul(rho[0]))];
  const normalPart=[
   vectorScale(scalar[0],normal[0]),
   vectorAdd(vectorScale(scalar[1],normal[0]),vectorScale(scalar[0],normal[1])),
   vectorAdd(vectorAdd(vectorScale(scalar[2],normal[0]),vectorScale(scalar[1].scale(q(2)),normal[1])),vectorScale(scalar[0],normal[2]))
  ];
  const projectionError=[rho[0],rho[1].add(n1.mul(rho[0]).mul(q(2))),rho[2].add(n1.mul(rho[1]).mul(q(4))).add(n2.add(n1.pow(2)).mul(rho[0]).mul(q(2)))];
  const tangentPart=center.map((v,d)=>vectorSub(v,normalPart[d]));
  const all={
   ambient:differences.map((v,d)=>vectorBound(v).add(shoulder.posterior_vectors?parse(shoulder.posterior_vectors[j][d]):q(0))),
   normal_scalar:scalar.map((v,d)=>v.bound().add(scalarError[d])),
   normal_vector:normalPart.map((v,d)=>vectorBound(v).add(projectionError[d])),
   tangent_vector:tangentPart.map((v,d)=>vectorBound(v).add(projectionError[d])),
   separated_posterior_vector:rho
  };
  results.push(Object.fromEntries(Object.entries(all).map(([k,v])=>[k,v.map(x=>x.toString())])));
 }
 return {physical_vertical_mean_centered:centered,finite_vertical_mean:finiteVerticalMean?{center:q(finiteVerticalMean.value.re[LIMIT],SCALE).toString(),error:finiteVerticalMean.error().toString(),definition:"mean_u(original finite Xhat_z minus the unshifted original cone); du=(1+phase_theta)dtheta"}:null,jet_order:"meridian derivatives 0,1,2; each row has physical angular derivatives 0,1,2",normal_derivative_bounds:[n1.toString(),n2.toString()],bounds:results,display:results.map(row=>Object.fromEntries(Object.entries(row).map(([k,v])=>[k,v.map(x=>parse(x).num())]))),closed_surface_complete:false};
}
module.exports={Uniform,fromWeighted,constant,vectorAdd,vectorSub,vectorScale,dot,vectorBound,vectorError,
 physicalMean,weightedDerivativeToUniform,physicalBundle,finiteDerivative,composeTrace,posteriorSixJetBundles,projectDifferenceBundles,sqrtUp,parse};
