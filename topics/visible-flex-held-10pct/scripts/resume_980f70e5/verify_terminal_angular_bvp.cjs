"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto");
const f=require("./certify_terminal_angular_bvp.cjs"),p=require("./certified_signed_polynomial.cjs"),{Q}=require("./keep_macro_variable_anisotropy.cjs");
const q=(n,d=1n)=>new Q(BigInt(n),BigInt(d)),S=p.SCALE,parse=x=>new Q(...String(x).split("/"));
const t=(modes,coefficients,sine=false)=>({modes,coefficients,sine}),z=(sine=false)=>t([0],["0"],sine);
function circle(){return {chart_inactive:true,rpp_exact_zero:true,radius_center:"1/2",radius_error:"0",radial_slope_center:"-3/5",radial_slope_error:"0",posterior:{frame:"1/100000000000000",position:"1/100000000000000",A:"0",B:"0"},M:z(true),N:t([0],["-2/5"]),body:[z(),z(true),z(),z(true),z(),z(true)],cartesian:[t([1],["1/2"]),t([1],["1/2"],true),t([0],["7/3"]),t([1],["-3/5"]),t([1],["-3/5"],true),t([0],["4/5"]),t([1],["-1"],true),t([1],["1"]),z(true),t([1],["4/5"]),t([1],["4/5"],true),t([0],["3/5"])]};}
function value(trace,c,s){
 let re=q(1),im=q(0),out=q(0),j=0,order=Math.max(...trace.modes);
 const values=new Map(trace.modes.map((m,i)=>[m,parse(trace.coefficients[i])]));
 for(let k=0;k<=order;k++){
  if(values.has(k))out=out.add((trace.sine?im:re).mul(values.get(k)));
  const next=re.mul(c).sub(im.mul(s));im=im.mul(c).add(re.mul(s));re=next;
 }
 return out;
}
function run(){
 assert.equal(crypto.createHash("sha256").update(fs.readFileSync(require.resolve("./certify_terminal_angular_bvp.cjs"))).digest("hex"),"7f88ae453886dbf056b8f568c968273d1425a222c0a8e38c69ce002a4cf51a9b");
 const base=circle(),exact=f.evaluate(base);let checks=0;
 for(const key of ["residual_frobenius","original_frame_frobenius_bound","original_centered_position_bound"]){assert(BigInt(exact[key].integer)<1000n);checks++;}
 const shift=circle();shift.cartesian[2]=t([0],["64/21"]);const sh=f.evaluate(shift);
 assert.equal(sh.original_centered_position_bound.integer,exact.original_centered_position_bound.integer);assert.equal(sh.finite_physical_vertical_mean,"64/21");assert(sh.position_has_an_unfixed_vertical_mean);checks+=3;
 const bump=circle();bump.posterior.frame="1/100000";bump.cartesian[3]=t([1,257],["-3/5","1/10000000"]);
 const bumped=f.evaluate(bump,{frameOrder:256});
 assert(BigInt(bumped.original_frame_frobenius_bound.integer)*10000000n>=S);checks++;
 // A rational rotation about y breaks the reflection parity of the trial.
 // Projection is allowed only because all removed words are explicitly paid.
 const rot=circle(),cc=q(9999,10001),ss=q(200,10001);rot.posterior.frame="1/10";
 for(const off of [3,6,9]){
  const x=base.cartesian[off],zv=base.cartesian[off+2];
  const combine=(a,b)=>{const map=new Map();for(const [tr,c]of [[x,a],[zv,b]])for(let i=0;i<tr.modes.length;i++)map.set(tr.modes[i],(map.get(tr.modes[i])||q(0)).add(parse(tr.coefficients[i]).mul(c)));const modes=[...map.keys()].sort((a,b)=>a-b);return t(modes,modes.map(m=>map.get(m).toString()),x.sine);};
  rot.cartesian[off]=combine(cc,ss);rot.cartesian[off+2]=combine(ss.neg(),cc);
 }
 const rb=f.evaluate(rot),bound=q(BigInt(rb.original_frame_frobenius_bound.integer),S).pow(2);
 for(let j=-8;j<=8;j++){
  const den=49+j*j,c=q(49-j*j,den),s=q(14*j,den);let squared=q(0);
  for(let i=3;i<12;i++){const d=value(rot.cartesian[i],c,s).sub(value(base.cartesian[i],c,s));squared=squared.add(d.mul(d));}
  assert(squared.cmp(bound)<=0);checks++;
 }
 // Independent matrix identity: Frobenius norm of skew(delta e) is sqrt(2)|delta e|.
 for(let j=1;j<=31;j++){
  const a=q(j,37),b=q(2*j-17,41),c=q(11-j,43),matrix=[q(0),c.neg(),b,c,q(0),a.neg(),b.neg(),a,q(0)];
  const square=matrix.reduce((v,x)=>v.add(x.mul(x)),q(0));
  assert.equal(square.toString(),a.mul(a).add(b.mul(b)).add(c.mul(c)).mul(q(2)).toString());checks++;
 }
 const sine=f.toPoly(t([3],["1"],true)),primitive=f.primitiveBound(sine);assert(primitive*3n>=2n*S);checks++;
 const constant=f.primitiveBound(p.integer(2));assert(constant*7n>=22n*S);checks++;
 for(const change of [a=>a.chart_inactive=false,a=>a.rpp_exact_zero=false,a=>a.posterior.A="-1",a=>a.radius_error="1",a=>a.M=t([1],["1"],true),a=>a.cartesian[0].sine=true]){
  const a=circle();change(a);assert.throws(()=>f.evaluate(a));checks++;
 }
 const result={independent_exact_checks:checks,finite_circle_and_rotation_checks:true,explicit_removed_mode_check:true,unfixed_vertical_mean_preserved:true,source_sha256:"7f88ae453886dbf056b8f568c968273d1425a222c0a8e38c69ce002a4cf51a9b",actual_original_field_computed:false};
 console.log(JSON.stringify(result));return result;
}
if(require.main===module)run();
module.exports={run,circle,value};
