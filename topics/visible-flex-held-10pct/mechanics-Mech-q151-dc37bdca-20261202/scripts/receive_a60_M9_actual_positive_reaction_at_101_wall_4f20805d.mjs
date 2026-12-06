export function receive(plan,read) {
  const check=(c,m)=>{if(!c)throw Error(m);}, same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const d=Object.fromEntries(Object.entries(plan.sources).map(([k,s])=>[k,read(s)]));
  const a=d.actual,p=d.parameter,c=d.center.a60,row=a.local_minimum_steps.at(-1);
  check(c.angle_deg===60&&c.K===65&&c.M===9&&a.source.angle_deg===60&&a.source.K===65&&a.source.M===9,'Different fold space');
  check(p.side==='thicker'&&p.relative_wall===1.01&&a.side===p.side&&a.relative_wall===p.relative_wall&&
    a.target_h_mm===p.target_h_mm&&a.target_h_mm===c.h_mm*1.01&&a.local_fold_h_mm===c.h_mm,'Different physical wall');
  check(a.fixed_original_chord===p.affine_chord&&a.fixed_original_chord===c.original_affine_chord&&
    a.fixed_original_chord===d.chord.state.chord_coordinate&&d.chord.same_physical_coordinate_bytes,'Different original affine chord');
  check(a.parent===p.parent_state_sha256&&same(a.measured_fold_source,p.measured_fold)&&same(a.original_reference_and_seed,d.replay),
    'Different original fold or reference replay');
  check(d.replay.original_D===d.replay.current_D&&d.replay.original_L===d.replay.current_L&&
    d.replay.new_source_integrals_at_center===0&&d.replay.source_tangent.original_full_tangent_reassembled===false&&
    Math.max(...d.replay.original_field.physical_witness.six_jet_relative)<1e-8,'Changed original physical center');
  check(a.local_minimum_steps.length===1&&a.status==='positive_measured_local_minimum'&&
    row.status==='local_minimum_measured'&&a.minimum.C_mm===row.C_mm&&row.h_mm===a.target_h_mm&&
    same(a.minimum.measured_force_interval_N,row.measured_force_interval_N)&&
    row.measured_force_interval_N.every(v=>v>0),'Missing actual positive reaction minimum');
  const observables=['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'],sources={};
  for(const [tag,order,count] of [['G3',3,328],['G5',5,556]]) {
    const q=row.by_rule[tag],g=d[tag],b=d[tag+'blocks'].indexes.full_section,o=g.latest_observation,z=g.source_block_coverage.full_section;
    check(g.K===65&&g.M===9&&g.angle_deg===60&&g.order===order&&g.h_mm===row.h_mm&&g.C_mm===row.C_mm&&
      g.status==='solved'&&g.mode==='section'&&g.profile_contract===a.contract,'Different measured section '+tag);
    check(q.x_sha256===g.x_sha256&&q.state_sha256===g.checkpoint_sha256&&q.state.endsWith(g.checkpoint_file)&&
      q.x_sha256===o.x_sha256&&q.source_blocks===count&&o.source_blocks===count&&
      b.completed===count&&b.total===count&&z.completed_blocks===count&&b.sha256===z.index_sha256&&
      b.contract_sha256===z.contract_sha256,'Incomplete physical source '+tag);
    check(q.fixed_section_dimensions===3736&&o.all_fixed_coefficients===3736&&o.physical_coefficients===3745&&
      g.fixed_section_D_sha256===d.replay.current_D&&g.one_mm_radial_lift_sha256===d.replay.current_L&&
      q.fixed_section_positive&&q.minimum_fixed_eigenvalue===o.fixed_section_lambda_min&&o.fixed_section_lambda_min>0&&
      q.section_g_inf===o.projected_inf&&q.section_g_inf<2e-5,'Different section or residual '+tag);
    for(const k of observables)check(q.source_observables[k]===o[k],'Different measured '+tag+' '+k);
    const curve=row.local_curvature[tag].k_C;
    check(curve.x_sha256===q.x_sha256&&curve.richardson>0&&
      curve.source_blocks.fixed_wall_k_C.completed_blocks===count,'Missing local reaction curvature '+tag);
    sources[tag]={state:q.state,state_sha256:q.state_sha256,x_sha256:q.x_sha256,source_blocks:count,
      block_receipt:b,section_g_inf:q.section_g_inf,minimum_fixed_eigenvalue:q.minimum_fixed_eigenvalue,
      force_N:q.force_N,relaxed_force_N:q.relaxed_force_N,k_N_per_mm:q.k_N_per_mm,
      local_reaction_curvature_N_per_mm2:curve.richardson,source_observables:q.source_observables,
      linearized_force_uncertainty_N:q.linear_force_uncertainty_N};
  }
  check(row.same_x&&sources.G3.x_sha256===sources.G5.x_sha256&&d.G5.parent.state_sha256===sources.G3.state_sha256,
    'Disconnected actual source fields');
  const comparison={};
  for(const k of observables) {
    const x=sources.G3.source_observables[k],y=sources.G5.source_observables[k],absolute=Math.abs(x-y),
      relative=absolute/Math.max(Math.abs(y),Number.MIN_VALUE),old=row.physical_response[k];
    check(old.G3===x&&old.G5===y&&old.absolute_difference===absolute&&old.relative_to_G5===relative&&
      old.passes_2pct===(relative<=.02),'Different source comparison '+k);
    comparison[k]={G3:x,G5:y,absolute,relative,passes_2pct:relative<=.02};
  }
  return {session:plan.session,degree:60,K:65,M:9,fixed_section_directions:3736,physical_coordinates:3745,
    fixed_original_chord:a.fixed_original_chord,reference_fold_h_mm:c.h_mm,relative_wall:1.01,h_mm:row.h_mm,C_mm:row.C_mm,
    measured_reaction_interval_N:row.measured_force_interval_N,measured_slope_interval_N_per_mm:row.measured_slope_interval_N_per_mm,
    local_position_and_force_estimates:row.linear_position_and_quadratic_force_offsets,by_rule:sources,
    source_comparisons:comparison,source_passes:Object.values(comparison).filter(x=>x.passes_2pct).length,source_comparison_count:6,
    scope:'Positive measured local minimum of reaction near the original affine fold, at its 1.01 wall ratio. The field is an equilibrium at fixed C, not a zero-reaction equilibrium with free C.',
    neighboring_displacement_space_h_converged:false,converged_critical_h_mm:null,global_minimum_certified:false,
    numerical_interval_scope:row.interval_scope,producer:plan.producer,original_sources:plan.sources,new_equilibria:0,new_source_integrations:0};
}
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,process.argv[2]||'parameters/a60_M9_actual_positive_reaction_at_101_wall_4f20805d.json'),'utf8'));
  const read=s=>{
    if(!/^[0-9a-f]{40}$/.test(s.ref)||s.path.startsWith('/')||s.path.split('/').includes('..'))throw Error('Invalid source');
    let raw;const local=path.join(root,s.path);
    if(fs.existsSync(local)){const b=fs.readFileSync(local);if(b.length===s.bytes&&createHash('sha256').update(b).digest('hex')===s.sha256)raw=b;}
    if(!raw)raw=execFileSync('git',['show',s.ref+':./'+s.path],{cwd:root,maxBuffer:100000});
    if(raw.length!==s.bytes||createHash('sha256').update(raw).digest('hex')!==s.sha256)throw Error('Changed original source '+s.path);
    return JSON.parse(raw);
  };
  process.stdout.write(JSON.stringify(receive(plan,read),null,2)+'\n');
}
