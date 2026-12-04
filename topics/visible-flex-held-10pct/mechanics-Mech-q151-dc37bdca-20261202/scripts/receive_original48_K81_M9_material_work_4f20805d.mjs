import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';

function receive(config, read) {
  const run=read('run.json'), pair=read('output/measured_material_work_pair.json');
  const coordinates=read('output/material_coordinate_replay.json');
  function check(value, message) { if (!value) throw new Error(message); }
  check(Number(run.run_id)===config.run_id && run.source_sha===config.source_revision && run.solver_step==='success' &&
    pair.original_x_sha256===config.center && pair.source_directions===35 && pair.native_resolved_directions===24 &&
    coordinates.geometry.degrees.join('/')===config.angles.join('/') && pair.new_equilibria===0, 'Different completed material screen');
  const byRule={};
  for (const [rule,count] of [['G3',328],['G5',556]]) {
    const doc=read('output/'+rule+'_measured_material_work.json');
    check(doc.center_x_sha256===config.center && doc.block_receipt.completed===count &&
      run.outputs[doc.block_receipt.checkpoint].sha256===doc.block_receipt.sha256 &&
      doc.actual_work.map(p=>p.angle).join('/')===config.angles.join('/'), 'Changed source field or directions');
    const resolved=doc.actual_work.filter(p=>p.natural_normalized);
    const usable=resolved.filter(p=>p.engineering_stationarity_excluded);
    const ranked=[...usable].sort((a,b)=>Math.abs(b.direct_work)-Math.abs(a.direct_work));
    const finite=usable.filter(p=>p.same_section_energy_change_J).map(p=>({
      angle:p.angle,steps:p.finite_steps,delta_J:p.same_section_energy_change_J,
      centered_source_derivatives:p.centered_source_derivatives,
      minimum_area_ratio:Math.min(...p.min_area_ratios),
      largest_pose_error:Math.max(...p.finite_pose.map(q=>q.gauge_inf)),
      largest_control_error:Math.max(...p.finite_pose.map(q=>Math.max(Math.abs(q.actual_C_S_mm[0]-pair.C_mm),Math.abs(q.actual_C_S_mm[1])))),
      lower_energy_measured:p.sampled_energy_decrease}));
    byRule[rule]={original_coordinate_gradient_sha256:doc.gradient_sha256,retained_projected_l2:doc.stored_fixed_section_projected_l2,
      original_gradient_replay_inf:doc.old_gradient_replay_inf,source_blocks:count,source_membrane_J:doc.source_membrane_J,
      source_bending_J:doc.source_bending_J,angles_with_resolved_descent:usable.map(p=>p.angle),
      signed_first_variation_by_angle:usable.map(p=>[p.angle,p.direct_work,p.uncertainty]),
      minimum_absolute_resolved_first_variation:Math.abs(ranked.at(-1).direct_work),
      strongest_direction_deg:ranked[0].angle,strongest_signed_first_variation:ranked[0].direct_work,
      measured_finite_trials:finite};
  }
  const native=coordinates.measured_native_borders;
  check(pair.degree===30 && pair.retained_physical_dimension===4632 && native.completed===35 &&
    run.outputs[native.index_file].sha256===native.index_sha256 &&
    run.outputs[native.direct_prefix_file].sha256===native.direct_prefix_sha256 &&
    native.prior_overlap_used===true && native.old_K65_rows===3720 && native.new_K81_rows===912 &&
    native.physical_HVP_relative_with_shared_rows<2e-8, 'Unverified direct K81 reference border');
  check(byRule.G3.angles_with_resolved_descent.join('/')===pair.independently_rejected_both_sources.join('/') &&
    byRule.G5.angles_with_resolved_descent.join('/')===pair.independently_rejected_both_sources.join('/'),'Inconsistent two-rule summary');
  return {source:config,parent:pair.actual,degree:pair.degree,h_mm:pair.h_mm,C_mm:pair.C_mm,original_x_sha256:pair.original_x_sha256,
    old_displacement_coordinates:pair.retained_physical_dimension,tested_material_labels:35,naturally_resolved_labels:24,
    remaining_labels:config.angles.filter(a=>!pair.independently_rejected_both_sources.includes(a)),
    reference_h_mm:coordinates.native_reference_h_mm,registered_K81_reference_border:native,
    source_control_and_gauge_checked_on_finite_trials:true,by_rule:byRule,
    measured_conclusion:'The old F15 fold center has finite-step lower-energy admissible material displacements at fixed C and S.',
    new_critical_thickness_mm:null,new_side_brackets:null,new_equilibria:0,new_full_spectra:0};
}
const [project,registration,out]=process.argv.slice(2);
if(!project||!registration||!out) throw new Error('Usage: node receive.mjs <project-root> <registration> <output>');
const p=JSON.parse(readFileSync(resolve(project,registration),'utf8'));
const actual=receive(p,file=>{
  const raw=readFileSync(resolve(project,p.base,file)), manifest=p.signed[file];
  if(raw.length!==manifest.size || createHash('sha256').update(raw).digest('hex')!==manifest.sha256) throw new Error('Changed signed source '+file);
  return JSON.parse(raw.toString('utf8'));
});
writeFileSync(out,JSON.stringify(actual,null,2)+'\n');
