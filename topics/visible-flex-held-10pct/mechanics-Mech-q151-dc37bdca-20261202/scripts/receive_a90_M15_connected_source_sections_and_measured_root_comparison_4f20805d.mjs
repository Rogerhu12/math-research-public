export function receive(p,read){
function summarize(p,files,prior) {
 const check=(test,message)=>{if(!test)throw Error(message)};
 const record=name=>files(name);
 const folder='actual_M15_connected_endpoints_and_adjacent_barrier.json';
 const r=record(folder);
 check(r.degree===90&&r.h_mm===.00218&&r.physical===6084&&r.fixed_C_S===6076&&prior.h_mm===r.h_mm&&r.original_middle===prior.common_middle_G5,'Different wall or original source');
 const sections={};for(const [name,ref] of Object.entries(r.source_records)){
  check(p.signed_members[ref.member][0]===ref.bytes&&p.signed_members[ref.member][1]===ref.sha256,'Different source collection');
  const group=record(ref.member);const rows={};
  for(const [path,state] of Object.entries(group.latest_states||{})){
   const source=group.source_cursors?.[path.replace('progress.json','states/blocks/full_section/index.json')];
   const total=state.order===3?328:556;
   if(source)check(source.completed>=0&&source.completed<=source.total&&source.total===total,'Incorrect original source coverage');
   rows['G'+state.order]={state:state.checkpoint_sha256,x_sha256:state.x_sha256,parent:state.parent,C_mm:state.C_mm,h_mm:state.h_mm,status:state.status,source:source||null};
  }sections[name]=rows
 }
 const branches={};for(const [name,b] of Object.entries(r.branches)){
  check(['minimum','saddle'].includes(name)&&r.interior.at(-1)?.force_sign===-1&&b.common_middle===r.interior.at(-1).G5_state,'Unconnected measured branch');
  const known=new Set([b.common_middle]);
  for(const step of b.steps)if(Object.hasOwn(step,'accepted')){check(known.has(step.parent),'Disconnected fixed-section step');if(step.accepted)known.add(step.state)}
  if(b.root){check(known.has(b.root.G5_state),'Root absent from measured branch');for(const tag of ['G3','G5']){const ob=b.root.by_rule[tag];check(ob.fixed_section_positive&&(name==='minimum'?1:-1)*ob.k_N_per_mm>0&&ob.C_mm===b.root.C_mm,'Different fixed section or radial slope')}}
  branches[name]={common_middle:b.common_middle,status:b.status,measured_steps:b.steps,root:b.root}
 }
 const out={degree:90,h_mm:r.h_mm,K:65,M:15,physical_coefficients:6084,fixed_C_S_dimensions:6076,status:r.status||null,original_M13_middle:r.original_middle,measured_interior:r.interior,branches,measured_sections:sections,accepted_pair:null,original_stops:r.incomplete||null,original_physical_archive:r.source,checked_short_archive:p.original_short_archive,short_report_sha256:p.signed_members[folder][1],previous_M13:p.prior,new_physical_evaluations:0};
 if(!r.accepted_pair)return out;
 const pair=r.accepted_pair,well=branches.minimum.root,saddle=branches.saddle.root;
 check(well&&saddle&&saddle.C_mm<well.C_mm&&branches.minimum.common_middle===branches.saddle.common_middle&&pair.common_M15_middle===branches.minimum.common_middle,'Different root order or common branch');
 for(const tag of ['G3','G5']){
  const a=well.by_rule[tag],b=saddle.by_rule[tag],row=pair.by_rule[tag],old=prior.by_rule[tag].saddle_minus_well.energy_J;
  for(const key of ['energy_J','membrane_J','bending_J'])check(row.M15_saddle_minus_well_J[key]===b.source_observables[key]-a.source_observables[key],'Different signed energy difference');
  const u=row.M15_saddle_minus_well_J.energy_J,gap=Math.abs(u-old);
  check(row.M13_barrier_J===old&&row.absolute_barrier_difference_J===gap&&row.relative_to_M15===(u?gap/Math.abs(u):null)&&row.adjacent_barrier_within_2pct===(u>0&&gap<=.02*Math.abs(u)),'Different engineering comparison');
  for(const ref of ['same_angle','whole_family']){const den=prior.whole_family_reference[ref+'_J'];check(row[ref+'_reference_J']===den&&row[ref+'_ratio']===u/den&&row[ref+'_local_dR_dlnh']===-2*row.M15_saddle_minus_well_J.membrane_J/den,'Different normalization')}
 }
 out.accepted_pair=pair;return out;
}
 const files=name=>{const source=p.sources[name],expected=p.signed_members[name];if(!source||!expected||source.bytes!==expected[0]||source.sha256!==expected[1])throw Error('Changed original scientific record '+name);return read(source)};
 return summarize(p,files,read(p.sources.previous));
}
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,process.argv[2]||'parameters/a90_M15_connected_source_sections_and_measured_root_comparison_4f20805d.json'),'utf8'));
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
