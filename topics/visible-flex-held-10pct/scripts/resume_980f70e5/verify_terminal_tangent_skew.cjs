"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto"),base=require("./certify_terminal_angular_bvp.cjs"),refine=require("./refine_terminal_angular_bvp.cjs"),skew=require("./certify_terminal_spatial_skew.cjs"),direction=require("./certify_terminal_tangent_skew.cjs"),{circle,value}=require("./verify_terminal_angular_bvp.cjs"),{Q}=require("./keep_macro_variable_anisotropy.cjs"),p=require("./certified_signed_polynomial.cjs");
const q=(n,d=1n)=>new Q(BigInt(n),BigInt(d)),S=p.SCALE,up=x=>p.ceil(x.n*S,x.d),abs=x=>x.n<0n?x.neg():x,dot=(a,b)=>a.reduce((s,x,i)=>s.add(x.mul(b[i])),q(0));
function pay(c,order=256){const b=base.evaluate(c,{frameOrder:order}),r=refine.refine(c,b),s=skew.evaluate(c,b,r);return{b,r,s,result:direction.evaluate(c,b,r,s)};}
function run(){
 assert.equal(crypto.createHash("sha256").update(fs.readFileSync(require.resolve("./certify_terminal_tangent_skew.cjs"))).digest("hex"),"1e8ae29172b96986b1cd6f99d308458914ed7a85ec74024c35589676f56d9f1b");
 let checks=0;const c=circle(),zero=pay(c);assert(BigInt(zero.result.angular_target_gap_constant.integer)<1000n);checks++;
 const f=circle();f.posterior.frame="1/1000";f.cartesian[3].coefficients[0]="-3000003/5000000";f.cartesian[6].coefficients[0]="-1999999/2000000";f.cartesian[7].coefficients[0]="3000001/3000000";
 const r=pay(f).result,tau=q(1,1000000),angularBound=q(BigInt(r.angular_target_gap_constant.integer),S).add(tau.mul(q(BigInt(r.angular_target_gap_coefficient.integer),S)));
 for(let j=-8;j<=8;j++){
  const den=49+j*j,co=q(49-j*j,den),si=q(14*j,den),T=[si.neg(),co,q(0)],actual=[co.mul(q(-3,5)),si.mul(q(-3,5)),q(4,5)],finite=[3,4,5].map(k=>value(f.cartesian[k],co,si)),delta=actual.map((x,i)=>x.sub(finite[i]));
  assert(abs(dot(T,delta)).cmp(angularBound)<=0);checks++;
  const finiteT=[6,7,8].map(k=>value(f.cartesian[k],co,si)),dt=T.map((x,i)=>x.sub(finiteT[i]));assert(dot(dt,dt).cmp(tau.pow(2))<=0);checks++;
  // A distinct exact unit cone radial tangent, sharing the angular tangent.
  const C=[co.mul(q(-5,13)),si.mul(q(-5,13)),q(12,13)],d=actual.map((x,i)=>x.sub(C[i]));
  assert.equal(dot(C,d).toString(),dot(d,d).mul(q(-1,2)).toString());assert.equal(dot(T,d).n,0n);checks+=2;
 }
 const high=circle();high.posterior.frame="1/100000";high.cartesian[3].modes.push(129);high.cartesian[3].coefficients.push("1/10000000");
 const h=pay(high,128).result;assert(BigInt(h.deleted_original_A.integer)*10000000n>=S);assert(BigInt(h.angular_target_gap_constant.integer)*10000000n>=S);checks+=2;
 const bounded=direction.tangentBound(r,up(q(1,1000000)),up(q(1,2)),up(tau));assert(BigInt(bounded.radial.integer)>S/8n);assert(BigInt(bounded.angular.integer)>S/1000000n);checks+=2;
 assert.throws(()=>direction.tangentBound(r,-1n,0n,0n));checks++;
 const altered=JSON.parse(JSON.stringify(zero.s));altered.new_validation_frame_operator_bound.integer=(BigInt(altered.new_validation_frame_operator_bound.integer)+1n).toString();assert.throws(()=>direction.evaluate(c,zero.b,zero.r,altered));checks++;
 // Exact squared check of the monotone-envelope formula at rational t.
 const xy=q(3,50),zz=q(1),upper=q(3,50).mul(q(707107,1000000)).add(q(1,2));
 for(let k=0;k<=64;k++){const t=q(k,64),x=t.mul(q(1).sub(t)).mul(q(2)),room=upper.sub(zz.mul(x));assert(room.n>=0n);assert(room.pow(2).cmp(xy.pow(2).mul(q(1).sub(x)))>=0);checks++;}
 const result={independent_exact_checks:checks,unit_radial_gram_identity:true,nonunit_finite_tangent_and_original_return_paid:true,actual_angular_action_enclosed:true,read_only_paid_scalar_identity_checked:true,actual_original_field_computed:false};
 console.log(JSON.stringify(result));return result;
}
if(require.main===module)run();
module.exports={run};
