"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto");
const base=require("./certify_terminal_angular_bvp.cjs"),refine=require("./refine_terminal_angular_bvp.cjs"),skew=require("./certify_terminal_spatial_skew.cjs"),{circle,value}=require("./verify_terminal_angular_bvp.cjs"),p=require("./certified_signed_polynomial.cjs"),{Q}=require("./keep_macro_variable_anisotropy.cjs");
const q=(n,d=1n)=>new Q(BigInt(n),BigInt(d)),parse=x=>new Q(...String(x).split("/")),S=p.SCALE;
const tr=A=>A[0].map((_,j)=>A.map(row=>row[j])),mul=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((s,x,k)=>s.add(x.mul(B[k][j])),q(0)))),sub=(A,B)=>A.map((row,i)=>row.map((x,j)=>x.sub(B[i][j]))),add=(A,B)=>A.map((row,i)=>row.map((x,j)=>x.add(B[i][j]))),scale=(A,a)=>A.map(row=>row.map(x=>x.mul(a))),eye=()=>[0,1,2].map(i=>[0,1,2].map(j=>q(i===j?1:0)));
const frame=(packet,c,s)=>[0,1,2].map(i=>[3,6,9].map(j=>value(packet.cartesian[i+j],c,s))),square=v=>v.reduce((a,x)=>a.add(x.mul(x)),q(0));
function run(){
 assert.equal(crypto.createHash("sha256").update(fs.readFileSync(require.resolve("./certify_terminal_spatial_skew.cjs"))).digest("hex"),"fb1c228afee6aca90d01627eb27e49329e9d162b4947c4a1338370c9fdd0bcb4");
 let checks=0;const c=circle(),b=base.evaluate(c),r=refine.refine(c,b),z=skew.evaluate(c,b,r);
 assert(BigInt(z.original_frame_operator_bound.integer)<1000n);assert(BigInt(z.original_centered_position_bound.integer)<1000n);checks+=2;
 // Change only the finite validation frame, including both nonunit axial T values.
 // The actual surface and exact body remain the rational cone circle.
 const f=circle();f.posterior.frame="1/1000";
 f.cartesian[3].coefficients[0]="-3000003/5000000";
 f.cartesian[6].coefficients[0]="-1999999/2000000";
 f.cartesian[7].coefficients[0]="3000001/3000000";
 const bf=base.evaluate(f),rf=refine.refine(f,bf),sf=skew.evaluate(f,bf,rf);
 assert(sf.finite_axis_tangent_normalization_defects.every(x=>BigInt(x.integer)>0n));checks++;
 const bound=q(BigInt(sf.original_frame_operator_bound.integer),S).pow(2),vectors=[[q(1),q(0),q(0)],[q(0),q(1),q(0)],[q(0),q(0),q(1)],[q(3,5),q(4,5),q(0)],[q(0),q(-3,5),q(4,5)],[q(4,5),q(0),q(-3,5)]];
 for(let j=-8;j<=8;j++){
  const den=49+j*j,cc=q(49-j*j,den),ss=q(14*j,den),F=frame(c,cc,ss),H=frame(f,cc,ss),delta=sub(F,H),D=mul(F,tr(H)),G=sub(mul(H,tr(H)),eye()),W=scale(sub(D,tr(D)),q(1,2));
  // Independent exact identity, not a floating evaluation of the certificate.
  const lhs=mul(delta,tr(H)),rhs=sub(W,scale(add(G,mul(delta,tr(delta))),q(1,2)));
  for(let a=0;a<3;a++)for(let d=0;d<3;d++){assert.equal(lhs[a][d].toString(),rhs[a][d].toString());checks++;}
  for(const v of vectors){const dv=delta.map(row=>row.reduce((a,x,k)=>a.add(x.mul(v[k])),q(0)));assert(square(dv).cmp(bound)<=0);checks++;}
 }
 for(const [cc,ss,indices]of [[q(1),q(0),[0,2]],[q(0),q(1),[1,2]]]){
  const D=mul(frame(c,cc,ss),tr(frame(f,cc,ss))),w=[D[2][1].sub(D[1][2]),D[0][2].sub(D[2][0]),D[1][0].sub(D[0][1])];
  for(const i of indices){assert.equal(w[i].n,0n);checks++;}
 }
 // A true finite position perturbation is recovered by the exact primitive;
 // it is not hidden by the reference frame or by subtracting an unrelated mean.
 for(const [component,mode]of [[0,9],[1,11],[2,10]]){
  const s=circle();s.cartesian[component].modes.push(mode);s.cartesian[component].coefficients.push("1/1000000");s.posterior.position="1/100000";
  const bb=base.evaluate(s),rr=refine.refine(s,bb),zz=skew.evaluate(s,bb,rr),bound=BigInt(zz.original_centered_position_bound.integer);
  assert(bound*1000000n>=S);assert(bound*1000000000000n<1000001n*S);checks+=2;
 }
 // Physical projection/truncation is explicitly paid when returning to the full packet.
 const high=circle();high.cartesian[3].modes.push(129);high.cartesian[3].coefficients.push("1/10000000");high.posterior.frame="1/100000";
 const hb=base.evaluate(high,{frameOrder:128}),hr=refine.refine(high,hb),hs=skew.evaluate(high,hb,hr);
 assert(BigInt(hs.original_frame_operator_bound.integer)*10000000n>=S);checks++;
 // The cofactor identity, on a nonorthogonal exact rational matrix.
 const H=[[q(7,5),q(1,7),q(-2,9)],[q(3,11),q(-8,7),q(4,13)],[q(-5,17),q(2,19),q(6,5)]],v=[q(2,3),q(-4,7),q(5,11)];
 const X=a=>[[q(0),a[2].neg(),a[1]],[a[2],q(0),a[0].neg()],[a[1].neg(),a[0],q(0)]];
 const cofactor=H.map((row,i)=>row.map((_,j)=>{const a=H.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j));return a[0][0].mul(a[1][1]).sub(a[0][1].mul(a[1][0])).mul(q((i+j)%2?-1:1));}));
 const cv=cofactor.map(row=>row.reduce((a,x,k)=>a.add(x.mul(v[k])),q(0))),left=mul(mul(H,X(v)),tr(H)),right=X(cv);
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){assert.equal(left[i][j].toString(),right[i][j].toString());checks++;}
 // Rational verification of the simultaneous two-axis component envelope.
 for(let k=0;k<=64;k++){const t=q(k,64),a=t,b=q(1).sub(t),c=t.mul(b).mul(q(2));assert(a.mul(a).add(b.mul(b)).add(c.mul(c)).cmp(q(1))<=0);checks++;}
 const wrong=JSON.parse(JSON.stringify(r));wrong.frame_order=128;assert.throws(()=>skew.evaluate(c,b,wrong));checks++;
 const corrupted=JSON.parse(JSON.stringify(b));corrupted.residual_frobenius.integer=(BigInt(corrupted.residual_frobenius.integer)+1n).toString();assert.throws(()=>skew.evaluate(c,corrupted,r));checks++;
 const result={independent_exact_checks:checks,nonunit_finite_axis_tangents_paid:true,exact_spatial_matrix_and_cofactor_identities:true,actual_circle_vector_actions_enclosed:true,position_primitive_and_original_frame_return_paid:true,body_and_field_recomputed:false,actual_original_field_computed:false};
 console.log(JSON.stringify(result));return result;
}
if(require.main===module)run();
module.exports={run};
