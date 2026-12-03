/* Exact vertical-placement definitions and finite preview values.
   The true physical mean is a symbolic parameter bound to its own receipt.
   A display midpoint never replaces that parameter in the continuous family. */
"use strict";
const CONVENTION="original_equator_zero_translate_north_cap_and_cone_then_reflect_unmarked";
const LEGACY_SHIFT="-658234538667/144115188075855872";
const CUT="7182982917234425/4503599627370496";
function validate(p){
 const f=require("./registered_closed_family.cjs"),id=require("./registered_family_mesh.cjs").EXPECTED;
 if(!p||p.convention!==CONVENTION)throw Error("The original equator and north-before-reflection placement are required");
 if(Object.hasOwn(p,"north_cap_cone_z_shift_exact")){
  if(Object.hasOwn(p,"north_cap_cone_z_shift")||!f.same(p.north_cap_cone_z_shift_exact,LEGACY_SHIFT))throw Error("Different historical fixed-rational placement");
  return {kind:"fixed_rational",exact_value:LEGACY_SHIFT};
 }
 const d=p.north_cap_cone_z_shift;
 if(!d||d.kind!=="true_terminal_physical_mean_difference"||d.canonical_curve!==id.canonical_curve||
    d.shoulder_field_sha256!==id.shoulder_field_sha256||!f.same(d.cut_s_exact,CUT)||d.mean_measure!=="du/(2*pi)"||
    d.integrand!=="original_shoulder_X_z_minus_unshifted_original_cone_C_z"||
    typeof d.proof_input!=="string"||!/^[0-9a-f]{64}$/.test(d.proof_sha256||"")||
    !/^[0-9a-f]{64}$/.test(d.original_packet_sha256||"")||!/^[0-9a-f]{64}$/.test(d.mean_consumer_source_sha256||"")||
    d.interval_format!=="rational_pair"||[d.interval_path,d.packet_identity_path,d.source_identity_path].some(p=>!Array.isArray(p)||!p.length||p.some(x=>typeof x!=="string"&&!Number.isInteger(x))))throw Error("An own-field true physical-mean definition is required");
 return {kind:d.kind,descriptor:d};
}
function intervalValue(bounds){
 const Q=require("./sample_registered_shoulder_trial.cjs").rationalHelpers();
 if(!Array.isArray(bounds)||bounds.length!==2||bounds.some(x=>typeof x!=="string"))throw Error("The actual mean-shift receipt must give two exact rational strings");
 const a=Q.rat(bounds[0]),b=Q.rat(bounds[1]);if(Q.cmp(a,b)>0)throw Error("Reversed true mean-shift interval");
 const center=Q.div(Q.add(a,b),[2n,1n]),error=Q.div(Q.sub(b,a),[2n,1n]);
 return {true_value_interval_exact:[Q.word(a),Q.word(b)],finite_preview_value_exact:Q.word(center),finite_preview_value:Q.num(center),
  exact_parameter_uncertainty_radius:Q.word(error)};
}
function bind(placement,recipe,paths,closure){
 const chosen=validate(placement);
 if(chosen.kind==="fixed_rational")return {...chosen,...intervalValue([chosen.exact_value,chosen.exact_value]),definition:placement};
 const d=chosen.descriptor,ref=recipe.inputs[d.proof_input];
 if(!ref||ref.sha256!==d.proof_sha256||!paths[d.proof_input]||!closure.proof_files.some(p=>p.input===d.proof_input&&p.sha256===d.proof_sha256))throw Error("The true translation requires its actual own-field proof input");
 const fs=require("node:fs"),crypto=require("node:crypto"),bytes=fs.readFileSync(paths[d.proof_input]);
 if(crypto.createHash("sha256").update(bytes).digest("hex")!==d.proof_sha256)throw Error("Changed mean-shift receipt bytes");
 const receipt=JSON.parse(bytes),at=keys=>{let v=receipt;for(const k of keys){if(v===null||typeof v!=="object"||!Object.hasOwn(v,k))throw Error("Missing actual physical-mean receipt field");v=v[k];}return v;};
 if(at(d.packet_identity_path)!==d.original_packet_sha256||at(d.source_identity_path)!==d.mean_consumer_source_sha256)throw Error("The actual mean receipt belongs to another packet or source");
 const value=at(d.interval_path);
 return {kind:d.kind,exact_value:null,definition:placement,proof_input:d.proof_input,proof_sha256:d.proof_sha256,original_packet_sha256:d.original_packet_sha256,mean_consumer_source_sha256:d.mean_consumer_source_sha256,...intervalValue(value),
  scope:"The exact parameter is the full physical-u mean of the original shoulder height minus the unshifted original cone height at the same exact cut. The interval midpoint is only a finite mesh display value; centered endpoint errors are never assigned to the historical fixed-rational translation."};
}
module.exports={CONVENTION,LEGACY_SHIFT,CUT,validate,intervalValue,bind};
