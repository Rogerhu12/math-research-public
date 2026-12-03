"use strict";
/* Prepare the actual R298 family export from authenticated existing artifacts.
   This file only reconstructs small parameters, proof links and preview inputs.
   It does not solve a cap or shoulder, and it never claims the 1e-11 goal. */
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const ledger=require("./write_bf5e_closed_family_ledger.cjs"),family=require("./registered_closed_family.cjs");
const hash=b=>crypto.createHash("sha256").update(b).digest("hex"),fileHash=f=>hash(fs.readFileSync(f));
const PROOF="R298-the-complete-bf5e-marked-closed-family.md";
const PREVIEW={
 cap_assets:"13eccad9d1081df5dcd01395ef43449c7c2cede5fbb4c7f0cfcd5878f610fcbe",
 polar_primitive:"2ae66f1f15d978f9a77ea06d77f2cbdb37f04383121bf7650bf9746cb7d98fb9",
 shoulder_preview:"8da2914470e4c648dc09f570fb6d7648b0a61c8d038ccbe15e99d8951e153795",
 component_preview:"2fd543d39a4a1f5d358375c3dbccffae26be4a024b681ba9162cdaba056c210e",
 raw_original:"9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7",
 terminal_preview:"12721c143ba689461dd713b5ffe34ed8c8ee2f68c753f8fe9808c3320f31fb60"
};
function allFiles(root,result=[]){for(const e of fs.readdirSync(root,{withFileTypes:true})){const f=path.join(root,e.name);if(e.isDirectory())allFiles(f,result);else if(e.isFile())result.push(f);}return result;}
function write(file,data){fs.mkdirSync(path.dirname(file),{recursive:true});fs.writeFileSync(file,JSON.stringify(data,null,2)+"\n");}
function run(artifactDirectory,outDirectory){
 const artifacts=path.resolve(artifactDirectory),out=path.resolve(outDirectory),params=path.join(out,"parameters");
 fs.mkdirSync(params,{recursive:true});
 const byHash=new Map(),catalog=[];
 for(const f of allFiles(artifacts)){
  const sha=fileHash(f);if(!byHash.has(sha))byHash.set(sha,[]);byHash.get(sha).push(f);
 }
 function choose(key,sha){
  const candidates=byHash.get(sha)||[];
  if(!candidates.length)throw Error("The exact paid file is missing: "+key+" "+sha);
  candidates.sort((a,b)=>a.length-b.length||a.localeCompare(b));const f=candidates[0];
  catalog.push({input:key,sha256:sha,artifact_relative_path:path.relative(artifacts,f),identical_copies:candidates.length});
  return f;
 }
 const inputs={};
 for(const [key,sha]of Object.entries(PREVIEW))inputs[key]=choose(key,sha);
 const proof=path.resolve(__dirname,"../../results",PROOF);
 if(fileHash(proof)!==ledger.INPUTS.closure_proof.sha256)throw Error("The frozen mathematical closure proof changed");
 inputs.closure_proof=proof;
 for(const [key,v]of Object.entries(ledger.INPUTS)){
  if(key==="closure_proof"||key==="mean_placement")continue;
  inputs[key]=choose(key,v.sha256);
 }
 if(!inputs.original_terminal_packet)throw Error("The original exact-cut packet must be a direct closure input");
 const meanPlacement=path.join(params,"mean-placement.json");
 require("./export_registered_mean_placement.cjs").run(inputs.mean_terminal_receipt,meanPlacement);
 if(fileHash(meanPlacement)!==ledger.INPUTS.mean_placement.sha256)throw Error("Different exact physical mean configuration");
 inputs.mean_placement=meanPlacement;
 const raw=JSON.parse(fs.readFileSync(inputs.raw_original)),packet=JSON.parse(fs.readFileSync(inputs.original_terminal_packet));
 const Q=require("./sample_registered_shoulder_trial.cjs").rationalHelpers();
 const rc=Q.rat(packet.radius_center),re=Q.rat(packet.radius_error);
 if(Q.cmp(re,[0n,1n])<0||packet.chart_inactive!==true||packet.rpp_exact_zero!==true)throw Error("The original true cut is not on the authenticated cone");
 const definition={
  schema:"HELD10-REGISTERED-SHOULDER-CONE-DEFINITION-v1",
  canonical_curve:ledger.IDS.curve,shoulder_field_sha256:ledger.IDS.shoulder,certificate_id:ledger.CERTIFICATE_ID,
  coordinate:"s",cut_s_exact:ledger.SEAM_PARAMETERS.cut_s_exact,W_hex:raw.W_hex,
  widths_exact:ledger.WIDTHS,kernels:ledger.SEAM_PARAMETERS.kernels,kernel_source_sha256:ledger.SEAM_PARAMETERS.kernel_source_sha256,
  placement:ledger.PLACEMENT,
  bridge_certificate_input:"shoulder_cone_bridge_certificate",bridge_certificate_sha256:ledger.INPUTS.shoulder_cone_bridge_certificate.sha256,
  original_radius_at_cut:{
   definition:"true_original_meridian_radius_at_the_exact_physical_cut",
   proof_input:"original_terminal_packet",proof_sha256:ledger.INPUTS.original_terminal_packet.sha256,
   center_field:"radius_center",error_field:"radius_error",
   center_exact:packet.radius_center,error_exact:packet.radius_error,
   bounds:[Q.word(Q.sub(rc,re)),Q.word(Q.add(rc,re))]
  },
  preview_terminal_input:"terminal_preview",
  preview_scope:"The exact continuous coefficients are the original ODE-to-cone Cartesian two-jet differences with d_*. The finite adapter reads the authenticated direct terminal samples and records all unresolved evaluation errors separately."
 };
 const definitionFile=path.join(params,"shoulder-cone-definition.json");write(definitionFile,definition);inputs.shoulder_cone_definition=definitionFile;
 inputs.seam_module=require.resolve("./registered_shoulder_cone_preview.cjs");
 const markers=path.join(params,"original-markers.json");write(markers,family.markerDefinition());family.validateMarkers(JSON.parse(fs.readFileSync(markers)));
 const closureConfig=path.join(out,"closure-inputs.json");
 write(closureConfig,{schema:"HELD10-BF5E-CLOSURE-INPUTS-v1",inputs:Object.fromEntries(Object.keys(ledger.INPUTS).map(k=>[k,path.relative(out,inputs[k])]))});
 const closureFile=path.join(out,"closure-ledger.json");const closure=ledger.run(closureConfig,closureFile);
 if(closure.terminal_tolerance_met!==false)throw Error("This assembly must retain the actual currently paid tolerance status");
 const source_commit=require("node:child_process").execFileSync("git",["-C",__dirname,"rev-parse","HEAD"],{encoding:"utf8"}).trim();
 const sourceFor={
  original_meridian:"shoulder_metric_certificate",original_deep_1152:"whole_cap_certificate",original_log_windows_59:"whole_cap_certificate",
  polar_macro:"whole_cap_certificate",inner_cap_bridge:"cap_core_interface",cap_cartan:"whole_cap_certificate",
  outer_cap_bridge:"cap_selected_outer_bridge",finite_collar_90:"whole_cap_certificate",outer_frenet_lift:"whole_cap_certificate",
  original_cone:"original_terminal_packet",shoulder_cone_bridge:"shoulder_cone_bridge_certificate",original_shoulder:"shoulder_metric_certificate"
 };
 const coverage=ledger.COVERED_COMPONENTS.map(component=>({component,source_input:sourceFor[component],definition_id:"R298 / "+component+" / the fixed original bf5e construction"}));
 const spec={
  schema:"HELD10-ACTUAL-FAMILY-ASSEMBLY-v1",source_commit,
  input_paths:Object.fromEntries(Object.entries(inputs).map(([key,f])=>[key,path.relative(out,f)])),
  preview_components:{cap_assets_input:"cap_assets",polar_primitive_input:"polar_primitive",shoulder_input:"shoulder_preview",seam_module_input:"seam_module"},
  component_preview_input:"component_preview",raw_input:"raw_original",angular_count:64,coverage,
  shoulder_cone_seam:{certificate_id:ledger.CERTIFICATE_ID,definition_input:"shoulder_cone_definition",parameters:ledger.SEAM_PARAMETERS,widths_exact:ledger.WIDTHS},
  placement:ledger.PLACEMENT,marked_definition:path.relative(out,markers),closure_certificate:path.relative(out,closureFile)
 };
 const specFile=path.join(out,"assembly-spec.json");write(specFile,spec);
 write(path.join(out,"paid-input-catalog.json"),{
  schema:"HELD10-ACTUAL-FAMILY-INPUT-CATALOG-v1",source_commit,original_artifact_paths:catalog,
  generated_parameters:Object.fromEntries([["mean_placement",meanPlacement],["original_markers",markers],["shoulder_cone_definition",definitionFile]].map(([key,f])=>[key,{path:path.relative(out,f),sha256:fileHash(f)}])),
  proof_sha256:ledger.INPUTS.closure_proof.sha256,closure_ledger_sha256:fileHash(closureFile),
  closure_source_sha256:fileHash(require.resolve("./write_bf5e_closed_family_ledger.cjs")),
  preparation_source_sha256:fileHash(__filename),runtime:{deno:globalThis.Deno?.version?.deno||null,node:process.version},
  original_fields_resolved_again:false,terminal_tolerance_met:false,
  scope:"All numerical component fields are inherited byte-for-byte. Only small exact parameter files and the already proved closure ledger have been regenerated for the same family. The following mesh is a finite preview, not an additional C2 or approximation proof."
 });
 const answer={assembly_inputs_prepared:true,source_commit,proof_input_count:Object.keys(ledger.INPUTS).length,
  specification_sha256:fileHash(specFile),definition_sha256:fileHash(definitionFile),closure_ledger_sha256:fileHash(closureFile),
  true_cut_radius_bounds:definition.original_radius_at_cut.bounds,terminal_tolerance_met:false};
 console.log(JSON.stringify(answer));return {specFile,closureFile,...answer};
}
module.exports={run,PREVIEW};if(require.main===module)run(...process.argv.slice(2));
