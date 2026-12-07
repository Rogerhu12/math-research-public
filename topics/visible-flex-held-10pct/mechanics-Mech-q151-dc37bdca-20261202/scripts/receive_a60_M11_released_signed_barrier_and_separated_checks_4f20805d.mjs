import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

function deriveReleasedPair(minimum,saddle,oldPair){
  if(minimum.role!=="minimum"||saddle.role!=="saddle")throw Error("Unexpected endpoint roles");
  const h=oldPair.h_mm,by_rule={};
  const difference=(a,b)=>({old:a,new:b,signed_change:b-a,absolute_change:Math.abs(b-a),relative_to_new:b===0?null:Math.abs(b-a)/Math.abs(b),within_2pct:b===0?null:Math.abs(b-a)/Math.abs(b)<=0.02});
  for(const tag of ["G3","G5"]){
    const well=minimum.by_rule?.[tag]?.accepted, sad=saddle.by_rule?.[tag]?.accepted;
    const w=minimum.accepted_two_source?.by_rule?.[tag],s=saddle.accepted_two_source?.by_rule?.[tag];
    if(!well||!sad||!w||!s)throw Error("Both measured source endpoints required: "+tag);
    for(const [name,a] of [["well",well],["saddle",sad]]){
      if(a.h_mm!==h||!a.fixed_section_stationary||!a.radial_tangent_resolved||!a.expected_branch_slope||!(a.measured_normalized_k_N_per_mm>0))throw Error("Actual original endpoint gate failed: "+tag+"/"+name);
      if(!["energy_J","membrane_J","bending_J","C_mm","measured_slope_N_per_mm"].every(k=>Number.isFinite(a[k])))throw Error("Nonfinite endpoint quantity");
    }
    if(!(well.measured_slope_N_per_mm>0&&sad.measured_slope_N_per_mm<0))throw Error("Measured radial signs do not identify well and saddle");
    const actual=Object.fromEntries(["energy_J","membrane_J","bending_J"].map(k=>[k,sad[k]-well[k]]));
    const old=oldPair.barrier_and_endpoint_comparisons.by_rule[tag],e=old.endpoint_responses;
    const retained=Object.fromEntries(["energy_J","membrane_J","bending_J"].map(k=>[k,e.saddle[k].M9-e.well[k].M9]));
    const fixed=old.M11_saddle_minus_minimum;
    by_rule[tag]={h_mm:h,well: {C_mm:well.C_mm,state:well.state},saddle:{C_mm:sad.C_mm,state:sad.state},released_saddle_minus_well:actual,positive_net_barrier:actual.energy_J>0,membrane_plus_bending_minus_net_J:actual.membrane_J+actual.bending_J-actual.energy_J,unchanged_fixed_space_M9_to_M11:Object.fromEntries(Object.keys(actual).map(k=>[k,difference(retained[k],fixed[k])])),same_M11_release_effect:Object.fromEntries(Object.keys(actual).map(k=>[k,difference(fixed[k],actual[k])])),combined_M9_fixed_to_M11_released:Object.fromEntries(Object.keys(actual).map(k=>[k,difference(retained[k],actual[k])])),R_family:actual.energy_J/old.family_bending_J,R_angle:actual.energy_J/old.angle_bending_J,local_dR_family_dlnh:-2*actual.membrane_J/old.family_bending_J,local_dR_angle_dlnh:-2*actual.membrane_J/old.angle_bending_J,local_residual_energy_scale_J:well.fixed_section_correction_J+well.radial_local_energy_scale_J+sad.fixed_section_correction_J+sad.radial_local_energy_scale_J,physical_rows_max:{well:Math.max(...well.physical_rows.errors.map(Math.abs)),saddle:Math.max(...sad.physical_rows.errors.map(Math.abs))}};
  }
  return {by_rule,sources:Object.fromEntries(["energy_J","membrane_J","bending_J"].map(k=>[k,difference(by_rule.G3.released_saddle_minus_well[k],by_rule.G5.released_saddle_minus_well[k])])),new_free_surface_strain_peaks:"not output by these workers; no inference from marker jet changes",space_scope:"Fixed M9->fixed M11 is a space comparison; fixed M11->released M11 is a release effect; their combined difference is not an independent two-level fully free space comparison."};
}

function receive(plan, source) {
  const out=deriveReleasedPair(source.minimum,source.saddle,source.fixed_pair);
  for(const tag of ["G3","G5"]){
    const check=source.archive_pair.same_thickness_released_pair.by_rule[tag];
    if(check.h_mm!==out.by_rule[tag].h_mm)throw Error("Different source thickness");
    for(const key of ["energy_J","membrane_J","bending_J"]){
      if(check.released_M11_saddle_minus_well_J[key]!==out.by_rule[tag].released_saddle_minus_well[key])throw Error("Different archived signed difference");
    }
    for(const endpoint of [source.minimum.by_rule[tag].accepted,source.saddle.by_rule[tag].accepted]){
      if(Math.max(...endpoint.physical_rows.errors.map(Math.abs))>1e-8||endpoint.physical_rows.registration_min_eigen_mm2<=0)throw Error("Physical constraint gate");
    }
  }
  const member=source.archive_sources.original_documents["finite_M11_free_chord_local_branch.json"];
  if(member.sha256!==plan.source_inputs.saddle.sha256||member.bytes!==plan.source_inputs.saddle.bytes)throw Error("Different original saddle member");
  return {session:"Mech-q151-4f20805d-20261202",angle_deg:60,h_mm:out.by_rule.G5.h_mm,source_inputs:plan.source_inputs,original_saddle_archive:source.archive_sources.archive,...out};
}

const root=path.resolve(process.argv[2]||'.');
const plan=JSON.parse(fs.readFileSync(path.join(root,'parameters/a60_M11_released_signed_barrier_and_separated_checks_4f20805d.json'),'utf8'));
const source={};
for(const [name,item] of Object.entries(plan.source_inputs)){
  const raw=fs.readFileSync(path.join(root,item.path));
  if(raw.length!==item.bytes||crypto.createHash('sha256').update(raw).digest('hex')!==item.sha256)throw Error('Changed original '+item.path);
  source[name]=JSON.parse(raw);
}
fs.writeFileSync(path.join(root,'results/source_receipts',plan.stem+'.json'),JSON.stringify(receive(plan,source))+'\n');
