#!/usr/bin/env node
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve} from 'node:path';
function receive(p, d) {
  const c=d.pair.centers.G3, o=c.observation, a=d.transfer.shared_native_reference, m=d.natural.matrices;
  if (d.stop.status!=='time_budget'||d.pair.both_center_equations_solved||d.pair.centers.G5||
      c.status!=='solved'||d.pair.contract!==d.origin.contract||d.origin.producer.x_sha256!==d.pair.original.x_sha256||
      c.x_sha256!==o.x_sha256||o.all_fixed_coefficients!==3712||o.physical_coefficients!==3720||
      !o.fixed_section_minimum_resolved||!o.directional_condition.fold_rank_resolved||o.negative!==0||o.near_zero!==0||
      o.projected_inf>1e-8||Math.abs(o.force_N)>1e-7||Math.abs(o.k_N_per_mm)>3e-6||
      d.prefix.completed!==433||d.prefix.total!==556||d.prefix.members.gradient[0].stop!==3720||
      a.retained_dimension!==2940||a.added_dimension!==780||a.accumulated_columns!==780||
      !a.retained_M7_block_reused||d.natural.audit.done!==464||d.natural.identity!==a.structural_identity||
      a.native_component_index!=='reference_matrices/'+d.natural.identity+'/index.json') throw Error('Different center, partial G5 or metric');
  const parents={};
  for (const [key,record] of Object.entries(m)) {
    if(record.dimension!==3720||record.upper_parts[0].first!==0||record.upper_parts.at(-1).last!==3720||
       record.upper_parts.some((q,i,r)=>q.first!==(i?r[i-1].last:0)||q.last<=q.first||q.last-q.first>32))
       throw Error('Incomplete signed natural matrix');
    parents[key]=record.matrix_sha256;
  }
  return {producer:p.producer,revision:p.revision,job:p.job,run_manifest_bytes_and_git_blob:p.run_manifest,inputs:p.files,
    near_full_local_equilibrium_and_saddle_fold:true,native_material_grid:d.pair.native_grid,
    degree:d.pair.angle_deg,trial_meridian_K:c.K,trial_angular_M:c.M,old_M7_h_mm:d.pair.original.h_mm,
    G3:{h_mm:c.h_mm,C_mm:c.C_mm,x_sha256:c.x_sha256,checkpoint_file:c.checkpoint_file,checkpoint_sha256:c.checkpoint_sha256,
      reaction_N:o.force_N,Schur_N_per_mm:o.k_N_per_mm,projected_fixed_inf:o.projected_inf,positive_fixed_directions:o.all_fixed_coefficients,
      lambda_min:o.fixed_section_lambda_min,nondegenerate_fold:o.directional_condition.fold_rank_resolved,
      membrane_J:o.membrane_J,bending_J:o.bending_J,total_J:o.energy_J},
    same_rule_M7_to_M9_h_relative_to_M9:Math.abs(d.pair.original.h_mm-c.h_mm)/Math.abs(c.h_mm),
    G5:{status:d.stop.status,phase:d.prefix.phase,completed_source_blocks:d.prefix.completed,total_source_blocks:d.prefix.total,
      remaining_source_blocks_in_current_phase:d.prefix.total-d.prefix.completed,complete_G5_center:false},
    native_reference:{identity:d.natural.identity,dimension:3720,physical_rows:464,component_sha256:parents,
      retained_M7_coordinates:2940,added_M9_coordinates:780,reference_h_mm:d.pair.reference_seed_h_mm,
      component_action_relative:a.component_action_relative},converged_M_axis:false,bracketed_sides_at_M9:false};
}
const [base,plan,output]=process.argv.slice(2);
const p=JSON.parse(readFileSync(plan));
const docs=Object.fromEntries(Object.entries(p.files).map(([k,s])=>{
  const raw=readFileSync(resolve(base,s.path));
  if(raw.length!==s.bytes||createHash('sha256').update(raw).digest('hex')!==s.sha256)throw Error(s.path);
  return [k,JSON.parse(raw)];
}));
writeFileSync(output,JSON.stringify(receive(p,docs),null,2)+'\n');
