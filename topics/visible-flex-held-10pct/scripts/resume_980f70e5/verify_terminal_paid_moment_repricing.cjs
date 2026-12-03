"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto"),base=require("./certify_terminal_angular_bvp.cjs"),refine=require("./refine_terminal_angular_bvp.cjs"),skew=require("./certify_terminal_spatial_skew.cjs"),direction=require("./certify_terminal_tangent_skew.cjs"),repricer=require("./reprice_terminal_paid_moments.cjs"),{circle}=require("./verify_terminal_angular_bvp.cjs");
function run(){
 assert.equal(crypto.createHash("sha256").update(fs.readFileSync(require.resolve("./reprice_terminal_paid_moments.cjs"))).digest("hex"),"ac4740582c162bd5a25a922d898993fdf1fe4ce3861ba4463813a78f119b179b");
 let checks=0;const c=circle();c.posterior.A="1/100000000";c.posterior.B="1/50000000";
 const b=base.evaluate(c),r=refine.refine(c,b),s=skew.evaluate(c,b,r),t=direction.evaluate(c,b,r,s),before=JSON.stringify([b,r,s,t]),A=BigInt(b.body_frame_posterior.integer),B=BigInt(b.body_position_posterior.integer);
 let last=null;
 for(const divisor of [1n,2n,10n,100n,10000n]){
  const v=repricer.reprice(b,r,s,t,A/divisor,B/divisor);
  for(const key of ["original_frame_operator_bound","original_centered_horizontal_position_bound","original_centered_vertical_position_bound","angular_target_gap_constant"]){
   assert(BigInt(v[key].integer)>=0n);checks++;
   if(last){assert(BigInt(v[key].integer)<=BigInt(last[key].integer));checks++;}
  }
  last=v;
 }
 assert.equal(JSON.stringify([b,r,s,t]),before);checks++;
 const worse=repricer.reprice(b,r,s,t,2n*A,2n*B);assert.equal(worse.adopted_body_A.integer,A.toString());assert.equal(worse.adopted_body_B.integer,B.toString());checks+=2;
 assert.throws(()=>repricer.reprice(b,r,s,t,-1n,B));checks++;
 const corrupted=JSON.parse(JSON.stringify(s));corrupted.actual_spatial_skew_vector.integer=(BigInt(corrupted.actual_spatial_skew_vector.integer)+1n).toString();assert.throws(()=>repricer.reprice(b,r,corrupted,t,A,B));checks++;
 // These are schema-only toy words, never an original scientific certificate.
 const packet={identity:{field:"toy-field",metric_manifest_sha256:"toy-manifest",metric_files:{"original.trial":"toy-trial","true-partition.jsonl.gz":"toy-partition","metric.json":"toy-metric","metric.json.rows.jsonl":"toy-rows"}},physical_end:["7","5"],exact_mean_shift:["1","13"]};
 const endpoint={parent_metric_sha256:"toy-metric",parent_rows_sha256:"toy-rows",certificate_manifest_sha256:"toy-manifest",complete_original_domain:true,completed_cells:1182,scale_bits:240,physical_end:["7","5"],covered_end:["7","5"],initial:{exact_mean_shift:["1","13"]},identity:{field_sha256:"toy-field",trial_sha256:"toy-trial",partition_sha256:"toy-partition",source_sha256:{"toy-source":"toy-hash"}},frame_error_upper:"17",body_error_upper:"23"};
 const binding={kind:"HELD10-SAME-TRIAL-ENDPOINT-BODY-BINDING-v1",original_packet_sha256:repricer.originals.packet,endpoint_sha256:"toy-receipt",endpoint_source_sha256:{"toy-source":"toy-hash"}};
 const accepted=repricer.validateEndpoint(packet,endpoint,binding,"toy-receipt");assert.equal(accepted[0],17n);assert.equal(accepted[1],23n);checks+=2;
 for(const change of [
  x=>x.complete_original_domain=false,x=>x.completed_cells=3,x=>x.scale_bits=160,
  x=>x.physical_end=["3","2"],x=>x.covered_end=["1","1"],x=>x.initial.exact_mean_shift=["1","17"],
  x=>x.identity.field_sha256="other",x=>x.identity.trial_sha256="other",x=>x.identity.partition_sha256="other",x=>x.identity.source_sha256={"other":"source"},
  x=>x.frame_error_upper="-1",x=>x.body_error_upper=23,x=>x.parent_metric_sha256="other",x=>x.parent_rows_sha256="other",x=>x.certificate_manifest_sha256="other"
 ]){const a=JSON.parse(JSON.stringify(endpoint));change(a);assert.throws(()=>repricer.validateEndpoint(packet,a,binding,"toy-receipt"));checks++;}
 assert.throws(()=>repricer.validateEndpoint(packet,endpoint,binding,"other-hash"));checks++;
 const result={independent_exact_checks:checks,scalar_only_repricing:true,old_inputs_unchanged:true,monotone_new_body_bounds:true,prefix_cut_mean_reference_and_source_guards:true,no_new_original_endpoint_proof_claimed:true};
 console.log(JSON.stringify(result));return result;
}
if(require.main===module)run();
module.exports={run};
