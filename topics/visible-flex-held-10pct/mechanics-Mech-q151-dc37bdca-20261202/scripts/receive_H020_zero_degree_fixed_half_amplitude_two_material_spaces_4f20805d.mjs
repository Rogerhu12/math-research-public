import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';

function receive(p,d) {
  function check(ok,message) { if (!ok) throw Error(message); }
  const m=d.manifest, r=d.field, s=d.projection, base=d.old_field.new_fields['H150_h020-a0-i12'];
  const reg=d.old_registration, work=d.measured_work, f=d.identity;
  const rules=['G3','G5'];
  const quantities=['total_J','membrane_J','bending_J','C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm',
    'quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  check(m.case===p.archive.case && Number(m.run_id)===p.archive.run_id && m.source_sha===p.archive.source_commit &&
    m.solver_step==='success' && m.job.args.includes(p.sources.plan.sha256),'Wrong physical execution');
  for (const key of ['field','projection','identity']) {
    const src=p.sources[key], entry=m.outputs[src.path.split('/').pop()];
    check(entry.bytes===src.bytes && entry.sha256===src.sha256,'Different producer member '+key);
  }
  check(d.plan.original_measurement_plan[1]===p.sources.old_registration.sha256 &&
    reg.accepted_readback[1]===p.sources.old_field.sha256 && d.plan.measured_work[1]===p.sources.measured_work.sha256 &&
    r.contract===s.contract && r.contract===f.contract && d.old_field.all_five_stationary && base.source_stationarity &&
    work.degree===base.target.degree && work.degree===0 && work.h_mm===.2 &&
    r.fixed_C_mm===work.fixed_C_mm && r.fixed_C_mm===base.target.target_mm &&
    r.original_x_sha256===base.field.x_sha256 && r.original_x_sha256===work.x_sha256 &&
    r.original_x_sha256===f.original_field && r.original_x_sha256===s.old_physical_x_sha256 &&
    r.measured_field.x_sha256===s.x_sha256 && r.measured_field.sha256===m.outputs[r.measured_field.member].sha256 &&
    f.old_source===work.contract && work.old_joint_matrix_sha256===reg.accepted_joint_matrix_sha256 &&
    work.old_joint_matrix_sha256===f.old_matrix.old_matrix_sha256,'Unrelated field, target or source');
  const natural=r.old_and_new_natural_chart.fixed_C_S;
  const gate=work.original_stationarity_gate;
  check(r.old_field_reused && r.correction_iterations===0 && r.source_stationarity && r.all_old_square_entries_reused &&
    work.fixed_original_dimension===3001 && f.source_dimensions.join(',')==='3009,36' &&
    r.registered_native_and_source_midpoints===36 && natural.rank===natural.requested && natural.rank===36 &&
    s.natural_cross_relative_source_action===r.natural_block_action_relative &&
    natural.natural_schur_eigenvalues.length===36 && Math.min(...natural.natural_schur_eigenvalues)>natural.numerical_resolution &&
    r.geometric_reconstruction.transformation_sha256===work.measured_native_chart.transformation_sha256,
    'Incomplete physical material complement or source');
  function checkedMeasurement(first,second,rec) {
    const delta=Math.abs(first-second), relative=second===0?null:delta/Math.abs(second);
    check(Number.isFinite(first) && Number.isFinite(second) && rec.first===first && rec.second===second &&
      rec.abs_difference===delta && rec.relative_to_second===relative && rec.zero_denominator===(second===0) &&
      rec.passes_2pct===(relative===null?null:relative<=.02),'Changed observable or denominator');
    return rec;
  }
  function tally(table) {
    const failed=Object.keys(table).filter(key=>table[key].passes_2pct===false);
    return {passing:Object.values(table).filter(v=>v.passes_2pct===true).length,compared:Object.keys(table).length,
      failed,quantities:table};
  }
  const adjacent={},byRule={};
  for (const tag of rules) {
    const original=base.source[tag], current=r.rule_sources[tag], same=s.original_3001_and_all_resolved_source[tag];
    const order=tag==='G3'?3:5, which=tag==='G3'?'first':'second';
    check(original.archive.blocks===(order===3?328:556) && original.archive.field_sha256===r.original_x_sha256 &&
      current.actual_gradient_source.old_gradient_sha256===original.archive.joined_gradient_sha256 &&
      current.actual_gradient_source.actual_36_work_file===d.plan.members[tag+'_new_work.npz'] && current.qualified &&
      current.projected_inf===same.projected_inf && current.projected_inf<=gate && current.pose_error<=1e-8 &&
      current.constraint_error_mm<=1e-8 && current.min_area_ratio>0,'Different stationarity, controls or gradient '+tag);
    const table={};
    for(const key of quantities) table[key]=checkedMeasurement(base.source_comparison[key][which],current[key],r.old_to_new[tag][key]);
    adjacent[tag]=tally(table);
    byRule[tag]={old_force_sha256:original.archive.joined_gradient_sha256,source_blocks:original.archive.blocks,
      added_virtual_work_sha256:current.actual_gradient_source.actual_36_work_file,projected_inf:current.projected_inf,
      projected_l2:current.projected_l2,retained_3001_inf:current.prior_3001_inf,added_36_inf:current.added_inf,
      equality_error_mm:current.constraint_error_mm,pose_error:current.pose_error,min_area_ratio:current.min_area_ratio};
  }
  const between={};
  for(const key of quantities) between[key]=checkedMeasurement(r.rule_sources.G3[key],r.rule_sources.G5[key],r.between_rules[key]);
  return {configuration:{size:'H150',thickness_mm:work.h_mm,angle_deg:work.degree,fixed_C_mm:r.fixed_C_mm,fixed_S_mm:0},
    dimensions:{original_physical:3009,enlarged_physical:3045,original_fixed:3001,enlarged_fixed:3037},
    original_field_sha256:r.original_x_sha256,enlarged_field:r.measured_field,material_geometry_transform:r.geometric_reconstruction.transformation_sha256,
    re_equilibration_steps:r.correction_iterations,original_stationarity_gate:gate,by_rule:byRule,physical_source:p.archive,
    natural_reference:{old_square_sha256:work.old_joint_matrix_sha256,added_coordinates:natural.rank,
      minimum_schur_eigenvalue:Math.min(...natural.natural_schur_eigenvalues),maximum_schur_eigenvalue:Math.max(...natural.natural_schur_eigenvalues),
      numerical_resolution:natural.numerical_resolution,complete_action_error:r.natural_block_action_relative,archived_frame_sha256:m.outputs[r.block_archive].sha256},
    response_comparisons:{adjacent_material_spaces:adjacent,source_integrations:tally(between)},
    scope:'This comparison holds H150 at 0.2 mm, zero phase and fixed half amplitude. Both material spaces preserve the same physical field. The signed S control is included at its measured near-zero values and its absolute difference is retained. Other control points, other refinements and stability require their own measurements.',
    deformed_spectrum_assessed:r.new_deformed_spectrum,new_physical_evaluations_in_receipt:0};
}

const base = process.argv[2] || '.';
const p = JSON.parse(fs.readFileSync(path.join(base,'parameters/H020_zero_degree_fixed_half_amplitude_two_material_spaces_4f20805d.json'),'utf8'));
const d = Object.fromEntries(Object.entries(p.sources).map(([key,source])=>{
  const file = path.join(base,source.path);
  const raw = fs.existsSync(file) ? fs.readFileSync(file) :
    execFileSync('git',['-C',base,'show',source.ref+':./'+source.path],{maxBuffer:100000});
  if (raw.length !== source.bytes || createHash('sha256').update(raw).digest('hex') !== source.sha256) throw Error('Changed '+source.path);
  return [key,JSON.parse(raw)];
}));
process.stdout.write(JSON.stringify(receive(p,d),null,2)+'\n');
