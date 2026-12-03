"use strict";
/* R298 section 13: attach the actual original-tolerance certificate to the
 * unchanged complete family. The twelve original files and their parent
 * ledger remain immutable. Outputs are reproducible Actions artifacts.
 *
 * CLI: node write_bf5e_terminal_tolerance_ledger.cjs INPUTS.json OUT.json
 * INPUTS = {schema:"HELD10-BF5E-TERMINAL-TOLERANCE-INPUTS-v1",
 *           inputs:{original_key:"path", additional_key:"path", ...}}.
 * Every path is relative to INPUTS.json. No field, bridge coefficient,
 * finite preview coordinate, or original certificate is modified.
 */
const parent=require("./write_bf5e_closed_family_ledger.cjs");
const PARENT_SOURCE="171c61c55060cd644b28665d23eae64b8a24388963e27bdc0473cd4d33ecfc35";
const EXTRAS={
  "parent_closure_ledger": {
    "sha256": "6308eefc4d93dd27094e174528441fa37a8072060e9cf462f18f227e09a31999",
    "result_id": "R298"
  },
  "terminal_tolerance_proof": {
    "sha256": "4ab9e4cc044bfd4d892b5ff1139361d22f8d4e18bf4d0ddea4a6510744ea2917",
    "result_id": "R298"
  },
  "complete_body_endpoint": {
    "sha256": "674a4da4888ba76dbdeac1a2a1155404b8bddd0d9482a6f1a3feb5f5ffd7bab8",
    "result_id": "R295"
  },
  "complete_body_endpoint_binding": {
    "sha256": "b6b877d4eba78f07f3aa67128eaf6bb812d63be961ab4ee2e5d8251ced42b58c",
    "result_id": "R295"
  },
  "paid_terminal_moments": {
    "sha256": "1d03834e816aeabff387f1e4411838faa2014488ce0aae00577f9bdf823276f4",
    "result_id": "R295"
  },
  "same_surface_terminal_receipt": {
    "sha256": "0ff9136d6d0126dcccaa0665ff3b6c88c3cda656682237bca810f3a27ad8a046",
    "result_id": "R295"
  },
  "same_surface_bridge_certificate": {
    "sha256": "bc59298c468cc9f032afafe692a8c2fd698894858de06771bd6d4cf546f8d09a",
    "result_id": "R295"
  },
  "same_surface_bridge_review": {
    "sha256": "2c15af1ed1356794ef803bf47af3b62d83421edd595c1f8fddccae56f6dd27cb",
    "result_id": "R295"
  }
};
const INPUTS={...parent.INPUTS,...EXTRAS};
const CONSUMER_SOURCE="228158fa9f3daf7b3a12290c9d18bdaa34b4c06714bb3d6a221651b66eff49a4";
const MOMENT_SOURCE="ac4740582c162bd5a25a922d898993fdf1fe4ce3861ba4463813a78f119b179b";
const COMPACT_UPPER={
 metric:"600171258471/100000000000000000000000",
 curvature:"501302826873/1000000000000",
 radius:"685587000001/500000000000"
};
const COMPACT_LOWER={support:"308733821617/250000000000"};
const same=(a,b,message)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(message);};
function q(x){
 const a=Array.isArray(x)?x.map(BigInt):String(x).split("/").map(BigInt);
 if(a.length===1)a.push(1n);
 if(a.length!==2||a[1]<=0n)throw Error("A rational with a positive denominator is required");
 return a;
}
function cmp(a,b){a=q(a);b=q(b);const d=a[0]*b[1]-b[0]*a[1];return d<0n?-1:d>0n?1:0;}
function positive(x,label){if(cmp(x,"0")<=0)throw Error(label);}
function deriveBounds(previous,originalReview,review){
 if(previous.schema!=="HELD10-CLOSED-SURFACE-LEDGER-v1"||
    previous.ledger_source_sha256!==PARENT_SOURCE||
    previous.mathematical_proof_sha256!==parent.INPUTS.closure_proof.sha256||
    previous.terminal_tolerance_met!==false||
    previous.complete_unmarked_c2_surface!==true||
    previous.whole_spatial_domain!==true||previous.all_material_angles!==true)
   throw Error("Different actual parent closure ledger");
 const id=parent.IDS;
 for(const [key,value]of Object.entries({
  canonical_curve:id.curve,base_metric_sha256:id.base,marked_metric_sha256:id.marked,
  shoulder_field_sha256:id.shoulder,cap_field_sha256:id.cap,
  exact_flat_radius:"1/50000000000000000000000000000000000",
  shoulder_cone_certificate_id:parent.CERTIFICATE_ID
 }))if(previous[key]!==value)throw Error("Different original closed-family identity: "+key);
 same(previous.time_interval_exact,["0","1"],"Different time interval");
 same(previous.placement,parent.PLACEMENT,"Different exact symbolic placement");
 same(previous.shoulder_cone_parameters,parent.SEAM_PARAMETERS,"Different true bridge definition");
 same(previous.shoulder_cone_widths_exact,parent.WIDTHS,"Different six widths");
 same(previous.covered_components,parent.COVERED_COMPONENTS,"Incomplete original surface");
 same(previous.proof_files,Object.entries(parent.INPUTS).map(([input,v])=>({input,sha256:v.sha256,result_id:v.result_id})),
      "The original twelve proof files changed");
 const oldBounds=parent.deriveBounds(originalReview);
 same(previous.global_bounds,oldBounds,"Different already paid whole-family bounds");
 if(review.identity?.field!==id.shoulder||review.identity?.curve!==id.curve||
    review.identity?.packet_sha256!==parent.INPUTS.original_terminal_packet.sha256||
    review.continuous_partition_cells!==120||review.all_exact_row_aggregates_verified!==true||
    review.metric_goal_met!==true)throw Error("A complete exact same-surface bridge review is required");
 const z=review.identity;
 if(z.parent_directional_receipt_sha256!==parent.INPUTS.directional_terminal_receipt.sha256||
    z.parent_bridge_sha256!==parent.INPUTS.shoulder_cone_bridge_certificate.sha256||
    z.repriced_moments_sha256!==EXTRAS.paid_terminal_moments.sha256||
    z.external_endpoint_sha256!==EXTRAS.complete_body_endpoint.sha256||
    z.external_binding_sha256!==EXTRAS.complete_body_endpoint_binding.sha256||
    z.sources?.["segmented_cone_bridge.cjs"]!==parent.SEAM_PARAMETERS.kernel_source_sha256||
    z.sources?.["consume_repriced_bridge.cjs"]!==CONSUMER_SOURCE||
    z.sources?.["reprice_terminal_paid_moments.cjs"]!==MOMENT_SOURCE)
   throw Error("Different actual repricing source or parent");
 same(z.physical_end,originalReview.identity.physical_end,"Different physical cut");
 same(review.inputs,{
  "repriced-mean-terminal.json":EXTRAS.same_surface_terminal_receipt.sha256,
  "repriced-cone-bridge.json":EXTRAS.same_surface_bridge_certificate.sha256
 },"Different actual terminal or bridge file");
 same(review.placement,originalReview.placement,"The same real mean was not retained");
 same(review.base,originalReview.base,"Different original cone");
 same(review.widths,originalReview.widths,"Different six true kernels or widths");
 same(review.compact_upper,COMPACT_UPPER,"Unreviewed new upper thresholds");
 same(review.compact_lower,COMPACT_LOWER,"Unreviewed new lower threshold");
 const metric=COMPACT_UPPER.metric;
 positive(metric,"Invalid positive metric bound");
 if(cmp(metric,"1/100000000000")>=0||cmp(metric,oldBounds.metric_upper_exact)>=0)
   throw Error("The original tolerance or improvement was not established");
 if(cmp(COMPACT_UPPER.curvature,originalReview.compact_upper.curvature)>0||
    cmp(COMPACT_UPPER.radius,originalReview.compact_upper.radius)>0||
    cmp(COMPACT_LOWER.support,originalReview.compact_lower.support)<0)
   throw Error("The inherited whole-surface geometry must be checked again");
 const scale=1n<<240n;
 if(cmp(metric,"521965/100000000000000000")<=0||
    cmp(metric,[9253936964610230148834289336690475658507011800751199943934828n,scale])<=0)
   throw Error("This bridge upper bound no longer dominates both paid components");
 const [n,d]=q(metric);
 if(cmp([2500n*n,d],oldBounds.old_R222_error_lower_exact)>=0)
   throw Error("The strict comparison with the old real error witness failed");
 const bounds={...oldBounds,
  metric_upper_exact:metric,
  terminal_tolerance_met:true,
  strict_error_ratio_to_R222_less_than:"1/2500",
  scope:"The identical accurately defined complete C2 family now has a certified all-space/all-time metric upper bound below the original 1e-11 tolerance. This is a sharper certificate, not a new refinement field. Actual mesh delivery and the stronger optimization goals are recorded separately; an infinite exact-limit theorem is not claimed."
 };
 return bounds;
}
function validateAdditionalFiles(data,review){
 const terminal=data.same_surface_terminal_receipt,bridge=data.same_surface_bridge_certificate,
 moments=data.paid_terminal_moments,endpoint=data.complete_body_endpoint,binding=data.complete_body_endpoint_binding;
 const identity=review.identity;
 same(terminal.identity,identity,"Different same-surface terminal identity");
 same(bridge.identity,identity,"Different same-surface bridge identity");
 same(terminal.placement,review.placement,"Different real mean interval");
 same(bridge.base,review.base,"Different bridge base geometry");
 same(bridge.widths,review.widths,"Different bridge widths or kernels");
 if(bridge.rows?.length!==120||bridge.actual_original_terminal_consumed!==true||
    bridge.accurate_surface_definition_unchanged!==true||bridge.metric_budget_met!==true||
    bridge.geometry_budget_met!==true)throw Error("Incomplete actual original bridge");
 if(terminal.kind!=="HELD10-PAID-SCALAR-TERMINAL-AND-SAME-BRIDGE-REPRICING-v1"||
    terminal.bridge_enclosure_sha256!==EXTRAS.same_surface_bridge_certificate.sha256||
    terminal.complete_original_terminal_circle!==true||terminal.original_surface_unchanged!==true||
    terminal.new_compositions!==0||terminal.new_finite_polynomial_evaluations!==0||
    terminal.old_vector_second_angular_posteriors_retained!==true||
    terminal.original_Au_Bu_retained!==true||terminal.all_bounds_no_larger_than_original!==true||
    terminal.finite_physical_mean_unchanged!==true||terminal.finite_centers_unchanged!==true)
   throw Error("The actual accurate surface or retained angular proof changed");
 if(moments.kind!=="HELD10-BOUND-TERMINAL-PAID-MOMENT-REPRICING-v1"||
    moments.source_sha256!==MOMENT_SOURCE||
    moments.packet_sha256!==parent.INPUTS.original_terminal_packet.sha256||
    moments.external_endpoint_sha256!==EXTRAS.complete_body_endpoint.sha256||
    moments.external_binding_sha256!==EXTRAS.complete_body_endpoint_binding.sha256||
    moments.external_body_proof_binding_verified!==true||moments.complete_external_body_endpoint!==true)
   throw Error("Unbound complete endpoint repricing");
 if(endpoint.complete_original_domain!==true||endpoint.completed_cells!==1182||
    endpoint.scale_bits!==240||binding.kind!=="HELD10-SAME-TRIAL-ENDPOINT-BODY-BINDING-v1")
   throw Error("A probe or incomplete body endpoint cannot close the whole-family tolerance");
 same(endpoint.identity,identity.external_endpoint_identity,"Different complete body trial or proof sources");
 same(moments.external_endpoint_identity,endpoint.identity,"Different endpoint identity in the repricing");
 same(endpoint.physical_end,identity.physical_end,"Different endpoint physical cut");
 same(endpoint.covered_end,identity.physical_end,"The original endpoint is not fully covered");
 if(binding.original_packet_sha256!==parent.INPUTS.original_terminal_packet.sha256||
    binding.endpoint_sha256!==EXTRAS.complete_body_endpoint.sha256)
   throw Error("Different original packet or endpoint file");
 same(binding.endpoint_source_sha256,endpoint.identity.source_sha256,"Different complete endpoint proof source");
 for(const key of ["metric","curvature","radius"])
  if(cmp(bridge.exact[key],COMPACT_UPPER[key])>0)throw Error("An outward bridge threshold is invalid: "+key);
 if(cmp(bridge.exact.support,COMPACT_LOWER.support)<0)throw Error("An outward support threshold is invalid");
}
function run(configPath,out){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
 const hash=b=>crypto.createHash("sha256").update(b).digest("hex");
 if(hash(fs.readFileSync(require.resolve("./write_bf5e_closed_family_ledger.cjs")))!==PARENT_SOURCE)
  throw Error("Preserve the frozen original twelve-input ledger source");
 const config=JSON.parse(fs.readFileSync(configPath,"utf8"));
 if(config.schema!=="HELD10-BF5E-TERMINAL-TOLERANCE-INPUTS-v1"||!config.inputs)
  throw Error("Explicit paths to the original and additional complete proofs are required");
 const base=path.dirname(path.resolve(configPath)),data={},files={};
 for(const [key,want]of Object.entries(INPUTS)){
  if(typeof config.inputs[key]!=="string")throw Error("Missing paid input: "+key);
  const file=path.resolve(base,config.inputs[key]),bytes=fs.readFileSync(file),sha=hash(bytes);
  if(sha!==want.sha256)throw Error("Changed paid input: "+key);
  files[key]={path:file,sha256:sha};
  if(key!=="closure_proof"&&key!=="terminal_tolerance_proof")data[key]=JSON.parse(bytes.toString("utf8"));
 }
 const previous=data.parent_closure_ledger,review=data.same_surface_bridge_review;
 const bounds=deriveBounds(previous,data.bridge_review,review);
 validateAdditionalFiles(data,review);
 const source=hash(fs.readFileSync(__filename));
 const ledger={...previous,
  proof_files:[...previous.proof_files,...Object.entries(EXTRAS).map(([input,v])=>({input,sha256:v.sha256,result_id:v.result_id}))],
  global_bounds:bounds,terminal_tolerance_met:true,
  ledger_source_sha256:source,
  parent_ledger_sha256:EXTRAS.parent_closure_ledger.sha256,
  parent_ledger_source_sha256:PARENT_SOURCE,
  original_twelve_proof_files_retained:true,
  terminal_tolerance_proof_sha256:EXTRAS.terminal_tolerance_proof.sha256,
  same_accurate_surface:true,
  new_refinement_field:false,
  actual_bf5e_mesh_generated_here:false,
  posterior_certificate_update:{
   original_bridge_sha256:parent.INPUTS.shoulder_cone_bridge_certificate.sha256,
   same_surface_bridge_sha256:EXTRAS.same_surface_bridge_certificate.sha256,
   same_surface_terminal_sha256:EXTRAS.same_surface_terminal_receipt.sha256,
   exact_bridge_review_sha256:EXTRAS.same_surface_bridge_review.sha256,
   complete_body_endpoint_sha256:EXTRAS.complete_body_endpoint.sha256,
   body_endpoint_binding_sha256:EXTRAS.complete_body_endpoint_binding.sha256,
   paid_terminal_moments_sha256:EXTRAS.paid_terminal_moments.sha256,
   original_mean_placement_unchanged:true,
   exact_six_widths_and_kernels_unchanged:true,
   finite_previews_and_material_ids_unchanged:true,
   original_component_geometry_bounds_retained:true
  }
 };
 if(fs.existsSync(out))throw Error("Preserve an existing generated ledger");
 fs.mkdirSync(path.dirname(path.resolve(out)),{recursive:true});
 fs.writeFileSync(out,JSON.stringify(ledger,null,2)+"\n");
 fs.writeFileSync(out+".inputs.json",JSON.stringify({schema:"HELD10-BF5E-TERMINAL-TOLERANCE-BOUND-INPUTS-v1",inputs:files},null,2)+"\n");
 console.log(JSON.stringify({
  schema:"HELD10-BF5E-TERMINAL-TOLERANCE-LEDGER-WRITTEN-v1",
  ledger_sha256:hash(fs.readFileSync(out)),source_sha256:source,
  parent_ledger_sha256:EXTRAS.parent_closure_ledger.sha256,
  original_proof_input_count:previous.proof_files.length,additional_proof_input_count:Object.keys(EXTRAS).length,
  terminal_tolerance_proof_sha256:EXTRAS.terminal_tolerance_proof.sha256,
  metric_upper_exact:bounds.metric_upper_exact,terminal_tolerance_met:true,
  strict_error_ratio_to_R222_less_than:bounds.strict_error_ratio_to_R222_less_than,
  same_accurate_surface:true,new_refinement_field:false,
  original_component_geometry_bounds_retained:true,actual_bf5e_mesh_generated_here:false
 }));
 return ledger;
}
module.exports={EXTRAS,INPUTS,PARENT_SOURCE,COMPACT_UPPER,COMPACT_LOWER,deriveBounds,validateAdditionalFiles,run};
if(require.main===module)run(...process.argv.slice(2));
