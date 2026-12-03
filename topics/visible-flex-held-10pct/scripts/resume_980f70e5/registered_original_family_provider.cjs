/* Assemble one actually registered original family.
   The cap, shoulder trial and shoulder-cone adapter retain separate identities.
   This file cannot supply a missing bridge certificate or substitute a trial
   polynomial for the continuous surface proven in the closure ledger. */
"use strict";
const CUT="7182982917234425/4503599627370496";
const SHIFT="-658234538667/144115188075855872";
function createProvider(recipe,paths,closure){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),f=require("./registered_closed_family.cjs"),writer=require("./registered_family_mesh.cjs");
 writer.registryShape(recipe);writer.verifyClosure(recipe,closure);
 const c=recipe.preview_components;
 if(!c||!["cap_assets_input","polar_primitive_input","shoulder_input","seam_module_input"].every(k=>typeof c[k]==="string"&&paths[c[k]]))throw Error("Actual preview component inputs are required");
 const read=p=>JSON.parse(fs.readFileSync(p)),sha=b=>crypto.createHash("sha256").update(b).digest("hex");
 const cap=require("./registered_cap_preview_evaluator.cjs").createCapEvaluator(path.dirname(paths[c.cap_assets_input]),path.dirname(paths[c.polar_primitive_input]));
 const shoulder=read(paths[c.shoulder_input]),field=writer.EXPECTED.shoulder_field_sha256,curve=writer.EXPECTED.canonical_curve;
 if(shoulder.schema!=="HELD10-PAID-SHOULDER-PREVIEW-v1"||shoulder.identity.field!==field||shoulder.identity.canonical!==curve||!f.same(shoulder.physical_end_exact,CUT))throw Error("Another actual shoulder or physical cut");
 const placement=require("./registered_family_vertical_placement.cjs").bind(recipe.placement,recipe,paths,closure);
 if(f.compare(recipe.exact_flat_radius,cap.data.primitive.true_cuff_bounds[0])>0)throw Error("The claimed fixed cuff exceeds the proved original cuff");
 const definitionPath=paths[recipe.shoulder_cone_seam.definition_input],definition=read(definitionPath);
 if(sha(fs.readFileSync(definitionPath))!==recipe.inputs[recipe.shoulder_cone_seam.definition_input].sha256)throw Error("Changed original bridge definition");
 const adapter=require(paths[c.seam_module_input]);
 if(typeof adapter.createSeam!=="function")throw Error("Actual s-coordinate seam evaluator is missing");
 const seam=adapter.createSeam({definition,recipe,paths,closure,cap,shoulder});
 if(!seam||seam.schema!=="HELD10-ACTUAL-SHOULDER-CONE-PREVIEW-v1"||seam.canonical!==curve||seam.shoulder_field_sha256!==field||
    seam.certificate_id!==recipe.shoulder_cone_seam.certificate_id||!f.same(seam.exact_cut_s,CUT)||
    JSON.stringify(seam.widths_exact)!==JSON.stringify(recipe.shoulder_cone_seam.widths_exact)||
    seam.exterior_shift_application!=="assembler_once"||JSON.stringify(seam.exterior_shift_definition)!==JSON.stringify(recipe.placement)||
    seam.delta_definition!=="actual_shoulder_s_jets_minus_original_cone_s_jets_and_registered_position_shift"||
    typeof seam.pointFromRadius!=="function"||typeof seam.pointFromArc!=="function")throw Error("Incomplete or different actual shoulder-cone seam");
 const shoulderByLabel=new Map(shoulder.rings.map(r=>[f.word(...f.rational(r.ell_exact)),r])),shift=placement.finite_preview_value,R=require("./sample_registered_shoulder_trial.cjs").rationalHelpers().hex(cap.data.raw.R_hex),Rword=f.word(...R);
 const observations={maximum_finite_inverse_residual:0,shoulder_trial_to_true_position_bounds:[],total_floating_vertex_error_bound:null};
 function placed(v){if(!Array.isArray(v)||v.length!==3||v.some(x=>!Number.isFinite(x)))throw Error("Nonfinite component preview");return [v[0],v[1],v[2]+shift];}
 function unmarkedAt(p,u){
  if(!p||!["r","ell"].includes(p.chart)||typeof p.coordinate_exact!=="string"||!Number.isFinite(u))throw Error("Fixed physical material label required");
  const label=f.word(...f.rational(p.coordinate_exact));
  if(p.chart==="r"){
   // The full cone can contain part of a wide s-bridge.  Route every cone
   // radius through the actual seam adapter rather than assuming it is local.
   return placed(f.compare(label,Rword)<=0?cap.point(label,u):seam.pointFromRadius(label,u));
  }
  if(f.compare(label,CUT)>0)return placed(seam.pointFromArc(label,u));
  const ring=shoulderByLabel.get(label);if(!ring)throw Error("Unpaid finite shoulder ring; preserve the original sample plan");
  const value=require("./sample_registered_shoulder_trial.cjs").evaluateRing(shoulder,ring,u);
  observations.maximum_finite_inverse_residual=Math.max(observations.maximum_finite_inverse_residual,Math.abs(value.finite_inverse_residual));
  return value.xyz;
 }
 const bounds=[...new Map(shoulder.rings.map(r=>[r.ell_exact,{ell_exact:r.ell_exact,...r.certified_trial_to_true_position_bound}])).values()];
 observations.shoulder_trial_to_true_position_bounds=bounds;
 return {identity:{...writer.EXPECTED},exactFlatRadius:recipe.exact_flat_radius,poleHeight:cap.poleHeight+shift,unmarkedAt,
  closure_certificate_sha256:recipe.closure_certificate.sha256,
  previewErrorLedger(){return {schema:"HELD10-COMPONENT-PREVIEW-ERROR-LEDGER-v1",shoulder_identity:shoulder.identity,cap_identity:cap.identity,
    actual_seam_certificate:seam.certificate_id,exact_cut_s:CUT,vertical_placement:placement,legacy_reference_shift_exact:SHIFT,...observations,
    seam:typeof seam.previewErrorLedger==="function"?seam.previewErrorLedger():null,
    scope:"The continuous closed surface is defined by its cited original certificates. Mesh coordinates are finite component evaluations. The shoulder trial-to-true bounds do not include floating interpolation, angular inversion, exterior rotation, cap/cone interpolation, or seam evaluation; the exact mean-shift interval is reported separately, and no uncomputed total vertex error is asserted."};}};
}
module.exports={CUT,SHIFT,createProvider};
