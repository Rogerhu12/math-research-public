"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto");
const base=require("./certify_terminal_angular_bvp.cjs"),ref=require("./refine_terminal_angular_bvp.cjs"),{circle}=require("./verify_terminal_angular_bvp.cjs"),p=require("./certified_signed_polynomial.cjs");
function run(){
 assert.equal(crypto.createHash("sha256").update(fs.readFileSync(require.resolve("./refine_terminal_angular_bvp.cjs"))).digest("hex"),"142850ac958dc8cc414414d69c26975edbbaf7e2ce7b5583265b52ea0f7380a4");
 let checks=0;const c=circle(),first=base.evaluate(c),zero=ref.refine(c,first);
 assert(BigInt(zero.original_centered_position_bound.integer)<1000n);checks++;
 for(const [component,mode]of [[0,9],[1,11],[2,10]]){
  const s=circle();s.cartesian[component].modes.push(mode);s.cartesian[component].coefficients.push("1/1000000");s.posterior.position="1/100000";
  const b=base.evaluate(s),r=ref.refine(s,b),bound=BigInt(r.original_centered_position_bound.integer);
  assert(bound*1000000n>=p.SCALE);assert(bound*1000000000000n<1000001n*p.SCALE);checks+=2;
 }
 const uncertain=circle();uncertain.posterior.A="1/1000000000000";
 const old=base.evaluate(uncertain),fresh=ref.refine(uncertain,old);
 assert(BigInt(fresh.new_operator_body_forcing.integer)<BigInt(old.coefficient_forcing.integer));assert(BigInt(fresh.original_frame_operator_bound.integer)<BigInt(old.original_frame_operator_bound.integer));checks+=2;
 assert.throws(()=>ref.finitePrimitive(p.integer(1),0));checks++;
 const bad=JSON.parse(JSON.stringify(first));bad.position_residual.integer=(BigInt(bad.position_residual.integer)+1n).toString();assert.throws(()=>ref.refine(c,bad));checks++;
 const result={independent_exact_checks:checks,circle_and_three_analytic_anchored_modes:true,operator_body_improvement:true,paid_residual_identity_guard:true,no_actual_original_field_computed:true};
 console.log(JSON.stringify(result));return result;
}
if(require.main===module)run();
module.exports={run};
