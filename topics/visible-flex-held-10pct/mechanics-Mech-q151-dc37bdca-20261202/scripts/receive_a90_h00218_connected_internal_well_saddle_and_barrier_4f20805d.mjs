import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function collect(p, read) {
  const check=(yes,why)=>{if(!yes)throw Error(why);};
  const result={angle_deg:p.angle_deg,h_mm:p.h_mm,source_commit:p.source_commit,roots:{}};
  const mat=read(p.material);
  result.material={K:65,M:9,original_material_rings:64,physical_coordinates:3744,fixed_section_coordinates:3736,
    reference_h_mm:mat.natural_h_mm,retained_count:mat.retained,added_physical_labels:mat.added_physical_labels,
    all35_target_phase_jets_reproduced:mat.all_35_pass_on_native_and_independent_samples,
    maximum_independent_35_label_error_by_jet:Array.from({length:6},(_,j)=>Math.max(...mat.independent_true_35_reconstruction_by_jet.map(row=>row[j])))};
  const ref=read(p.iso.path).filter(d=>d.alpha_deg===p.angle_deg);
  check(ref.length===1 && ref[0].Ub_Nmm>0 && p.iso.h_reference_mm===.6,'Missing reference bending energy');
  result.reference={path:p.iso.path,sha256:p.iso.sha256,reference_wall_mm:p.iso.h_reference_mm,
    actual_h_ratio:p.h_mm/p.iso.h_reference_mm,reference_Ub_J:ref[0].Ub_Nmm/1000,
    isometric_bending_J_at_this_wall:(ref[0].Ub_Nmm/1000)*(p.h_mm/p.iso.h_reference_mm)**3};
  for(const [role,src] of Object.entries(p.roles)){
    const d=read(src.point_file), id=read(src.identity_file), seed=read(src.seed_file), q=d.qualified_root;
    check(d.status==='solved_on_traced_finite_material_branch' && d.role===role && d.h_mm===p.h_mm &&
      id.contract===d.contract && seed.same_middle_field_for_both_branches===d.starting_x &&
      q.candidate_class===role && q.fixed_section_positive && q.radial_inertia_sign===(role==='minimum'?1:-1),
      'Wrong source root or tangent index');
    const known=new Map([[seed.prior_h_C.G5.state_sha256,d.starting_x]]);
    const links=[];
    for(const step of d.measured_neighbor_steps){
      if(!step.continuation_accepted)continue;
      const a=step.local_continuation, m=step.measurement, f=m.by_rule.G5, g=m.by_rule.G3;
      check(known.get(a.parent_checkpoint)===a.parent_x && a.literal_G3_parent.state_sha256===a.parent_checkpoint &&
        a.literal_G5_parent.state_sha256===g.state_sha256 && a.oriented_actual_increment>0 &&
        a.correction_to_predictor_ratio<=1 && g.fixed_section_positive && f.fixed_section_positive &&
        g.h_mm===p.h_mm && f.h_mm===p.h_mm,'Discontinuous actual branch');
      known.set(f.state_sha256,f.x_sha256);
      links.push({C_mm:m.C_mm,x:f.x_sha256,G5_state:f.state_sha256,parent_C_mm:a.parent_C_mm,parent_x:a.parent_x,
        parent_state:a.parent_checkpoint,G3_parent:a.literal_G3_parent.state_sha256,
        G5_parent:a.literal_G5_parent.state_sha256,correction_to_predictor_ratio:a.correction_to_predictor_ratio,
        oriented_actual_increment:a.oriented_actual_increment,force_interval_N:m.measured_force_interval_N,
        G5_r_N:f.relaxed_force_N,G5_k_N_per_mm:f.k_N_per_mm});
    }
    check(known.get(q.actual_G5_checkpoint)===q.measurement.by_rule.G5.x_sha256,'Unconnected final field');
    const levels={};
    for(const order of ['G3','G5']){
      const v=q.measurement.by_rule[order], pr=read(src.final_progress[order]), ob=pr.latest_observation;
      check(pr.x_sha256===v.x_sha256 && pr.checkpoint_sha256===v.state_sha256 && pr.status==='solved' &&
        pr.profile_contract===id.contract && pr.mode==='section' && pr.h_mm===p.h_mm && pr.C_mm===v.C_mm &&
        ob.k_N_per_mm===v.k_N_per_mm && ob.fixed_section_minimum_resolved && ob.energy_J===v.source_observables.energy_J &&
        v.source_blocks===(order==='G3'?328:556) && v.fixed_section_dimensions===3736,
        'Different terminal physical field');
      levels[order]={state:v.state,state_sha256:v.state_sha256,field:v.x_sha256,section_gradient_inf:v.section_g_inf,
        fixed_section_lambda_min:v.minimum_fixed_eigenvalue,raw_force_N:v.force_N,
        relaxed_force_N:v.relaxed_force_N,linear_force_uncertainty_N:v.linear_force_uncertainty_N,
        k_N_per_mm:v.k_N_per_mm,dr_dh_N_per_mm:ob.dr_dh_N_per_mm,source_blocks:v.source_blocks,
        observables:v.source_observables,full_tangent:pr.source_block_coverage.full_section};
    }
    result.roots[role]={source:src.producer,artifact_bytes:src.zip_bytes,source_json_sha256:p.inputs[src.point_file],
      common_starting_field:d.starting_x,common_starting_checkpoint:seed.prior_h_C.G5.state_sha256,
      middle_C_mm:d.starting_C_mm,C_mm:q.measurement.C_mm,source_levels:levels,
      same_branch_bracket_mm:d.same_branch_opposite_sign_bracket_mm,local_resolution:q.resolution,
      measured_force_interval_N:q.measurement.measured_force_interval_N,
      measured_relaxed_k_interval_N_per_mm:q.measurement.measured_slope_interval_N_per_mm,
      accepted_local_steps:links};
  }
  const {minimum,saddle}=result.roots;
  check(minimum.common_starting_checkpoint===saddle.common_starting_checkpoint &&
    minimum.common_starting_field===saddle.common_starting_field && saddle.C_mm<minimum.C_mm,'Different source branches');
  result.measured_C_separation_mm=minimum.C_mm-saddle.C_mm;
  result.barrier={};
  for(const k of ['G3','G5']){
    const a=saddle.source_levels[k],b=minimum.source_levels[k];
    const delta=a.observables.energy_J-b.observables.energy_J;
    const r=[saddle,minimum].map(t=>t.local_resolution.local_energy_correction_scales[k]);
    check(delta>0,'Stationary energy ordering changed');
    result.barrier[k]={saddle_minus_well_J:delta,membrane_difference_J:a.observables.membrane_J-b.observables.membrane_J,
      bending_difference_J:a.observables.bending_J-b.observables.bending_J,
      fraction_of_prescribed_isometric_bending:delta/result.reference.isometric_bending_J_at_this_wall,
      percent_of_prescribed_isometric_bending:100*delta/result.reference.isometric_bending_J_at_this_wall,
      summed_local_energy_correction_scales_J:r.reduce((t,z)=>t+z.radial_residual_J+z.fixed_face_residual_J,0)};
  }
  result.source_relative_difference=Math.abs(result.barrier.G3.saddle_minus_well_J/result.barrier.G5.saddle_minus_well_J-1);
  result.local_fold_h_mm=null;
  result.scope='Measured internal saddle-to-well difference on the continued finite material branch. The energy correction scales are local estimates. Adjacent displacement-space convergence, a critical thickness and a zero-thickness trend are separate measurements.';
  return result;
}

const [base,plan,out]=process.argv.slice(2);
const p=JSON.parse(fs.readFileSync(path.join(base,plan)));
const result=collect(p,n=>{const raw=fs.readFileSync(path.join(base,n));if(createHash('sha256').update(raw).digest('hex')!==p.inputs[n])throw Error('Changed original '+n);return JSON.parse(raw);});
fs.writeFileSync(out,JSON.stringify(result,null,2)+'\n');
