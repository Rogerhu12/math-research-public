"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto"),{radialNormalRate,q}=require("./developable_radial_normal_rate.cjs");
function run(){
 assert.equal(crypto.createHash("sha256").update(fs.readFileSync(require.resolve("./developable_radial_normal_rate.cjs"))).digest("hex"),"bab875fa88b69562afc35db08b91476370ab978dbf825d726053d3a7a7b4d960");
 let checks=0;
 for(let k=1;k<=32;k++){
  const a=q(k,1000),den=q(1).add(a.pow(2)),cs=q(1).sub(a.pow(2)).div(den),sn=a.mul(q(2)).div(den),b=q(1,4),R=q(7,10),v0=b.mul(cs).sub(sn),u0=cs.add(b.mul(sn)),r=b.mul(R).div(v0),t=r.mul(cs).sub(R),C=q(-7,13),J=q(5,4);
  assert(v0.n>0n&&u0.n>0n&&r.cmp(R)>0);checks++;
  assert.equal(b.mul(t).toString(),r.mul(sn).toString());assert.equal(v0.toString(),b.mul(R).div(r).toString());assert.equal(u0.pow(2).add(v0.pow(2)).toString(),q(1).add(b.pow(2)).toString());checks+=3;
  const L=C.mul(v0.pow(2)).div(r.mul(J).mul(u0)),m=C.mul(v0).div(J),n=C.mul(r).mul(u0).div(J),eigen=L.add(n.div(r.pow(2)));
  assert.equal(L.mul(n).sub(m.pow(2)).n,0n);checks++;
  const norm2=L.pow(2).add(m.div(r).pow(2)),formula=eigen.pow(2).mul(v0.pow(2)).div(q(1).add(b.pow(2)));
  assert.equal(norm2.toString(),formula.toString());checks++;
  const K=eigen.n<0n?eigen.neg():eigen,rate=radialNormalRate({curvature:K,bound_b:b,R,radius_lower:r}).rate;
  assert(rate.pow(2).cmp(norm2)>=0);assert(rate.cmp(K)<0);checks+=2;
 }
 const flat=radialNormalRate({curvature:"7/5",bound_b:"0",R:"1",radius_lower:"1"});assert.equal(flat.rate.n,0n);checks++;
 for(const args of [{curvature:"-1",bound_b:"1",R:"1",radius_lower:"1"},{curvature:"1",bound_b:"-1",R:"1",radius_lower:"1"},{curvature:"1",bound_b:"1",R:"0",radius_lower:"1"},{curvature:"1",bound_b:"1",R:"1",radius_lower:"0"}]){assert.throws(()=>radialNormalRate(args));checks++;}
 const result={independent_exact_checks:checks,nonzero_generator_twist_preserved:true,rank_one_and_radial_rate_identity:true,original_frenet_phase_not_frozen:true,actual_original_candidate_computed:false};
 console.log(JSON.stringify(result));return result;
}
if(require.main===module)run();
module.exports={run};
