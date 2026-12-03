/* R298: generate a reviewable whole-family ledger from the already paid files.
   Output and all reproducible certificates belong in Actions artifacts, not git.
   CLI: node write_bf5e_closed_family_ledger.cjs INPUT_PATHS.json OUT.json
   INPUT_PATHS = {schema:"HELD10-BF5E-CLOSURE-INPUTS-v1",inputs:{key:"path",...}}.
   Paths are relative to INPUT_PATHS. The mathematical proof is the pinned R298
   text; success of a local component is not itself a closure proof. */
"use strict";
const IDS={
  "base": "c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159",
  "marked": "8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991",
  "curve": "bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9",
  "shoulder": "6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac",
  "cap": "47297f5f5c5a04616143ed35e617bf4c2ebf9f1998099cd7abe4f69381bf157a"
};
const INPUTS={
  "closure_proof": {
    "sha256": "da1babfd7e4ec8634a0e9507f4149abfa8236b16c02512cf5b443d8f19674181",
    "result_id": "R298"
  },
  "whole_cap_certificate": {
    "sha256": "44a1267758044959b551881dc7e4825ee14ec13a6f135e4763ceaf7bfc079b1d",
    "result_id": "R293"
  },
  "cap_core_interface": {
    "sha256": "66a4b4c0b189cb9c66bbf68eb737c45b7bdbf53ed4dd31adf6ca0ae5e16e6ccb",
    "result_id": "R293"
  },
  "cap_selected_outer_bridge": {
    "sha256": "6bc205c2ab8d55e3521044a9cdb6f99d99d4a2e3933db4a04d0f71eedec375e3",
    "result_id": "R293"
  },
  "shoulder_metric_certificate": {
    "sha256": "2387016924a5b2339a370432d0a2de3f075fff1d41f338be195d96546b752a1e",
    "result_id": "R296"
  },
  "shoulder_geometry_certificate": {
    "sha256": "02d5eb5d904c2f215da8ca075c364d19b7df3b0e9c71f868feadab63812c31e2",
    "result_id": "R297"
  },
  "mean_terminal_receipt": {
    "sha256": "fc6ca1333d461c4e37e5340621fefc94d761ed2080dd041ec1fd175cc9aa4a38",
    "result_id": "R295"
  },
  "directional_terminal_receipt": {
    "sha256": "b3da4a3ff63dc3a32876d19a2b48bc53a2f8a55fdd8dd660185d9cff7f906cd9",
    "result_id": "R295"
  },
  "shoulder_cone_bridge_certificate": {
    "sha256": "72a84764e8418817d79802964547b79dfcd95837a08a01386445de6d2f1d2df1",
    "result_id": "R295"
  },
  "bridge_review": {
    "sha256": "79a59a72b6d9692ef7975a8bea178c5d75a377084ac69202408ca5b8366c67e1",
    "result_id": "R295"
  },
  "mean_placement": {
    "sha256": "40ee03e36dea42f4282424252a55f7092b968eb231047cb6df34b43ce668d414",
    "result_id": "R294"
  },
  "original_terminal_packet": {
    "sha256": "7d1b961ce1f08d5494f16c961d19121a7f1e15a074b183ac360c8676fbbdc0cc",
    "result_id": "R295"
  }
};
const CERTIFICATE_ID="R295-bf5e-segmented-bridge-72a84764";
const SEAM_PARAMETERS={
  "coordinate": "s",
  "cut_s_exact": "7182982917234425/4503599627370496",
  "kernel_source_sha256": "139daf7921927efe045f41188acf01579dd71eb528ed5b1b8c113e77f51a53cb",
  "kernels": {
    "j0_normal": "quintic Hermite",
    "j0_tangent": "three-piece quartic layer 1/64",
    "j1_normal": "quintic Hermite",
    "j1_tangent": "quintic Hermite",
    "j2_normal": "quintic Hermite",
    "j2_tangent": "quintic Hermite"
  }
};
const WIDTHS={
  "j0_normal": "1/100000",
  "j0_tangent": "8/25",
  "j1_normal": "1/100000000",
  "j1_tangent": "1/100000000",
  "j2_normal": "1/100000000",
  "j2_tangent": "1/100000000"
};
const COVERED_COMPONENTS=[
  "original_meridian",
  "original_deep_1152",
  "original_log_windows_59",
  "polar_macro",
  "inner_cap_bridge",
  "cap_cartan",
  "outer_cap_bridge",
  "finite_collar_90",
  "outer_frenet_lift",
  "original_cone",
  "shoulder_cone_bridge",
  "original_shoulder"
];
const PLACEMENT={
  "convention": "original_equator_zero_translate_north_cap_and_cone_then_reflect_unmarked",
  "north_cap_cone_z_shift": {
    "kind": "true_terminal_physical_mean_difference",
    "canonical_curve": "bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9",
    "shoulder_field_sha256": "6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac",
    "cut_s_exact": "7182982917234425/4503599627370496",
    "mean_measure": "du/(2*pi)",
    "integrand": "original_shoulder_X_z_minus_unshifted_original_cone_C_z",
    "proof_input": "mean_terminal_receipt",
    "proof_sha256": "fc6ca1333d461c4e37e5340621fefc94d761ed2080dd041ec1fd175cc9aa4a38",
    "original_packet_sha256": "7d1b961ce1f08d5494f16c961d19121a7f1e15a074b183ac360c8676fbbdc0cc",
    "mean_consumer_source_sha256": "574b341156b2adf2746b3809a0720af372a3d573dc7a42d4a9428efd605788c2",
    "interval_format": "rational_pair",
    "interval_path": [
      "placement",
      "interval"
    ],
    "packet_identity_path": [
      "placement",
      "packet_sha256"
    ],
    "source_identity_path": [
      "placement",
      "source_sha256"
    ]
  }
};

const abs=a=>a<0n?-a:a,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
function q(n,d=1n){if(d===0n)throw Error("Zero rational denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return {n:n/g,d:d/g};}
function readQ(s){if(typeof s!=="string"||!/^[-+]?\d+(\/[1-9]\d*)?$/.test(s))throw Error("Exact rational string required");const [a,b="1"]=s.split("/");return q(BigInt(a),BigInt(b));}
const add=(a,b)=>q(a.n*b.d+b.n*a.d,a.d*b.d),sub=(a,b)=>q(a.n*b.d-b.n*a.d,a.d*b.d);
const mul=(a,b)=>q(a.n*b.n,a.d*b.d),div=(a,b)=>q(a.n*b.d,a.d*b.n);
const cmp=(a,b)=>{const d=a.n*b.d-b.n*a.d;return d<0n?-1:d>0n?1:0;};
const word=a=>String(a.n)+(a.d===1n?"":"/"+a.d);
function decimal(a,places,upper){if(a.n<0n)throw Error("Positive display only");const t=10n**BigInt(places),v=(a.n*t+(upper?a.d-1n:0n))/a.d,s=String(v).padStart(places+1,"0");return s.slice(0,-places)+"."+s.slice(-places);}
function equal(a,b,message){if(JSON.stringify(a)!==JSON.stringify(b))throw Error(message);}
function deriveBounds(review){
 if(review.identity?.field!==IDS.shoulder||review.identity?.curve!==IDS.curve||
    review.continuous_partition_cells!==120||review.all_exact_row_aggregates_verified!==true||
    review.metric_goal_met!==false)throw Error("Different paid exact bridge review");
 if(review.identity?.packet_sha256!==INPUTS.original_terminal_packet.sha256||
    review.inputs?.["directional-mean-terminal.json"]!==INPUTS.directional_terminal_receipt.sha256||
    review.inputs?.["directional-cone-bridge.json"]!==INPUTS.shoulder_cone_bridge_certificate.sha256||
    review.identity?.sources?.["segmented_cone_bridge.cjs"]!==SEAM_PARAMETERS.kernel_source_sha256)throw Error("Different original bridge binding");
 const wanted=Object.keys(WIDTHS).map(k=>({s_derivative:Number(k[1]),type:k.slice(3),width:WIDTHS[k],kernel:SEAM_PARAMETERS.kernels[k]}));
 equal(review.widths,wanted,"Different six exact widths or kernels");
 equal(review.compact_upper,{metric:"22937244831/1250000000000000000000",curvature:"559861581921/1000000000000",radius:"685587000003/500000000000"},"Changed compact upper bounds");
 equal(review.compact_lower,{support:"61746729353/50000000000"},"Changed compact support bound");
 const B=1n<<240n,
 R=q(2632361608186103862421925307429876838977635330951276567114484641109502196n,B),
 sigma=q(803557049195969680142200746562048488774361821590325149119312895882945076n,B),
 axis=q(529649866217711232531465297021317243284176896084927897716069156140057755n,B),
 shoulderMetric=q(9253936964610230148834289336690475658507011800751199943934828n,B),
 capMetric=readQ("521965/100000000000000000"),shift=readQ("1/200000"),
 capR=readQ("1277921979/1000000000"),capS=readQ("11823951949/10000000000"),
 coneR=readQ("13711686204841835/10000000000000000"),coneS=readQ("12349410377359973/10000000000000000"),
 metric=readQ(review.compact_upper.metric),bridgeR=readQ(review.compact_upper.radius),bridgeS=readQ(review.compact_lower.support),bridgeK=readQ(review.compact_upper.curvature),
 K=readQ("2079/625"),reach=div(q(1n),K),D=mul(q(2n),R),materialRatio=div(axis,D),reachRatio=div(reach,D),
 shoulderK=q(5387818282056478472681699305006263986240278689464971811671627077830962375n,B),
 capK=readQ("164163451/50000000"),coneK=readQ("5005708086536595/12500000000000000"),
 oldWitness=readQ("15294526383394505/1000000000000000000000000"),
 height=readQ("3326397/"+String(8192000000n*10n**72n));
 for(const r of [add(capR,shift),add(coneR,shift),bridgeR])if(cmp(r,R)>=0)throw Error("A nonshoulder radius exceeds the selected global bound");
 for(const s of [sub(capS,shift),sub(coneS,shift),bridgeS])if(cmp(s,sigma)<=0)throw Error("A nonshoulder support is below the selected global bound");
 for(const k of [shoulderK,capK,coneK,bridgeK])if(cmp(k,readQ("33/10"))>=0)throw Error("Unmarked Gaussian-peak separation is unpaid");
 if(cmp(sigma,reach)<=0||cmp(materialRatio,readQ("1/10"))<=0||cmp(reachRatio,readQ("1/10"))<=0)throw Error("Original whole-family geometric ratios failed");
 if(cmp(metric,shoulderMetric)<0||cmp(metric,capMetric)<0||cmp(metric,readQ("1/1000000"))>=0||
    cmp(metric,readQ("1/100000000000"))<=0||cmp(mul(q(800n),metric),oldWitness)>=0)throw Error("Incorrect actual refinement/tolerance scope");
 const cutRadius=readQ(review.base.radius_lower),radiusR=readQ("5314247560297185/18014398509481984");
 if(cmp(sub(cutRadius,readQ(WIDTHS.j0_tangent)),radiusR)<=0||review.base.radial_slope_absolute!=="1/1")throw Error("Bridge leaves the original cone domain");
 return {
  metric_upper_exact:word(metric),terminal_tolerance_exact:"1/100000000000",terminal_tolerance_met:false,metric_1e_minus6_gate_met:true,
  radius_upper_exact:word(R),support_lower_exact:word(sigma),principal_curvature_upper_exact:word(K),
  diameter_upper_exact:word(D),diameter_upper_decimal:decimal(D,24,true),
  reach_lower_exact:word(reach),reach_over_diameter_lower_exact:word(reachRatio),reach_over_diameter_lower_decimal:decimal(reachRatio,24,false),
  material_displacement_lower_exact:word(axis),material_over_diameter_lower_exact:word(materialRatio),material_over_diameter_lower_decimal:decimal(materialRatio,24,false),
  euclidean_image_distance_positive:true,euclidean_group:"E(3), including orientation-reversing motions",
  euclidean_image_distance_upper_exact:word(mul(q(2n),height)),explicit_positive_image_distance_lower_bound:null,
  old_R222_error_lower_exact:word(oldWitness),strict_error_ratio_to_R222_less_than:"1/800",
  original_cone_radius_lower_at_bridge_end_exact:word(sub(cutRadius,readQ(WIDTHS.j0_tangent))),
  exact_limit_existence_proved:false,
  scope:"One exactly defined complete C2 family with a finite certified metric error. The original 1e-11 tolerance is not yet reached; later tighter bounds on this same map do not define a new refinement field."
 };
}
function run(configPath,out){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),hash=b=>crypto.createHash("sha256").update(b).digest("hex");
 const config=JSON.parse(fs.readFileSync(configPath,"utf8"));
 if(config.schema!=="HELD10-BF5E-CLOSURE-INPUTS-v1"||!config.inputs)throw Error("Explicit original proof paths required");
 const base=path.dirname(path.resolve(configPath)),files={},data={};
 for(const [key,expected] of Object.entries(INPUTS)){
  if(typeof config.inputs[key]!=="string")throw Error("Missing complete proof input: "+key);
  const filename=path.resolve(base,config.inputs[key]),bytes=fs.readFileSync(filename),sha=hash(bytes);
  if(sha!==expected.sha256)throw Error("Changed original proof file: "+key);
  files[key]={path:filename,sha256:sha};if(key!=="closure_proof")data[key]=JSON.parse(bytes.toString("utf8"));
 }
 equal(data.mean_placement,PLACEMENT,"Changed symbolic d_* placement");
 const mean=data.mean_terminal_receipt.placement,directional=data.directional_terminal_receipt.placement,review=data.bridge_review;
 if(mean?.packet_sha256!==PLACEMENT.north_cap_cone_z_shift.original_packet_sha256||
    mean?.source_sha256!==PLACEMENT.north_cap_cone_z_shift.mean_consumer_source_sha256||
    directional?.source_sha256!=="2a8529ddb785711a45bf2a4a82cf3516405b00877db1ba91367bf547f43a4eda")throw Error("Changed mean packet or consumer source");
 equal(mean.interval,directional.interval,"Different true mean interval between original consumers");
 equal(mean.interval,review.placement.interval,"Different mean interval in the actual bridge");
 if(hash(fs.readFileSync(path.join(__dirname,"segmented_cone_bridge.cjs")))!==SEAM_PARAMETERS.kernel_source_sha256)throw Error("Different original six-kernel source");
 const bounds=deriveBounds(review);
 const ledger={
  schema:"HELD10-CLOSED-SURFACE-LEDGER-v1",
  complete_unmarked_c2_surface:true,whole_spatial_domain:true,all_material_angles:true,
  canonical_curve:IDS.curve,base_metric_sha256:IDS.base,marked_metric_sha256:IDS.marked,
  shoulder_field_sha256:IDS.shoulder,cap_field_sha256:IDS.cap,
  exact_flat_radius:"1/50000000000000000000000000000000000",time_interval_exact:["0","1"],
  shoulder_cone_certificate_id:CERTIFICATE_ID,shoulder_cone_parameters:SEAM_PARAMETERS,shoulder_cone_widths_exact:WIDTHS,
  placement:PLACEMENT,covered_components:COVERED_COMPONENTS,
  proof_files:Object.entries(INPUTS).map(([input,v])=>({input,sha256:v.sha256,result_id:v.result_id})),
  global_bounds:bounds,terminal_tolerance_met:false,actual_bf5e_mesh_generated_here:false,
  construction_definition:"R298 §§2-4: exact original shoulder ODE, exact true physical mean, true Cartesian two-jet differences, six original kernels, complete R293 cap and original cone; mirror the unmarked north, then install only north-three/south-one markers.",
  all_time_definition:"R298 §7 / R212: rotate the unmarked map and the original physical material coordinate oppositely, then add fixed original marker graphs. One d_* for all time.",
  mathematical_proof_sha256:INPUTS.closure_proof.sha256,
  ledger_source_sha256:hash(fs.readFileSync(__filename)),
  existing_component_receipts_modified:false
 };
 fs.mkdirSync(path.dirname(path.resolve(out)),{recursive:true});fs.writeFileSync(out,JSON.stringify(ledger,null,2)+"\n");
 fs.writeFileSync(out+".inputs.json",JSON.stringify({schema:"HELD10-BF5E-CLOSURE-BOUND-INPUTS-v1",inputs:files},null,2)+"\n");
 const report={schema:"HELD10-BF5E-CLOSURE-LEDGER-WRITTEN-v1",ledger_sha256:hash(fs.readFileSync(out)),source_sha256:ledger.ledger_source_sha256,
  mathematical_proof_sha256:ledger.mathematical_proof_sha256,proof_input_count:ledger.proof_files.length,
  full_c2_family_proved:true,terminal_tolerance_met:false,actual_bf5e_mesh_generated_here:false,
  global_bounds:bounds};
 console.log(JSON.stringify(report));return ledger;
}
module.exports={IDS,INPUTS,CERTIFICATE_ID,SEAM_PARAMETERS,WIDTHS,COVERED_COMPONENTS,PLACEMENT,deriveBounds,run};
if(require.main===module)run(...process.argv.slice(2));
