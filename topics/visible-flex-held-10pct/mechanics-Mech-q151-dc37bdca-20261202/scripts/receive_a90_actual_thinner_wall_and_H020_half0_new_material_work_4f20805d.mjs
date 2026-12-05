import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
function receive(p,d) {
  const req=(v,s)=>{if(!v)throw Error(s);};
  const check=(row,run,plan)=>{
    const name=p.sources[row].path.split('/').at(-1),m=d[run],out=m.outputs[name];
    req(m.solver_step==='success' && out.bytes===p.sources[row].bytes && out.sha256===p.sources[row].sha256 &&
      m.job.args.includes(p.sources[plan].sha256),'Different measured run or plan');
  };
  check('thin_report','thin_run','thin_plan');check('half_report','half_run','half_plan');
  const t=d.thin_report,old=d.thin_plan,thin=t.controls,mid=t.local_sections.at(-1),lo=t.flanks.lower_C;
  req(['archive_id','archive_bytes','archive_sha256','source_commit','job_id','run_id'].every(k=>t.producer[k]===old[k]) &&
      thin.ratio===.99 && thin.h_mm===.99*t.original_center.h_mm && t.original_center.h_mm>0 &&
      t.measured_minimum.C_mm===mid.C_mm && mid.measured_force_interval_N[1]<0 && lo.measured_force_interval_N[0]>0 &&
      lo.measured_slope_interval_N_per_mm[1]<0 && lo.C_mm<mid.C_mm && !t.flanks.upper_C,'Different thinner wall or measured signs');
  function state(v,tag){
    const s=v.by_rule[tag],r=s.state.split('/states/')[0],g=t.latest_physical_states[r+'/progress.json'],b=t.latest_physical_states[r+'/states/blocks/full_section/index.json'];
    req(b.completed===b.total && b.total===(tag==='G3'?328:556) && s.source_index_sha256===b.sha256 &&
        g.status==='solved' && g.checkpoint_sha256===s.state_sha256 && g.x_sha256===s.x_sha256 && s.fixed_section_positive,'Different solved tangent');
    return {x:s.x_sha256,state:s.state_sha256,source_index:b.sha256,r_N:s.force_N,
      relaxed_r_N:s.relaxed_force_N,k_N_per_mm:s.k_N_per_mm,source_force_uncertainty_N:s.linear_force_uncertainty_N};
  }
  function section(v){return {C_mm:v.C_mm,reaction_interval_N:v.measured_force_interval_N,
    k_interval_N_per_mm:v.measured_slope_interval_N_per_mm,source:{G3:state(v,'G3'),G5:state(v,'G5')}};}
  const starts={};
  for(const tag of ['G3','G5']){
    const stem='points/section-021/'+tag+'/';
    const k=t.latest_physical_states[stem+'progress.json'],v=t.latest_physical_states[stem+'states/blocks/full_section/index.json'];
    req(k.C_mm>mid.C_mm && v.total===(tag==='G3'?328:556) && v.completed===(tag==='G3'?328:93),'Different upper source');
    starts[tag]={C_mm:k.C_mm,x:k.x_sha256,parent:k.parent.state_sha256,state:k.checkpoint_sha256,status:k.status,
      index:v.sha256,completed:v.completed,total:v.total};
  }
  req(starts.G3.x===starts.G5.x && starts.G3.parent===mid.by_rule.G5.state_sha256 && starts.G5.parent===starts.G3.state,'Disconnected upper wing');
  const h=d.half_report, hp=d.half_plan, history=d.history.new_fields['H150_h020-a0-i12'];
  req(h.x_sha256===hp.x_sha256 && h.x_sha256===history.field.x_sha256 && h.h_mm===.2 && h.degree===0 &&
      h.fixed_original_dimension===3001 && h.numerical_rank===36 && h.full_expanded_stationarity_assessed===false &&
      h.old_joint_matrix_sha256===hp.accepted_joint_matrix_sha256,'Different half-amplitude field or natural chart');
  const work={};
  for(const tag of ['G3','G5']){
    const v=h.source_results[tag],a=history.source[tag],n=tag==='G3'?328:556;
    req(v.source.cursor===n && v.source.expected===n && v.source.old_gradient_sha256===a.archive.joined_gradient_sha256 &&
      h.fixed_C_mm===history.target.target_mm && d.half_run.outputs[v.source.member].sha256===v.source.sha256 &&
      v.normalized_subset_work.length===36 && v.feasible_current_work.length===36,'Different source force or phase directions');
    work[tag]={original_projected_inf:a.projections.projected_inf,original_gradient:v.source.old_gradient_sha256,
      midpoint_source:v.source.sha256,work_in_same_unit_direction:h.same_direction_current_work[tag],
      normalized_subset_inf:Math.max(...v.normalized_subset_work.map(Math.abs)),
      normalized_subset_l2:Math.hypot(...v.normalized_subset_work)};
  }
  return {thin_wall_90:{source:t.producer,original_fold:t.original_center,relative_wall:.99,h_mm:thin.h_mm,
    physical_and_fixed:[thin.physical_columns,thin.fixed_C_and_S_directions],minimum:section(mid),
    quadratic_model_offsets:t.measured_minimum.linear_position_and_quadratic_force_offsets,
    connected_low_amplitude_flank:section(lo),unfinished_high_amplitude_flank:starts,
    remaining_high_G5_blocks:starts.G5.total-starts.G5.completed,two_positive_flanks_measured:false,
    displacement_space_qualified:t.displacement_space_qualified},fixed_half_field_H150:{h_mm:h.h_mm,degree:h.degree,
    target_C_mm:h.fixed_C_mm,field:h.x_sha256,original_allowed:3001,geometric_midpoints:36,positive_natural_subset_rank:h.numerical_rank,
    positive_subset_extreme_eigenvalues:[h.natural_subset_eigenvalues[0],h.natural_subset_eigenvalues.at(-1)],
    natural_subset_resolution:h.natural_subset_arithmetic_scale,actual_natural_action_error:h.natural_subset_action_error,
    natural_unit_norm_squared:h.unit_natural_check,original_stationarity_gate:h.original_stationarity_gate,source:work,
    complete_expanded_projection_available:false,full_joint_natural_cross_pending:true,
    source_scope:'One prescribed fixed C/S field and 36 physical midpoint directions on both original integration rules.'}};
}
const base=process.argv[2]||'.';
const p=JSON.parse(fs.readFileSync(path.join(base,'parameters/a90_actual_thinner_wall_and_H020_half0_new_material_work_4f20805d.json'),'utf8'));
const d=Object.fromEntries(Object.entries(p.sources).map(([key,s])=>{
  const raw=fs.readFileSync(path.join(base,s.path));
  if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256) throw Error('Changed '+s.path);
  return [key,JSON.parse(raw)];
}));
process.stdout.write(JSON.stringify(receive(p,d),null,2)+'\n');
