#!/usr/bin/env node
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';

function receive(p,request,results,embedding) {
  const roots=results.points, barrier=results.common_wall_barrier, h=results.actual_h_mm, points={};
  if(h!==request.target_h_mm||h!==request.old_h_mm||results.M!==7||results.target_K!==65||results.angle_deg!==90||
     embedding.structure.new_size!==2940||embedding.structure.new_cartesian_coordinates!==780||
     embedding.source.new_native_matrix_rows!==0||!embedding.independent_new_jets.passed||
     !barrier.real_pair_both_rules||embedding.source.matrix_sha256!==request.actual_M7_reference.matrix_sha256)
    throw Error('Different wall, natural metric or source conditions');
  for(const role of ['saddle','minimum']){
    points[role]={};
    for(const rule of ['G3','G5']){
      const state=roots[role][rule],o=state.observation;
      if(state.status!=='solved'||o.radial_type!==role||state.h_mm!==h||o.all_fixed_coefficients!==2932||
         !o.fixed_section_minimum_resolved||o.negative!==0||o.near_zero!==0||
         Math.sign(o.k_N_per_mm)!==(role==='saddle'?-1:1)||Math.sign(o.direct_schur_N_per_mm)!==Math.sign(o.k_N_per_mm))
        throw Error('Different actual root '+role+' '+rule);
      points[role][rule]={npz_sha256:state.npz_sha256,x_sha256:state.x_sha256,C_mm:state.C_mm,
        energy_J:o.energy_J,membrane_J:o.membrane_J,bending_J:o.bending_J,
        mid_abs:o.mid_abs,exterior_abs:o.exterior_abs,interior_abs:o.interior_abs,
        signed_radial_force_N:o.force_N,relaxed_radial_force_N:o.relaxed_radial_force_N,
        projected_inf:o.projected_inf,allowed_section_dimension:o.all_fixed_coefficients,
        fixed_section_lambda_min:o.fixed_section_lambda_min,k_N_per_mm:o.k_N_per_mm,direct_Schur_N_per_mm:o.direct_schur_N_per_mm};
    }
  }
  for(const rule of ['G3','G5']){
    const val=points.saddle[rule].energy_J-points.minimum[rule].energy_J;
    if(Math.abs(val-barrier[rule].saddle_minus_well_J)>1e-18||
       Math.abs(val/barrier.prescribed_bending_J-barrier[rule].ratio_to_prescribed)>1e-11)
      throw Error('Changed same-thickness barrier '+rule);
  }
  const adjacent=results.same_wall_M5_M7.G5;
  return {source:p,degree:90,K:65,M:7,h_mm:h,original_rings:results.native_grid,points,
    barrier_at_fixed_h:barrier,at_same_h_and_K_angular_displacement_comparison:adjacent,
    same_branch_normalized_barrier_slope_estimate_per_mm:-2*barrier.G5.membrane_difference_J/(h*barrier.prescribed_bending_J),
    measured_source_radial_rule_2pct:barrier.barrier_source_2pct,measured_angular_displacement_barrier_2pct:adjacent.saddle_minus_well_J.passes_2pct,
    source_128_to_256_stationarity_measured:results.source_128_to_256_stationarity_verified,
    thin_limit_established:false,new_natural_metric_rows:0,new_equilibria_by_reception:0};
}

const [base,planPath,out]=process.argv.slice(2);
if(!base||!planPath||!out)throw Error('Usage: node receive.mjs PROJECT PARAMETERS OUTPUT');
const plan=JSON.parse(readFileSync(planPath));
const read=s=>{const v=readFileSync(resolve(base,s.path));
  if(v.length!==s.bytes||createHash('sha256').update(v).digest('hex')!==s.sha256)throw Error('Source '+s.path);
  return JSON.parse(v);};
const b=readFileSync(resolve(base,plan.manifest.path));
const id=createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
if(b.length!==plan.manifest.bytes||id!==plan.manifest.git_blob_sha1)throw Error('Source manifest');
const mf=JSON.parse(b);
if(Number(mf.run_id)!==plan.run_id||mf.source_sha!==plan.source_commit||mf.solver_step!=='success'||
   mf.outputs['wall_results.json'].sha256!==plan.result.sha256||mf.outputs['common_wall_M7_embedding.json'].sha256!==plan.embedding.sha256)
  throw Error('Different producer');
writeFileSync(out,JSON.stringify(receive(plan,read(plan.producer_plan),read(plan.result),read(plan.embedding)),null,2)+'\n');
