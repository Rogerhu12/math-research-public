import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {existsSync, readFileSync, writeFileSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {fileURLToPath} from 'node:url';

function receive(plan,data) {
  const {report,identity}=data;
  const check=(ok,why)=>{if(!ok) throw Error(why)};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  check(report.physical_dimension===3735 && report.fixed_S_dimension===3728 && report.degree===30 &&
    report.control.target_mm===null && report.h_mm===0.1 && same(report.positive_amplitude_field,identity.parent) &&
    report.two_source_classification==='positive_on_full_tangent','Source field or constraint');
  const rules={};
  for(const [key,count] of [['G3',328],['G5_even',556]]) {
    const t=data[key], s=data[key+'s'], b=data[key+'b'].indexes.full_section, r=report.tangents[key];
    const g=t.generalized, f=report.source_at_accepted_field[key], p=r.physical;
    check(plan.source_files[key].sha256===r.tangent_sha256 && t.x_sha256===report.positive_amplitude_field.x_sha256 &&
      same(g,r.generalized) && t.complete && t.source_equilibrium_was_previously_verified && t.all_feasible_coordinates===3728 &&
      g.n===3728 && g.all_modes_assembled && g.negative===0 && g.near_zero===0 && g.lambda_min>g.sign_gate &&
      g.lowest_eigenpair_residual<g.lambda_min && t.lowest_specific_test.margin_resolved,'Measured fixed-phase inertia');
    check(s.all_modes && same(s.binding,t.completed_spectral_cache.binding) && s.binding.x_sha256===t.x_sha256 &&
      s.binding.H0_sha256===identity.natural_H_sha256 && s.binding.H_sha256===t.assembly.symmetric_H_sha256 &&
      s.binding.dimension===g.n && g.eigenvalues_sha256===s.eigenvalues_sha256 &&
      s.npz_sha256===t.completed_spectral_cache.npz_sha256 && b.completed===count && b.total===count &&
      t.assembly.source_blocks===count && t.source_blocks.full_section.index_sha256===b.sha256,'Spectrum and material blocks');
    check(f.C_mm===t.C_mm && f.C_mm>0 && p.C_positive && p.amplitude_is_free && p.whole_fixed_S_tangent===g.n &&
      f.projected_inf<=2e-5 && Math.abs(p.phase_constraint_reaction_N-f.S_constraint_reaction_N)<1e-10 &&
      Math.abs(p.implied_torque_Nm-f.torque_Nm)<1e-11,'Real phase and amplitude response');
    rules[key]={C_mm:t.C_mm,S_mm:t.S_mm,projected_gradient:f.projected_inf,amplitude_first_variation_N:p.amplitude_first_variation_N,
      S_reaction_N:f.S_constraint_reaction_N,torque_Nm:f.torque_Nm,full_inertia:{positive:g.n,negative:g.negative,near_zero:g.near_zero},
      lambda_min:g.lambda_min,lambda_max:g.lambda_max,lowest_residual:g.lowest_eigenpair_residual,
      H_sha256:s.binding.H_sha256,eigenvalues_sha256:s.eigenvalues_sha256,field_sha256:t.x_sha256,source_index:b};
  }
  return {h_mm:report.h_mm,angle_deg:report.degree,physical_coordinates:3735,fixed_phase_tangent:3728,
    accepted_field:identity.parent,by_rule:rules,fixed_phase_classification:report.two_source_classification,
    phase_released_stationary:false,scope:'Positive amplitude, fixed material phase, amplitude free. The measured phase reaction is nonzero if that phase constraint is removed.',sources:plan.source_files};
}
const base=dirname(dirname(fileURLToPath(import.meta.url)));
const plan=JSON.parse(readFileSync(join(base,'parameters/H010_actual_low30_joint_fixed_phase_full_inertia_4f20805d.json'),'utf8'));
const data=Object.fromEntries(Object.entries(plan.source_files).map(([key,s])=>{
  const path=join(base,s.path);
  const bytes=existsSync(path)?readFileSync(path):execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000});
  if(bytes.length!==s.bytes||createHash('sha256').update(bytes).digest('hex')!==s.sha256) throw Error(s.path);
  return [key,JSON.parse(bytes)];
}));
writeFileSync(join(base,'results/source_receipts/H010_actual_low30_joint_fixed_phase_full_inertia_4f20805d.json'),JSON.stringify(receive(plan,data),null,2)+'\n');
