import fs from 'node:fs';
import {createHash} from 'node:crypto';
import path from 'node:path';
function collect(p,read){
 const m=read('run.json'),w=read('output/exact_field_material_work.json'),old=read('output/exact_field_source.json'),c=read('output/registered_chord_field.json'),e=read('output/selection_execution.json');
 const check=(ok,msg)=>{if(!ok)throw Error(msg)};
 check(Number(m.run_id)===p.run&&m.source_sha===p.source_commit&&m.solver_step==='success','Different source run');
 for(const [n,h] of Object.entries(p.inputs))if(n.startsWith('output/'))check(m.outputs[n.slice(7)].sha256===h,n);
 const a=w.levels.G3,b=w.levels.G5,v=a.selected_trial,t=b.same_physical_trial,ref=w.physical_reference;
 check(e.physical_contract===old.contract&&w.contract===old.contract&&w.source.producer===c.parent.producer&&ref.exact_chord_is_final_coordinate,'Different field or material reference');
 check(a.source.completed===328&&a.source.restored===328&&b.source.completed===556&&e.original_G3_complete_blocks===328,'Incomplete source rules');
 for(const level of [a,b])check(m.outputs[level.source.member].sha256===level.source.sha256&&level.common_24_fixed_section_work.length===24&&level.retained_single_chord_projected_inf<2e-5,'Different actual section');
 const trial=m.outputs['trial.npz'];
 check(t.common_index===v.common_index&&v.sha256===trial.sha256&&t.physical_sha256===trial.npy_raw_payload_sha256['direction.npy']&&t.G3_work===v.work,'Different selected direction');
 check(t.shared_signed_work_resolves_engineering_gate&&Math.min(-t.G3_work,-t.G5_direct_work)-t.measured_error_allowance>2e-5&&t.measured_feasible_step_decreased&&t.delta_energy_J.some(v=>v<0)&&Math.min(...t.trial_minimum_area)>0,'Measured direction or admissibility unresolved');
 const levels={};for(const [name,level] of Object.entries(w.levels))levels[name]={source_npz_sha256:level.source.sha256,source_gradient_sha256:level.gradient_sha256,source_blocks:level.source.completed,restored_source_blocks:level.source.restored,energy_J:level.actual_total_J,components_J:level.actual_energy_J,common_section_inf:level.common_section_inf,common_section_l2:level.common_section_l2,retained_single_chord_projected_inf:level.retained_single_chord_projected_inf,archived_gradient_replay_max_abs:level.archived_gradient_replay_max_abs,minimum_area_ratio:level.area_ratio};
 return {source:p,original_single_chord_state:c.state,field_producer:w.source,control:w.control,physical_scope:{retained:ref.retained,tested_common_section:ref.tested_common_section,old_single_chord_section:ref.retained_single_chord_section,added_material_labels_deg:ref.added_physical_labels,old_seed_labels_deg:ref.old_seed_labels,all_35_pass_on_native_and_independent_samples:ref.all_35_pass_on_native_and_independent_samples,complete_3745_rank_or_spectrum_evaluated:w.complete_3745_rank_or_spectrum_evaluated},sources:levels,trial:{original_npz_sha256:trial.sha256,raw_direction_sha256:t.physical_sha256,index:t.common_index,natural_norm_squared:v.unit_energy,control_error_mm:v.controls,gauge_error:v.gauge,work_G3:t.G3_work,work_G5_direct:t.G5_direct_work,work_G5_adjoint:t.G5_adjoint_work,error_scale:t.measured_error_allowance,stationarity_limit:2e-5,multiple_of_limit:Math.min(-t.G3_work,-t.G5_direct_work)/2e-5,centered_difference:t.finite_difference,measured_steps:t.steps.map((s,i)=>({step:s,delta_energy_J:t.delta_energy_J[i],minimum_area_ratio:t.trial_minimum_area[i]}))},settled_finding:'The existing field has a feasible descent direction at the measured angle, thickness and amplitudes in the enlarged material space.',new_equilibrium_solved:w.new_equilibrium_solved,new_critical_thickness_measured:w.new_critical_thickness_measured};
}
const [configPath, outputPath] = process.argv.slice(2);
const config = JSON.parse(fs.readFileSync(configPath, 'utf8'));
const target = collect(config, name => {
  const data = fs.readFileSync(path.join(config.root, name));
  if (createHash('sha256').update(data).digest('hex') !== config.inputs[name]) throw Error('Changed input ' + name);
  return JSON.parse(data);
});
fs.writeFileSync(outputPath, JSON.stringify(target, null, 2) + '\n');
