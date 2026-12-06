export function receive(plan,read) {
  const require=(ok,message)=>{if(!ok)throw Error(message);};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const {a60,a90,r60,r90}=Object.fromEntries(Object.entries(plan.sources).map(([k,src])=>[k,read(src)]));
  const joined={};
  for(const [deg,old,registered] of [[60,a60,r60],[90,a90,r90]]){
    const current=registered.controls.find(row=>row.index===plan.control);
    require(registered.body===plan.body && registered.h_mm===plan.h_mm && registered.angle_deg===deg &&
      old.degree===deg && old.dual_source_stationarity && old.sampled_meeting_at_reported_engineering_resolution &&
      old.field_and_observables_meet_common_at_sampled_resolution && old.source_observables_pass_2pct &&
      current.original_coefficient_sha256===old.actual_corrected_state.x_sha256 &&
      current.predecessor_original_coefficient_sha256===old.original_i23.x_sha256 &&
      current.source_document.sha256===plan.sources['a'+deg].sha256,'Different original terminal connection '+deg);
    const last=old.G5_common_to_i23.registered_RMS_mm, separation=old.G5_common_to_corrected.registered_RMS_mm;
    require(last>0 && Math.abs(separation/last-old.registered_RMS_fraction_of_actual_incoming_step)<1e-13 &&
      current.initial_sources.G3.original_gradient_reused && current.initial_sources.G5.original_gradient_reused,
      'Different original connection geometry or source field');
    const a=2*deg*Math.PI/180, canonical=old.source_G5.canonical_two_reactions_N;
    const local=[Math.cos(a)*canonical[0]+Math.sin(a)*canonical[1],-Math.sin(a)*canonical[0]+Math.cos(a)*canonical[1]];
    require(Math.hypot(local[0]-old.source_G5.C_reaction_N,local[1]-old.source_G5.S_constraint_reaction_N)<1e-12,
      'Different measured reaction convention');
    joined[deg]={original_predecessor:old.original_i23,corrected_zero:old.actual_corrected_state,
      common_zero:old.accepted_common,registered_RMS_to_common_mm:separation,
      registered_RMS_incoming_step_mm:last,ratio_to_incoming_step:old.registered_RMS_fraction_of_actual_incoming_step,
      G5_six_observables_from_common:Object.fromEntries(plan.main.map(k=>[k,old.G5_differences_from_common[k]])),
      original_G5_local_reactions_N:[old.source_G5.C_reaction_N,old.source_G5.S_constraint_reaction_N],
      original_G5_canonical_reactions_N:canonical,checked_initial_3045_projections:current.initial_sources,
      independent_3045_endpoint_stationary:current.stationary_on_both_sources};
  }
  require(same(a60.accepted_common,a90.accepted_common),'Different common terminal state');
  const source90=r90.controls.find(r=>r.index===24),reference=r90.measured_endpoint;
  require(!joined[60].independent_3045_endpoint_stationary && source90.stationary_on_both_sources &&
    source90.saved_corrector.x===reference.x && reference.iterations===source90.saved_corrector.iteration &&
    reference.index===24 && reference.C_mm===0 && same(reference.spaces,[2985,3045]) &&
    [['G3',328],['G5',556]].every(([k,n])=>source90.measured_terminal_sources[k].completed_blocks===n &&
       source90.measured_terminal_sources[k].x===reference.x && source90.measured_terminal_sources[k].qualified),
    'Different newly accepted 90-degree zero field');
  const comparisons={};
  for(const k of plan.main){
    const v=a60.source_G5[k],w=reference.G5[k],absolute=Math.abs(v-w),relative=absolute/Math.abs(w);
    comparisons[k]={original_60_G5:v,fine_90_G5:w,absolute,relative_to_fine:relative,within_2pct:relative<=.02,
      fine_90_quadrature:reference.quadrature[k],fine_90_spatial:reference.spatial_G5[k]};
  }
  const d=2*(90-60)*Math.PI/180, rc=reference.G5.C_reaction_N,rs=reference.G5.S_constraint_reaction_N;
  const newPair=[Math.cos(d)*rc-Math.sin(d)*rs,Math.sin(d)*rc+Math.cos(d)*rs];
  const previous=joined[60].original_G5_local_reactions_N;
  const relative=Math.hypot(previous[0]-newPair[0],previous[1]-newPair[1])/Math.hypot(...newPair);
  return {body:plan.body,h_mm:plan.h_mm,index:plan.control,zero_constraints:{C_mm:0,S_mm:0,
    relative_angle_deg:30,second_harmonic_row_rotation_deg:60,six_pose_conditions:6},
    scope:'The original 60- and 90-degree continuations meet their common field at the reported finite resolution. The six primary zero-endpoint observables use the separately accepted 90-degree 3045-coordinate field.',
    original_connections:joined,fine_90_field:source90.saved_corrector,fine_90_terminal_sources:source90.measured_terminal_sources,
    engineering_comparisons:comparisons,primary_passed:Object.values(comparisons).filter(x=>x.within_2pct &&
      x.fine_90_quadrature[2] && x.fine_90_spatial[2]).length,primary_count:plan.main.length,
    reactions:{original_60_local_measured_N:previous,accepted_90_local_measured_N:[rc,rs],
      accepted_90_reexpressed_in_60_axes_N:newPair,vector_relative_difference:relative},
    independent_3045_60_solution:false,branch_uniqueness_established:false,new_equilibria:0,new_source_integrations:0,
    original_sources:plan.sources};
}

import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,process.argv[2]||'parameters/H010_fixed60_zero_endpoint_from_measured_terminal_connections_and_the_90_degree_fine_field_4f20805d.json'),'utf8'));
  const read=s=>{
    if(!/^[0-9a-f]{40}$/.test(s.ref)||s.path.startsWith('/')||s.path.split('/').includes('..'))throw Error('Invalid source');
    let raw;const local=path.join(root,s.path);
    if(fs.existsSync(local)){const b=fs.readFileSync(local);if(b.length===s.bytes&&createHash('sha256').update(b).digest('hex')===s.sha256)raw=b;}
    if(!raw)raw=execFileSync('git',['show',s.ref+':./'+s.path],{cwd:root,maxBuffer:100000});
    if(raw.length!==s.bytes||createHash('sha256').update(raw).digest('hex')!==s.sha256)throw Error('Changed original source '+s.path);
    return s.path.endsWith('.csv')?raw.toString('utf8'):JSON.parse(raw);
  };
  process.stdout.write(JSON.stringify(receive(plan,read),null,2)+'\n');
}
