import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {existsSync, readFileSync, writeFileSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {fileURLToPath} from 'node:url';

function receive(plan,data) {
  const {manifest,response,progress,projection,identity,peaks,previous,job_plan}=data;
  const check=(ok,why)=>{if(!ok) throw Error(why);};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const metrics=['total_J','membrane_J','bending_J','C_mm','S_mm','C_reaction_N','S_constraint_reaction_N',
    'torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  check(Number(manifest.run_id)===plan.run_id && manifest.case===plan.case && manifest.source_sha===plan.source_commit &&
    manifest.solver_step==='success' && manifest.job.args.includes(plan.source_files.job_plan.sha256) &&
    job_plan.h_mm===.4 && job_plan.phase_degree===0 && job_plan.fixed_amplitude_mm===response.target_C_mm,
    'Different physical source or controls');
  for (const spec of Object.values(plan.source_files)) {
    if (spec.path.includes('/output/')) {
      const output=manifest.outputs[spec.path.split('/output/')[1]];
      check(output.bytes===spec.bytes && output.sha256===spec.sha256,'Different member '+spec.path);
    }
  }
  const prior=previous.rows.find(r=>r.degree===0);
  check(previous.h_mm===.4 && prior.contract===job_plan.point_contract && prior.C_mm===response.target_C_mm &&
    prior.old_x===identity.old_x_sha256 && prior.old_x===peaks.old_x &&
    prior.joint_x===job_plan.x_sha256 && prior.joint_x===identity.measured_x_sha256 &&
    prior.joint_x===projection.actual_old_x && prior.joint_x===peaks.joined_x &&
    response.degree===peaks.degree && response.h_mm===peaks.h_mm && response.degree===0 && response.h_mm===.4 &&
    [progress,projection,identity,peaks].every(v=>v.contract===response.contract),
    'Different measured field or reference');
  const at=response.actual_field, stored=manifest.outputs[at.member];
  check(same(at,progress.field) && !progress.history.length && progress.source==='G3' &&
    stored.sha256===at.sha256 && stored.npy_raw_payload_sha256['x.npy']===at.x_sha256 &&
    stored.npy_raw_payload_sha256['g.npy']===at.g_sha256 && at.iteration===0 && response.correction_iterations===0 &&
    response.original_field_reused && response.full_3037_source_stationarity &&
    response.source_stationarity && response.source_stationarity_on_resolved_section &&
    response.measured_fixed_directions===3037 && response.physical_coefficients===3045 &&
    same(response.displacement_spaces,[3009,3045]),'Different accepted endpoint or rank');
  check(identity.original_C_mm===prior.C_mm && same(identity.source_rules.map(v=>v.order),[3,5]) &&
    same(identity.new_material_angles_deg,Array.from({length:36},(_,i)=>2.5+5*i)) &&
    projection.registered_native_midpoints===36 && projection.fixed_and_body.fixed_C_S.rank===36 &&
    projection.fixed_and_body.six_pose.rank===36 && same(projection.computed_cross_shape,[3009,36]) &&
    same(projection.reference_self_shape,[36,36]) && projection.G3_full_reference_action_relative<2e-8,
    'Different midpoint span or natural matrix');
  const stationarity={},space={},between={};
  function compare(stored,a,b) {
    const abs=Math.abs(b-a),rel=b!==0?abs/Math.abs(b):null,pass=rel===null?abs===0:rel<=.02;
    check(Number.isFinite(a) && Number.isFinite(b) && stored.first===a && stored.second===b &&
      stored.abs_difference===abs && stored.relative_to_second===rel && stored.zero_denominator===(b===0) &&
      stored.passes_2pct===pass, 'Different response comparison');
    return {first:a,second:b,absolute:abs,relative_to_second:rel,passes_2pct:pass};
  }
  for(const tag of ['G3','G5']) {
    const r=response.measured_sources[tag], inc=projection.actual_source[tag], ref=r.archive, work=manifest.outputs[inc.file];
    check(same(r.current_force_provenance,inc) && same(inc,peaks.source[tag]) && work.sha256===inc.sha256 &&
      work.npy_raw_payload_sha256['work.npy'] && inc.old_force_sha256===ref.joined_gradient_sha256 &&
      inc.blocks===ref.blocks && inc.blocks===(tag==='G3'?328:556) && job_plan.joint_members[ref.file]===ref.sha256 &&
      prior.residuals[tag].archive_sha256===ref.sha256 && ref.field_sha256===prior.joint_x &&
      r.prior_3001_inf===prior.residuals[tag].full_inf && r.qualified && r.stationarity_pass &&
      r.projected_inf<=r.stationarity_gate && r.stationarity_gate===2e-5 && r.constraint_pose_pass &&
      r.min_area_ratio>0 && r.registration_min_eigen_mm2>0 &&
      same(response.unresolved_direction_work_N_mm[tag],projection.unrepresented_work_by_physical_midpoint[tag]) &&
      response.unresolved_direction_work_N_mm[tag].length===36,'Different source, gradient or field qualification');
    const remainder=Math.max(...response.unresolved_direction_work_N_mm[tag].map(Math.abs));
    stationarity[tag]={full_inf:r.projected_inf,old_3001_inf:r.prior_3001_inf,
      added_36_inf:r.added_inf,stationarity_threshold:r.stationarity_gate,
      unrepresented_direction_max_absolute_work_N_mm:remainder,
      old_force_sha256:inc.old_force_sha256,increment:inc};
    space[tag]={};
    for(const key of metrics) {
      space[tag][key]=compare(response.held_and_midpoint_comparison[tag][key],prior.responses[key]['joint_'+tag],r[key]);
    }
    for(const face of ['exterior','interior']) {
      const key='quadrature_'+face+'_abs', location=peaks.locations[tag][face].stationary_3009;
      check(Math.abs(location.magnitude-r[key])<1e-12,'Different measured peak or material grid');
    }
  }
  for(const key of metrics) between[key]=compare(response.between_two_integrations[key],
    response.measured_sources.G3[key],response.measured_sources.G5[key]);
  const count=table=>Object.values(table).filter(x=>x.passes_2pct).length;
  return {h_mm:.4,angle_deg:0,C_mm:response.target_C_mm,physical_dimensions:[2985,3009,3045],fixed_directions:3037,
    prior_field:prior.joint_x,embedded_full_field:at,source_stationary:true,new_correction_steps:0,
    new_fixed_rank:projection.fixed_and_body.fixed_C_S.rank,natural_HVP_relative:projection.G3_full_reference_action_relative,
    stationarity,between_rules:between,between_rules_pass:count(between),adjacent_space:space,
    adjacent_space_pass:{G3:count(space.G3),G5:count(space.G5)},measured_peak_locations:peaks.locations,
    producer:{run_id:plan.run_id,job_id:plan.job_id,archive_id:plan.archive_id,
      archive_bytes:plan.archive_bytes,archive_sha256:plan.archive_sha256},sources:plan.source_files,
    scope:'H150, wall 0.4 mm, fixed amplitude at 0 degrees. The response and residual cover the 3037-dimensional fixed section. Deformed stability was not evaluated.'};
}
const base=dirname(dirname(fileURLToPath(import.meta.url)));
const plan=JSON.parse(readFileSync(join(base,'parameters/H040_half0_full_midpoint_stationarity_and_two_face_peaks_4f20805d.json'),'utf8'));
const data=Object.fromEntries(Object.entries(plan.source_files).map(([key,s])=>{
  const path=join(base,s.path);
  const bytes=existsSync(path)?readFileSync(path):execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000});
  if(bytes.length!==s.bytes||createHash('sha256').update(bytes).digest('hex')!==s.sha256) throw Error(s.path);
  return [key,JSON.parse(bytes)];
}));
writeFileSync(join(base,'results/source_receipts/H040_half0_full_midpoint_stationarity_and_two_face_peaks_4f20805d.json'),JSON.stringify(receive(plan,data),null,2)+'\n');
