import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
function receive(p,d) {
  const guard=(ok,message)=>{if (!ok) throw Error(message);};
  const src=d.measured, old=d.M9.roots.minimum, root=src.measured_M11_root, ob=root.measurement;
  const outputs=d.run.outputs, raw=outputs[p.sources.measured.path.split('/').at(-1)];
  guard(d.run.solver_step==='success' && +d.run.run_id===p.readback.run && d.run.source_sha===p.readback.source_commit &&
    raw.sha256===p.sources.measured.sha256 && raw.bytes===p.sources.measured.bytes &&
    d.run.job.args.includes(p.sources.registration.sha256) && d.registration.archive_sha256===src.archive_sha256 &&
    d.registration.archive_id===src.archive_id && d.registration.archive_bytes===src.archive_bytes &&
    d.registration.run_id===src.run_id && d.registration.job_id===src.job_id && src.original_M9_pair[1]===p.sources.M9.sha256,
    'Different root archive or readback');
  guard(src.status==='measured_connected_root' && src.role==='minimum' && src.h_mm===.00218 && d.M9.h_mm===src.h_mm &&
    d.M9.angle_deg===90 && root.C_mm===ob.C_mm && src.physical_dimension===4524 && src.fixed_C_S_dimension===4516 &&
    src.critical_thickness===null && ob.measured_slope_sign===1 && ob.measured_force_interval_N[0]<=0 &&
    ob.measured_force_interval_N[1]>=0 && ob.measured_slope_interval_N_per_mm[0]>0, 'Different branch or unresolved root');
  let parent=src.original_shared_middle;
  const steps=[];
  for(const step of src.steps){
    guard(step.accepted && step.parent===parent && step.correction_ratio<=1 && step.oriented_increment>0,'Unconnected measured field');
    const [lower,fine]=step.source_states;
    for(const [level,cols,n,parentState] of [[lower,3,328,parent],[fine,5,556,lower.state]]){
      const point=Object.values(src.states).filter(r=>r.checkpoint_sha256===level.state);
      const tangent=Object.values(src.source_cursors).filter(r=>r.sha256===level.index);
      guard(point.length===1 && tangent.length===1 && point[0].order===cols && point[0].h_mm===src.h_mm &&
        point[0].C_mm===step.C_mm && point[0].parent.state_sha256===parentState && point[0].x_sha256===level.x &&
        tangent[0].phase==='full_section' && tangent[0].done===n && tangent[0].total===n, 'Different source, parent or full tangent');
    }
    parent=fine.state;
    steps.push({C_mm:step.C_mm,actual_parent:step.parent,source_states:step.source_states,
                force_interval_N:step.force_interval_N,slope_interval_N_per_mm:step.slope_interval_N_per_mm});
  }
  guard(parent===root.state && steps.at(-1).C_mm===root.C_mm && ob.by_rule.G3.x_sha256===ob.by_rule.G5.x_sha256,
        'Different final physical field');
  const output={},comparisons={};
  for(const [k,n] of [['G3',328],['G5',556]]){
    const f=ob.by_rule[k], m=old.source_levels[k];
    guard(f.fixed_section_positive && f.minimum_fixed_eigenvalue>0 && f.fixed_section_dimensions===4516 &&
          f.k_N_per_mm>0 && f.source_blocks===n && m.k_N_per_mm>0 && m.source_blocks===n,'Different stationary type');
    output[k]={state:f.state_sha256,x:f.x_sha256,projected_inf:f.section_g_inf,fixed_section_lambda_min:f.minimum_fixed_eigenvalue,
      source_blocks:n,raw_force_N:f.force_N,relaxed_force_N:f.relaxed_force_N,force_uncertainty_N:f.linear_force_uncertainty_N,
      relaxed_k_N_per_mm:f.k_N_per_mm,observables:f.source_observables};
    const pair={};
    for(const quantity of ['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs','C_mm','k_N_per_mm']){
      const a=quantity==='C_mm'?old.C_mm:quantity==='k_N_per_mm'?m.k_N_per_mm:m.observables[quantity];
      const b=quantity==='C_mm'?root.C_mm:quantity==='k_N_per_mm'?f.k_N_per_mm:f.source_observables[quantity];
      const delta=Math.abs(a-b), rel=b===0?null:Math.abs((a-b)/b);
      const pass=b===0?null:delta<=.02*Math.abs(b);
      const s=src.M9_M11_root_comparison[k][quantity];
      guard(s.M9===a && s.M11===b && s.absolute===delta && s.relative_to_M11===rel && s.passes_2pct===pass,'Different adjacent responses');
      pair[quantity]={M9:a,M11:b,absolute:delta,relative_to_M11:rel,passes_2pct:pass};
    }
    comparisons[k]=pair;
  }
  for(const [key,test] of Object.entries(ob.physical_response)){
    const a=output.G3.observables[key], b=output.G5.observables[key], delta=Math.abs(a-b);
    guard(test.G3===a && test.G5===b && test.absolute_difference===delta && test.relative_to_G5===delta/Math.abs(b) &&
          test.passes_2pct===(delta<=.02*Math.abs(b)), 'Different source-rule comparison');
  }
  return {degree:90,h_mm:src.h_mm,role:'high_amplitude_local_minimum',physical_coordinates:4524,allowed_fixed_C_S:4516,
    original_common_middle:src.original_shared_middle,measured_steps:steps,C_mm:root.C_mm,stationary_point:output,
    radial_force_interval_N:ob.measured_force_interval_N,radial_stiffness_interval_N_per_mm:ob.measured_slope_interval_N_per_mm,
    original_sign_bracket_mm:root.sign_bracket_mm,local_resolution:root.accuracy,source_rule_responses:ob.physical_response,
    adjacent_M9_M11_roots:comparisons,source_archive:{run:src.run_id,job:src.job_id,archive_id:src.archive_id,
      bytes:src.archive_bytes,sha256:src.archive_sha256,source_commit:src.source_commit,branch_sha256:src.branch_file_sha256},
    readback:p.readback,critical_thickness_mm:null,
    scope:'The same-branch high-amplitude minimum in each finite space is compared at fixed positive thickness. The saddle energy and the coupled critical thickness require their own measured states.'};
}
const base=process.argv[2]||'.';
const p=JSON.parse(fs.readFileSync(path.join(base,'parameters/a90_M11_measured_high_amplitude_minimum_and_M9_comparison_4f20805d.json'),'utf8'));
const d=Object.fromEntries(Object.entries(p.sources).map(([key,s])=>{
  const raw=fs.readFileSync(path.join(base,s.path));
  if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256) throw Error('Changed '+s.path);
  return [key,JSON.parse(raw)];
}));
process.stdout.write(JSON.stringify(receive(p,d),null,2)+'\n');
