import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function collect(p,read){
  const verify=(ok,why)=>{if(!ok)throw Error(why)};
  const root=read('connected_root.json'),seed=read('connected_seed.json'),id=read('identity.json');
  const stopped=read('incomplete.json'), mat=read('material_registration.json');
  const cur=read(p.progress), index=read(p.first_variation_index);
  verify(root.contract===id.contract && root.role==='saddle' && root.h_mm===.00285 &&
    root.qualified_root===null && root.status==='tracing_from_common_middle' && stopped.status==='time_budget' &&
    mat.natural_h_mm===.034 && mat.added_physical_labels.length===24,'Different original finite branch');
  const base=seed.prior_h_C.G5;
  verify(base.x_sha256===seed.same_middle_field_for_both_branches && base.x_sha256===root.starting_x &&
    seed.actual_G5_full_tangent.replay.relaxed_radial_force_N<0,'Different common starting field');
  const chain=new Map([[base.state_sha256,base.x_sha256]]);
  const measured=root.measured_neighbor_steps.map(s=>{
    const a=s.local_continuation,m=s.measurement,g=m.by_rule.G3,f=m.by_rule.G5;
    verify(s.continuation_accepted && chain.get(a.parent_checkpoint)===a.parent_x &&
      a.literal_G3_parent.state_sha256===a.parent_checkpoint && a.literal_G5_parent.state_sha256===g.state_sha256 &&
      a.oriented_actual_increment>0 && a.correction_to_predictor_ratio<=1 &&
      [g,f].every(v=>v.fixed_section_positive && v.fixed_section_dimensions===3736 &&
         v.C_mm===m.C_mm && v.h_mm===root.h_mm) && g.source_blocks===328 && f.source_blocks===556,'Broken physical continuation');
    chain.set(f.state_sha256,f.x_sha256);
    return {C_mm:m.C_mm,force_interval_N:m.measured_force_interval_N,k_interval_N_per_mm:m.measured_slope_interval_N_per_mm,
      G3_state:g.state_sha256,G5_state:f.state_sha256,G5_x:f.x_sha256,G5_energy_J:f.source_observables.energy_J,
      G5_r_N:f.relaxed_force_N,G5_k_N_per_mm:f.k_N_per_mm,actual_parent:a.parent_checkpoint,
      correction_to_predictor_ratio:a.correction_to_predictor_ratio,oriented_increment:a.oriented_actual_increment};
  });
  const [low,high]=root.same_branch_opposite_sign_bracket_mm.map(C=>measured.find(z=>z.C_mm===C));
  const current=Object.values(cur.source_block_coverage);
  verify(low.force_interval_N[0]>0 && high.force_interval_N[1]<0 &&
    low.C_mm<cur.C_mm && cur.C_mm<high.C_mm && chain.get(cur.parent.state_sha256)===cur.parent.x_sha256 &&
    cur.profile_contract===root.contract && cur.order===3 && cur.h_mm===root.h_mm &&
    cur.latest_observation.x_sha256===cur.x_sha256 && current.length===1 &&
    current[0].index_sha256===p.files[p.first_variation_index] && current[0].contract_sha256===index.contract_sha256 &&
    index.total===index.completed && index.completed===current[0].completed_blocks &&
    index.phase.startsWith('fast_inner_eg_'),'Different in-progress fixed section');
  return {angle_deg:45,h_mm:root.h_mm,native_reference_h_mm:mat.natural_h_mm,
    old_coordinates:mat.retained,added_material_coordinates:mat.added_physical_labels.length,fixed_section_dimensions:3736,
    all_35_phase_labels_reproduced:mat.all_35_pass_on_native_and_independent_samples,
    producer:p.producer,manifest:p.manifest,original_request_sha256:id.request_sha256,
    common_middle:base,measured_positive_to_negative_bracket_mm:[low.C_mm,high.C_mm],four_connected_sections:measured,
    unfinished_G3:{C_mm:cur.C_mm,x:cur.x_sha256,state:cur.checkpoint_sha256,
      parent:cur.parent,projected_inf:cur.latest_observation.projected_inf,
      first_variation_completed_blocks:index.completed,first_variation_total_blocks:index.total,
      full_tangent_complete:false,G5_started:false},stationary_saddle:null,internal_barrier_J:null,critical_h_mm:null,
    scope:'The bounds are two-source force observations on four locally continued, fixed-amplitude fields. The fifth section stopped during its G3 correction.'};
}

const [base,request,target]=process.argv.slice(2);
const p=JSON.parse(fs.readFileSync(path.join(base,request)));
const d=collect(p,(name)=>{const raw=fs.readFileSync(path.join(base,p.folder,'output',name));
  if(createHash('sha256').update(raw).digest('hex')!==p.files[name])throw Error('Different registered field '+name);
  return JSON.parse(raw);});
fs.writeFileSync(target,JSON.stringify(d,null,2)+'\n');
