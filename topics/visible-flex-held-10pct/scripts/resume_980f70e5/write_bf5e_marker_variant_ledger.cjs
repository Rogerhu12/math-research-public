"use strict";
/* R300: pure exact global marker substitution; no field evaluation or mesh generation. */
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const INPUTS=Object.freeze({
  "parent_closure_ledger": "3114c111b083b12b0b76b5b6c0d4a821e1e43fdb97f419dcd3bd37a3a79605c3",
  "marker_definition": "bbafa7382bf7373a8f9b95c0b1c6c78d94249545da85dd183f4af8c46183bfb9",
  "variant_proof": "4cf057b9acacabc6fbebec6be3b49eed02534a4afacbf0d535a3178d0ab31646"
});
const BASE="c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159";
const OLD_METRIC="8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991";
const NEW_METRIC="d3a09c9372479e1ea423ce2f647cf41e2a902ae5687df14bf31cd7a702f8c971";
const CANONICAL="bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9";
const SHOULDER="6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac";
const CAP="47297f5f5c5a04616143ed35e617bf4c2ebf9f1998099cd7abe4f69381bf157a";
const B=1n<<240n;
const RNUM=2632361608186103862421925307429876838977635330951276567114484641109502196n;
const SNUM=803557049195969680142200746562048488774361821590325149119312895882945076n;
const DNUM=5264722885484066689492111110676521715125984937841443160392025245765752958n;
const ANUM=529649866217711232531465297021317243284176896084927897716069156140057755n;
function need(ok,msg){if(!ok)throw Error(msg);}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const t=a%b;a=b;b=t;}return a;}
function q(a,b=1n){a=BigInt(a);b=BigInt(b);need(b!==0n,"Zero denominator");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return {n:a/g,d:b/g};}
function parse(s){need(typeof s==="string"&&/^-?\d+(\/[1-9]\d*)?$/.test(s),"Expected exact rational");const a=s.split("/");return q(a[0],a[1]||"1");}
const add=(a,b)=>q(a.n*b.d+b.n*a.d,a.d*b.d),sub=(a,b)=>q(a.n*b.d-b.n*a.d,a.d*b.d);
const mul=(a,b)=>q(a.n*b.n,a.d*b.d),div=(a,b)=>q(a.n*b.d,a.d*b.n),sq=a=>mul(a,a);
const cmp=(a,b)=>{const z=a.n*b.d-b.n*a.d;return z<0n?-1:z>0n?1:0;};
const out=a=>a.n+"/"+a.d;
const canonical=x=>Array.isArray(x)?x.map(canonical):x&&typeof x==="object"?Object.fromEntries(Object.keys(x).sort().map(k=>[k,canonical(x[k])])):x;
const sha=x=>crypto.createHash("sha256").update(x).digest("hex");
function decimal(a,up=false,places=24){need(a.n>=0n,"Nonnegative decimal only");const s=10n**BigInt(places),v=(a.n*s+(up?a.d-1n:0n))/a.d;return v/s+"."+String(v%s).padStart(places,"0");}
function derive(parent,definition){
 need(parent.schema==="HELD10-CLOSED-SURFACE-LEDGER-v1","Wrong parent schema");
 need(parent.base_metric_sha256===BASE&&parent.marked_metric_sha256===OLD_METRIC,"Wrong parent metric");
 need(parent.canonical_curve===CANONICAL&&parent.shoulder_field_sha256===SHOULDER&&parent.cap_field_sha256===CAP,"Different unmarked field");
 need(parent.complete_unmarked_c2_surface===true&&parent.whole_spatial_domain===true&&parent.all_material_angles===true&&parent.terminal_tolerance_met===true,"Incomplete parent");
 need(JSON.stringify(parent.time_interval_exact)==='["0","1"]',"Different time interval");
 need(parent.proof_files.length===20&&parent.covered_components.length===12,"Incomplete parent dependencies");
 const g=parent.global_bounds;
 need(g.metric_upper_exact==="600171258471/100000000000000000000000"&&g.terminal_tolerance_exact==="1/100000000000","Different original tolerance or bound");
 need(cmp(parse(g.radius_upper_exact),q(RNUM,B))===0&&cmp(parse(g.support_lower_exact),q(SNUM,B))===0,"Different parent geometry");
 need(cmp(parse(g.material_displacement_lower_exact),q(ANUM,B))===0,"Different physical axis witness");
 need(definition.base_metric_sha256===BASE&&definition.schema==="held10.fixed_marked_metric.v1","Wrong definition");
 need(sha(JSON.stringify(canonical(definition)))===NEW_METRIC,"Different final canonical marker metric");
 need(definition.markers.length===4,"Four markers required");
 const a=q(1n,10n**36n),h=q(3326397n,8192000000n*10n**72n),K=q(328327n,100000n),K0=q(3283269020n,1000000000n);
 const centers=[[out(div(a,q(4))),"0"],["0",out(div(a,q(4)))],[out(div(a,q(-4))),"0"],["0","0"]];
 const checks=[];
 for(let i=0;i<4;i++){
  const m=definition.markers[i],k=q(3283269997n+BigInt(i),1000000000n),r2=parse(m.radius_squared);
  need(m.side===(i===3?"south":"north"),"Changed marker side");
  need(cmp(parse(m.height),h)===0,"Changed fixed height");
  need(m.center.length===2&&m.center.every((v,j)=>cmp(parse(v),parse(centers[i][j]))===0),"Changed marker center");
  need(cmp(div(mul(q(8),h),r2),k)===0,"Incorrect final peak");
  need(cmp(r2,div(sq(a),q(31n**2n)))<0,"Support radius too large");
  need(cmp(k,K0)>0,"Peak not above the complete current unmarked bound");
  need(cmp(k,q(3326397n+BigInt(i),1000000n))<0,"Peak not below original corresponding peak");
  checks.push({j:i+1,curvature_exact:out(k),radius_squared_exact:out(r2),support_bound:"r_j < 10^-36/31",strict_above_complete_unmarked_bound:true});
 }
 need(cmp(mul(q(4),div(sq(a),q(31n**2n))),div(sq(a),q(8)))<0,"Intersecting north supports");
 need(cmp(mul(q(35n,124n),a),q(1n,50000000000000000000000000000000000n))<0,"Not in the original true flat cuff");
 const V=div(a,q(9)),scap=q(11823901949n,10000000000n),L=q(1278n,1000n);
 const markerSupport=div(sub(sub(scap,h),mul(L,V)),add(q(1),sq(V)));
 need(cmp(markerSupport,q(118239n,100000n))>0,"Insufficient new support");
 need(cmp(add(q(1277926979n,1000000000n),h),L)<0,"Changed marker radius not bounded");
 need(cmp(markerSupport,q(SNUM,B))>0&&cmp(L,q(RNUM,B))<0,"Global support/radius not retained");
 const diameterLo=q(DNUM,B),diameterHi=q(2n*RNUM,B),reach=q(100000n,328327n);
 need(cmp(add(L,q(1489864n,1000000n)),diameterLo)<0,"Diameter may be controlled by a changed point");
 need(cmp(q(SNUM,B),reach)>0,"Global normal layers unavailable");
 const lo=div(reach,diameterHi),hi=div(reach,diameterLo),mat=div(q(ANUM,B),diameterHi),eu=div(mul(q(2),h),diameterLo);
 need(cmp(lo,q(1n,10n))>0&&cmp(mat,q(1n,10n))>0,"Original ratio goal failed");
 need(cmp(eu,q(2726n,10n**79n))<0,"Incorrect image-distance upper bound");
 const ratio=sub(div(reach,q(625n,2079n)),q(1));
 need(cmp(ratio,q(4313n,328327n))===0,"Wrong reach improvement");
 return {
  schema:"HELD10-FIXED-HEIGHT-MARKER-VARIANT-LEDGER-v1",
  result_id:"R300",complete_marked_c2_family:true,complete_unmarked_c2_surface:true,whole_spatial_domain:true,all_material_angles:true,
  time_interval_exact:["0","1"],canonical_curve:CANONICAL,base_metric_sha256:BASE,marked_metric_sha256:NEW_METRIC,
  parent_marked_metric_sha256:OLD_METRIC,shoulder_field_sha256:SHOULDER,cap_field_sha256:CAP,
  parent_closure_ledger_sha256:INPUTS.parent_closure_ledger,marker_definition_sha256:INPUTS.marker_definition,
  mathematical_proof_sha256:INPUTS.variant_proof,
  same_unmarked_surface_as_parent:true,same_marked_surface_as_parent:false,new_fixed_metric:true,
  no_original_equation_or_field_evaluated:true,actual_variant_mesh_generated_here:false,
  original_material_labels_and_topology_retained:true,existing_component_receipts_modified:false,
  exact_flat_radius:parent.exact_flat_radius,placement:parent.placement,
  shoulder_cone_certificate_id:parent.shoulder_cone_certificate_id,shoulder_cone_parameters:parent.shoulder_cone_parameters,
  shoulder_cone_widths_exact:parent.shoulder_cone_widths_exact,covered_components:parent.covered_components,
  input_files:Object.entries(INPUTS).map(([input,sha256])=>({input,sha256})),
  inherited_parent_proof_files:parent.proof_files,
  marker_checks:checks,
  global_bounds:{
   metric_upper_exact:g.metric_upper_exact,terminal_tolerance_exact:g.terminal_tolerance_exact,terminal_tolerance_met:true,
   radius_upper_exact:out(q(RNUM,B)),support_lower_exact:out(q(SNUM,B)),
   principal_curvature_upper_exact:out(K),reach_exact:out(reach),
   diameter_lower_exact:out(diameterLo),diameter_upper_exact:out(diameterHi),
   diameter_identical_to_parent_at_every_time:true,
   reach_over_diameter_lower_exact:out(lo),reach_over_diameter_upper_exact:out(hi),
   reach_over_diameter_lower_decimal:decimal(lo),reach_over_diameter_upper_decimal:decimal(hi,true),
   material_displacement_lower_exact:g.material_displacement_lower_exact,
   material_over_diameter_lower_exact:out(mat),material_over_diameter_lower_decimal:decimal(mat),
   euclidean_group:"E(3), including orientation-reversing motions",euclidean_image_distance_positive:true,
   euclidean_image_distance_upper_exact:out(mul(q(2),h)),euclidean_over_diameter_upper_exact:out(eu),
   euclidean_over_diameter_strict_decimal_upper:"2.726e-76",explicit_positive_image_distance_lower_bound:null,
   reach_relative_improvement_exact:out(ratio),exact_limit_existence_proved:false,global_optimum_proved:false
  },
  refinement_transport:{
   fixed_metric_sha256:NEW_METRIC,all_original_unmarked_layers_install_the_same_final_markers:true,
   same_original_metric_and_parameters_and_time_range:true,
   exact_error_identity:"sup_M ||(F_dagger_n,t)^*e-g_dagger||_g_dagger = sup_M ||Y_n^*e-g||_g",
   strict_error_ratio_to_original_R222_less_than:g.strict_error_ratio_to_R222_less_than,
   earlier_layers_do_not_inherit_final_bf5e_peak_uniqueness:true
  },
  geometric_proof_scope:"R300: complete own unmarked curvature bound, new marker geometry, global normal layers and fourth radial peak, unchanged exact diameter, fixed four-peak E(3) identification; no new field.",
  finite_delivery_scope:"This ledger does not relabel the old PLY as the new marked surface. A separate actual marker-only export must record new file hashes and retain split marker heights."
 };
}
function validateTexts(texts){
 for(const [key,expected]of Object.entries(INPUTS))need(typeof texts[key]==="string"&&sha(texts[key])===expected,"Input SHA mismatch: "+key);
 return derive(JSON.parse(texts.parent_closure_ledger),JSON.parse(texts.marker_definition));
}
function run(configPath,outPath){
 const config=JSON.parse(fs.readFileSync(configPath,"utf8"));
 need(config.schema==="HELD10-FIXED-HEIGHT-MARKER-VARIANT-INPUTS-v1","Wrong input manifest schema");
 const root=path.dirname(path.resolve(configPath)),texts={};
 for(const key of Object.keys(INPUTS)){need(typeof config[key]==="string","Missing input path: "+key);texts[key]=fs.readFileSync(path.resolve(root,config[key]),"utf8");}
 const result=validateTexts(texts);result.ledger_source_sha256=sha(fs.readFileSync(__filename));
 const encoded=JSON.stringify(result)+"\n";fs.writeFileSync(outPath,encoded);
 console.log(JSON.stringify({stage:"R300_exact_fixed_height_marker_variant",sha256:sha(encoded),source_sha256:result.ledger_source_sha256,inputs:INPUTS,global_bounds:result.global_bounds,checks:result.marker_checks,marked_metric_sha256:result.marked_metric_sha256,parent_closure_ledger_sha256:result.parent_closure_ledger_sha256}));
 return result;
}
module.exports={INPUTS,BASE,OLD_METRIC,NEW_METRIC,derive,validateTexts,run};
if(require.main===module){need(process.argv.length===4,"Usage: node write_bf5e_marker_variant_ledger.cjs INPUTS.json OUT.json");run(process.argv[2],process.argv[3]);}
