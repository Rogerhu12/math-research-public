import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';

function receive(reg,run,docs) {
  const t=docs['field/terminal.json'], p=docs['field/progress.json'], s=docs['field/spectrum.json'], v=s.spectrum;
  const a=t.final, comp=docs['fingertip_summary.json'], phase=docs['same_field.json'];
  const same=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  if (run.run_id!==reg.run || run.source_sha!==reg.head || run.case!==reg.case || run.script_sha256!==reg.producer ||
      t.stage!=='complete' || t.origin.theta_deg!==reg.angle_deg || t.full_allowed!==reg.allowed ||
      t.endpoint_sha256!==p.state_sha256 || run.outputs['field/'+t.endpoint].sha256!==p.state_sha256 ||
      !same(p.observed,a) || !same(s.owner,[a.x_sha256,a.d_sha256,a.operator_identity]) ||
      t.spectrum_sha256!==reg.members['field/spectrum.json'].sha256 || !a.proper_pose || a.projected_inf>2e-5 ||
      v.dimension!==reg.allowed || v.sorted_eigenvalues.length!==v.dimension ||
      v.sorted_eigenvalues.some((x,i,all)=>!Number.isFinite(x)||(i>0&&x<all[i-1])) ||
      !same(t.face.grid,[48,512])) throw Error('Inconsistent endpoint '+reg.case);
  const axes={};
  for(const key of ['g3t512','g5t256']){
    const q=t.source_axes[key];
    if (!q.stationary || q.actual.x_sha256!==a.x_sha256 || q.actual.d_sha256!==a.d_sha256 ||
        q.actual.operator_identity!==a.operator_identity) throw Error('Different independent rule field');
    axes[key]={stationary:q.stationary,projected_inf:q.actual.projected_inf};
  }
  const result={
    run:reg.run,case:reg.case,angle_deg:reg.angle_deg,allowed:reg.allowed,endpoint:p.file,
    endpoint_sha256:p.state_sha256,x:a.x_sha256,d:a.d_sha256,operator:a.operator_identity,
    material_energy_J:{membrane:a.membrane_J,bending:a.bending_J,shell:a.shell_J},
    contact_J:a.contact_J,springs_J:a.finger_J,potential_J:a.total_potential_J,opening_N:a.finger_N,
    travel_mm:a.finger_travel_mm,pressure_integrals_N:t.hand.fingers.map(q=>q.pressure_normal_force_N),
    fingertip_forces_world:t.per_finger_world_force?.actual || comp?.final_vectors,
    area_mm2:a.finger_area_mm2,penetration_mm:t.hand.fingers.map(q=>q.peak_overlap_mm),
    moments_Nm:{upper:a.upper_drive_torque_Nm,lower:a.lower_drive_torque_Nm,total:a.drive_torque_Nm},
    shape:t.hand.fit,face_grid:t.face.grid,face:t.face.envelope,face_peaks:t.face.coordinates,
    face_checks:{radial:t.face.radial.failed,angular:t.face.angular.failed},
    gradient_inf:a.projected_inf,independent_sources:axes,
    tangent:{classification:v.classification,original_tolerance:v.tolerance,
      first_eigenvalues:v.sorted_eigenvalues.slice(0,3),first_gap:v.sorted_eigenvalues[1]-v.sorted_eigenvalues[0],
      unsymmetrized_eigen_residual:v.lowest_unsymmetrized_eigen_residual,half_skew_norm:v.half_skew_norm,
      weakest_direction:v.weakest_original_full_gradient,active_nodes:v.contact_assembly.active_material_nodes,
      min_screened_gap_to_switch_mm:v.contact_assembly.min_abs_overlap_among_screened_candidates_mm,
      original_contact_HVP_checks:v.original_contact_gradient_validation.all_probed_HVPs_consistent,
      original_probe_sets_unchanged:v.original_contact_gradient_validation.all_probed_active_sets_unchanged}
  };
  if (phase) {
    const q=docs['phase_work_summary.json'],k=docs['krylov_exit.json'];
    if(q.terminal_sha256!==reg.members['field/terminal.json'].sha256 || !same(q.final,a) ||
       Math.max(...phase.new_allowed_work.map(Math.abs))!==q.added_work_inf) throw Error('Different phase parent');
    const o=phase.original;
    result.retained_F15={x:o.x_sha256,d:o.d_sha256,rule:o.source_rule,allowed:phase.origin.declared_spectrum.dimension,
      potential_J:o.total_potential_J,opening_N:o.finger_N,total_torque_Nm:o.drive_torque_Nm,
      amplitude_ratio:o.amplitude_ratio,new_work_Nmm:phase.new_allowed_work};
    result.search={krylov_exit_residual:k.actual.projected_inf,current_tangent_needed:k.original_current_G5_tangent_needed};
  } else {
    if(comp.stage!=='complete'||comp.terminal_sha256!==reg.members['field/terminal.json'].sha256||
       !same(comp.final,a)||comp.initial_shell_traversals!==0) throw Error('Different fingertip parent');
    result.pad_axis={parent:comp.parent.receipt_sha256,old_rule:comp.original_pad,new_rule:comp.target_pad,
      parent_spectrum:comp.former_spectrum,old_to_new:comp.old_to_new,same_face_grid:comp.matched_face,
      twice_penalty_at_the_same_field:comp.twice_penalty_same_field,
      target_weights:comp.new_contract.new_reference_weight_hashes,centers:comp.new_contract.centers};
  }
  return result;
}

function read(path, expected) {
  const b=readFileSync(path);
  if(b.length!==expected.bytes || createHash('sha256').update(b).digest('hex')!==expected.sha256) throw Error('Changed source '+path);
  return JSON.parse(b);
}
const [taskRoot,registration,output]=process.argv.slice(2);
const records=[];
for(const item of JSON.parse(readFileSync(registration))){
  const folder=join(taskRoot,item.directory), run=read(join(folder,'run.json'),item.manifest), docs={};
  for(const [name,expected] of Object.entries(item.members)){
    if(run.outputs[name].sha256!==expected.sha256||run.outputs[name].bytes!==expected.bytes)throw Error('Different registered member '+name);
    docs[name]=read(join(folder,'output',name),expected);
  }
  records.push(receive(item,run,docs));
}
writeFileSync(output,JSON.stringify(records,null,2)+'\n');
