import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';

const [base,parameters,output]=process.argv.slice(2);
if (!output) throw new Error('Usage: node receiver.mjs PROJECT PLAN OUTPUT');
const sha=b=>createHash('sha256').update(b).digest('hex');
const read=(file,hash)=>{
  const b=readFileSync(file);
  if(hash && sha(b)!==hash)throw new Error('Changed numerical document '+file);
  return JSON.parse(b);
};
const p=read(parameters);
const require=(ok,message)=>{if(!ok)throw new Error(message);};
const result={schema:'q151-measured-receipt-three-free-physical-jobs-v1',sources:p.sources,calculations_performed:0};
for(const [label,s] of Object.entries(p.sources)){
  const folder=join(base,'results','runs',String(s.run_id),'extension-1-'+s.case);
  const m=read(join(folder,'run.json'),s.manifest_sha256);
  require(m.case===s.case && Number(m.run_id)===s.run_id && m.source_sha===s.source_commit && m.solver_step==='success','Changed official producer');
  const docs={};
  for(const [name,h] of Object.entries(s.members)){
    require(m.outputs[name].sha256===h,'Official numerical receipt differs');
    docs[name]=read(join(folder,'output',name),h);
  }
  if(label==='M9center'){
    const d=docs['rule_pair.json'], select=['physical_coefficients','all_fixed_coefficients','projected_inf','force_N','k_N_per_mm',
     'fixed_section_lambda_min','negative','near_zero','source_blocks','membrane_J','bending_J','energy_J','mid_abs','exterior_abs','interior_abs'];
    require(d.native_grid[0]===64 && d.both_center_equations_solved && !d.source_side_brackets_verified,'Unexpected near-full branch state');
    const by_rule={};
    for(const [k,c] of Object.entries(d.centers)){
      require(c.K===65 && c.M===9 && c.status==='solved' && c.observation.fixed_section_minimum_resolved,'Centre identifiers differ');
      by_rule[k]={h_mm:c.h_mm,C_mm:c.C_mm,x_sha256:c.x_sha256,observation:Object.fromEntries(select.map(k=>[k,c.observation[k]]))};
    }
    result[label]={scope:'Original 64-ring, F15/M9, relaxed near-full branch centre at 90 degrees.',by_rule,
      neighbor_h_and_C:d.angular_M7_to_M9,source_h_and_C:d.source_rule_h_and_C,
      source_side_brackets_verified:d.source_side_brackets_verified,
      same_space_h010_relative_to_M9_center:(.010-by_rule.G5.h_mm)/by_rule.G5.h_mm,
      full_material_fold_or_barrier_determined:false};
  } else if(label==='common_thickness_material_work'){
    const d=docs['thin_wall_F5_material_screen.json'],c=docs['phase_chart.json'];
    require(d.h_mm===.005 && d.variational_release_of_C_measured_by_new_test===false &&
     !d.full_added_phase_span_stationarity_qualified && d.all_true_material_degrees.length===35,'Wrong screen');
    const by_rule={};
    for(const [level,item] of Object.entries(d.by_rule)){
      by_rule[level]={};
      for(const [role,row] of Object.entries(item.roles)){
        const a=row.largest_resolved_signed_test;
        require(row.rejects_original_x && row.individual_naturally_resolved===24 && a.rejects_engineering_stationarity,'Changed actual screening result');
        by_rule[level][role]={old_M7_x:row.old_x_sha256,source_energies_J:row.old_actual_energies_J,
          old_force_replay_abs:row.retained_force_replay,M9_fixed_residual_inf:row.T_g_fixed_M9_inf,material_test:a.direction,
          direct_normalized_work:a.virtual_work,adjoint_normalized_work:a.adjoint_work,
          uncertainty_estimate:a.observed_uncertainty,identified_descent:true};
      }
    }
    const unresolved=c.columns.filter(z=>!z.native_reference_resolved).map(z=>z.direction);
    result[label]={by_rule,registered_true_degrees:d.all_true_material_degrees,unresolved_individual_tests:unresolved,
      maximum_raw_true_snapshot_relative_jet_error:Math.max(...c.geometry.true_snapshot_replay_max_by_jet.flat()),
      native_natural_reference_h_mm:c.reference.native_reference_h_mm,
      both_fields_excluded_as_stationary_in_enlarged_space:true,new_equilibrium:false,new_barrier:false};
  } else if(label==='W1'){
    const d=docs['local_result.json'];
    require(d.complete && d.source_stationary_all_rules && d.added_physical_directions===957 &&
     d.whitening.discarded_directions===0 && d.physical_source_metric.reused_immutable_physical_W1,'Wrong physical W1 state');
    const select=['membrane_J','bending_J','total_J','C_mm','S_mm','torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','projected_inf','retained_K57_projected_inf'];
    const metrics={};
    for(const [k,v] of Object.entries(d.measurements)){
      metrics[k]=Object.fromEntries(Object.entries(v.observables).map(([k,z])=>[k,[z.coarse,z.fine,z.relative_to_abs_fine,z.passes_fine_2pct]]));
    }
    result[label]={h_mm:d.h_mm,control:d.control,source_parent:d.actual_parent,corrected_field:d.corrected_field,
       gauge_free_directions:d.whitening.gauged_dimension,all_source_stationary:d.source_stationary_all_rules,
       natural_whitening_error:d.whitening.complete_reference_gram_inf,natural_gauge_inf:d.whitening.whitened_gauge_maximum,
       discarded_directions:d.whitening.discarded_directions,source_HVP_max_relative:d.physical_source_metric.maximum_HVP_relative,
       recovered_original_blocks:d.physical_source_metric.blocks,natural_matrix_sha256:d.physical_source_metric.physical_matrix_sha256,
       combined_source_512:Object.fromEntries(select.map(k=>[k,d.G5_combined512[k]])),measurement_order:['coarse','fine','relative_to_abs_fine','passes_fine_2pct'],
       measurements:metrics,primary_quantities_adjacent_2pct:d.primary_quantities_adjacent_2pct,
       deformed_spectrum_evaluated:d.deformed_spectrum_evaluated};
  }
}
writeFileSync(output,JSON.stringify(result,null,2)+'\n');
