import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
function receive(p,d) {
  const equal=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const check=(yes,msg)=>{if(!yes)throw Error(msg);};
  const raw=d.measured,coarse=d.pair.a60_affine,well=d.well.alpha60;
  check(d.run.solver_step==='success' && Number(d.run.run_id)===p.archive.run && d.run.source_sha===p.archive.head &&
    d.run.job.args.includes(p.sources.registration.sha256) && d.run.job.args.includes(p.sources.rank.sha256) &&
    d.registration.records.pair[1]===p.sources.pair.sha256 && d.registration.records.released_well[1]===p.sources.well.sha256,
    'Different branch, sources or eight-control rank registration');
  for(const k of ['measured','middle_G3','middle_G5','saddle_G3','saddle_G5']){
    const source=p.sources[k],entry=d.run.outputs[source.path.split('/').at(-1)];
    check(entry.bytes===source.bytes && entry.sha256===source.sha256,'Different actual readback '+k);
  }
  check(raw.angle_deg===coarse.degree && raw.angle_deg===60 && raw.h_mm===coarse.h_mm && raw.h_mm===well.h_mm &&
    raw.original_chord_coordinate===coarse.affine_chord_coordinate && raw.original_chord_coordinate===d.registration.chord &&
    raw.common_middle===coarse.common_middle_G5 && raw.physical_coefficients===3745 &&
    !raw.unrestricted_equilibrium_or_fold_certified && raw.field_motion_or_new_material_quadrature===0 &&
    equal(well.source_work,raw.fields.well_measured_direction),'Different connected affine fields');
  const fields={};
  for(const role of ['middle','saddle']){
    const sources={};
    for(const tag of ['G3','G5']){
      const x=d[role+'_'+tag],z=x.null_row_audit,expected=tag==='G3'?328:556,H=x.relaxed_H_C_and_chord;
      check(equal(x,raw.fields[role][tag]) && x.rule===tag && x.role===role && x.h_mm===raw.h_mm &&
        x.source_blocks===expected && x.physical_coordinates===3745 && x.affine_fixed_section_dimension===3736 &&
        x.chord_released_fixed_CS_dimension===3737 && x.control_row_singular_values.length===8 &&
        z.zero_column_eight_row_rank===z.zero_entries_in_retained_H_rows && z.unresolved_zero_column_combinations===0 &&
        x.original_radial_replay_at_source_precision && x.chord_stiffness_above_dense_roundoff===
          (Math.abs(H[1][1])>x.stiffness_numerical_scales[1][1]),'Different constrained material response');
      check(x.x===raw.fields[role].G5.x && x.C_mm===raw.fields[role].G5.C_mm && x.source_contract.length===64 &&
        x.H_sha256.length===64 && x.force_sha256.length===64 && x.old_coordinate_balance_inf.every(Number.isFinite) &&
        x.eight_control_balance_inf.every(Number.isFinite),'Different state or full-rank source owner');
      sources[tag]={state:x.state_sha256,x:x.x,C_mm:x.C_mm,source_blocks:x.source_blocks,force_sha256:x.force_sha256,
        H_sha256:x.H_sha256,eight_constraints_singular_values:x.control_row_singular_values,
        constrained_zero_H_rows:z.zero_row_indices,rank_on_these_rows:z.zero_column_eight_row_rank,
        KKT_original_equation_residual_inf:x.old_coordinate_balance_inf,eight_control_residual_inf:x.eight_control_balance_inf,
        raw_coordinate_work:x.raw_last_coordinate_work,raw_coordinate_stiffness:x.raw_last_coordinate_curvature,
        reduced_work_C_chord:x.relaxed_force_C_and_chord,reduced_H_C_chord:H,
        work_cancellation_scales:x.work_numerical_scales,H_cancellation_scales:x.stiffness_numerical_scales,
        reduced_chord_work_above_dense_arithmetic_scale:x.chord_work_above_dense_roundoff,
        reduced_chord_stiffness_above_dense_arithmetic_scale:x.chord_stiffness_above_dense_roundoff,
        original_affine_C_force_replay_difference:x.radial_force_replay_difference,
        original_affine_C_stiffness_replay_difference:x.radial_stiffness_replay_difference,
        both_amplitude_and_chord_relaxed:x.chord_with_amplitude_relaxed};
    }
    fields[role]=sources;
  }
  const direct={};
  for(const tag of ['G3','G5']){
    const z=well.source_work[tag];
    direct[tag]={x:z.true_field,area_RMS_position_mm:z.area_RMS_position,direct_chord_work:z.raw_work,
      direct_chord_stiffness:z.scalar_stiffness,original_split_source_response:z.reduced_responses};
  }
  return {degree:60,h_mm:raw.h_mm,physical_coordinates:3745,affine_fixed_CS:3736,algebraic_released_fixed_CS:3737,
    affine_chord_coordinate:raw.original_chord_coordinate,common_middle_G5:raw.common_middle,wall_by_role:fields,
    earlier_measured_well:direct,original_affine_pair_G5_barrier_J:coarse.by_rule.G5.delta_U_J,
    integrated_domain_chord_independence_established:well.integrated_domain_chord_independence_established,
    unrestricted_equilibrium_or_fold_certified:raw.unrestricted_equilibrium_or_fold_certified,
    scope:raw.scope,source_archive:p.archive,additional_equilibria:0,additional_integrations:0};
}
const base=process.argv[2]||'.';
const p=JSON.parse(fs.readFileSync(path.join(base,'parameters/a60_filtered_chord_response_at_actual_middle_well_and_saddle_4f20805d.json'),'utf8'));
const d=Object.fromEntries(Object.entries(p.sources).map(([k,s])=>{
  const file=path.join(base,s.path);
  const body=fs.existsSync(file)?fs.readFileSync(file):execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000});
  if(body.length!==s.bytes || createHash('sha256').update(body).digest('hex')!==s.sha256)throw Error('Changed '+s.path);
  return [k,JSON.parse(body)];
}));
process.stdout.write(JSON.stringify(receive(p,d),null,2)+'\n');
