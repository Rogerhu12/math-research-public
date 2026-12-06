import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {pathToFileURL} from 'node:url';

const check=(ok,msg)=>{if(!ok)throw Error(msg);};
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const primary=['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
const metrics=[...primary,'C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm','maximum_surface_abs'];
function comparison(a,b,o) {
 const d=Math.abs(a-b),r=b===0?null:d/Math.abs(b);
 check(Number.isFinite(a)&&Number.isFinite(b)&&o.first===a&&o.second===b&&
  o.abs_difference===d&&o.relative_to_second===r&&o.zero_denominator===(b===0)&&
  o.passes_2pct===(r===null?null:r<=.02),'Different measured comparison');
 return o;
}
export function receive(plan,docs) {
 const {index,control,response,history,progress,coarse}=docs;
 const s=control.state,v=response.actual_field,c=index.actual_continuation;
 check(same(plan.archive,index.archive)&&same(plan.archive,c.archive)&&
  index.new_source_integrations===0&&index.new_equilibria===0&&
  c.source_integrations_performed_by_reader===0&&c.equilibria_performed_by_reader===0,
  'Different archive or pure-reader scope');
 check(control.control===0&&s.qualified&&s.contract===response.contract&&
  history.contract===s.contract&&progress.contract===s.contract&&response.h_mm===.1&&
  response.degree===30&&response.physical_coefficients===3045&&response.measured_fixed_directions===3037&&
  response.source_stationarity_on_resolved_section&&response.full_3037_source_stationarity&&
  response.source_stationarity&&!response.original_field_reused&&
  same(response.displacement_spaces,[2985,3045])&&response.current_source==='G3'&&progress.source==='G3',
  'Different full-amplitude material section');
 check(coarse.h_mm===.1&&coarse.degree===30&&coarse.size==='H150'&&coarse.n_coeff===2985&&
  coarse.source_stationarity_both&&coarse.field.x_sha256===s.original_x&&
  s.original_x===response.original_2985_parent.x_sha256&&
  response.original_2985_parent.point_sha256===plan.sources.coarse.sha256&&
  s.actual_original_source.sha256===plan.sources.coarse.sha256&&
  index.control_files['0'].sha256===plan.sources.control.sha256&&
  s.original_response.sha256===plan.sources.response.sha256&&
  v.iteration===53&&response.correction_iterations===53&&same(progress.field,v)&&
  s.current.iteration===53&&s.current.x===v.x_sha256&&s.current.g===v.g_sha256&&
  s.current.member.sha256===v.sha256&&s.current.progress.sha256===plan.sources.progress.sha256&&
  s.current.source==='G3'&&s.current.stop===null,'Different original or final field');
 for(const [key,member] of Object.entries({response:'fields/i00/material_midpoint_responses.json',
   history:'fields/i00/current_source_residuals.json',progress:'fields/i00/correction/progress.json'})) {
  const n=c.original_documents[member].original;
  check(n.sha256===plan.sources[key].sha256&&n.bytes===plan.sources[key].bytes,'Different archived '+key);
 }
 const h=history.records,first=h[0],last=h.at(-1);
 check(h.length===35&&h.every((r,i)=>r.iteration===19+i&&r.source==='G3')&&
  first.x_sha256===c.original_accepted_iteration.x_sha256&&first.g_sha256===c.original_accepted_iteration.g_sha256&&
  first.iteration===c.original_accepted_iteration.iteration&&last.x_sha256===v.x_sha256&&
  last.g_sha256===v.g_sha256&&last.iteration===v.iteration&&progress.history.length===53&&
  progress.history.every((r,i)=>r.iteration===i)&&progress.history.at(-1).energy_J===last.energy_J&&
  last.energy_J===response.measured_sources.G3.total_J,'Different true accepted history');
 const measured=response.measured_sources;
 for(const [tag,blocks] of Object.entries({G3:328,G5:556})) {
  const a=measured[tag],p=a.current_force_provenance,q=s.sources[tag];
  check(a.qualified&&a.stationarity_pass&&a.projected_inf<=2e-5&&a.min_area_ratio>0&&
   q.qualified&&q.x===v.x_sha256&&q.g===p.gradient_sha256&&
   q.source_member==='fields/i00/'+p.member&&q.completed_blocks===blocks&&q.projected_inf===a.projected_inf&&
   p.member.includes(v.x_sha256)&&p.coverage.blocks===blocks&&p.coverage.sha256===p.sha256&&
   p.coverage.restored>=0&&p.coverage.restored<=blocks,'Different source '+tag);
 }
 check(last.projected_inf===measured.G3.projected_inf&&last.projected_l2===measured.G3.projected_l2&&
  s.response.C_mm===response.target_C_mm&&response.target_C_mm===coarse.C0_mm,'Different final control');
 const source={},space={},counts={primary:{source:0,space:0,total:0},all:{source:0,space:0,total:0}};
 for(const k of metrics) {
  source[k]=comparison(measured.G3[k],measured.G5[k],response.between_two_integrations[k]);
  space[k]=comparison(coarse.G5[k],measured.G5[k],response.original_2985_to_3045.G5[k]);
  for(const group of primary.includes(k)?['primary','all']:['all']) {
   counts[group].source+=Number(source[k].passes_2pct===true);
   counts[group].space+=Number(space[k].passes_2pct===true);counts[group].total++;
  }
 }
 check(counts.primary.source===6&&counts.primary.space===6&&
  same(index.recovered_stationary_controls,[0,11,13])&&index.reused_midpoint_result.reused&&
  index.reused_midpoint_result.stationary&&index.reused_midpoint_result.iterations===0&&
  index.remaining_controls.length===21&&!index.remaining_controls.some(i=>[0,11,12,13].includes(i)),
  'Different accepted control set');
 return {schema:'q151-measured-H010-fixed30-full-amplitude-v1',body:'H150',h_mm:.1,degree:30,
  accepted_here:[0],reused_controls:[11,12,13],C_mm:response.target_C_mm,physical_coefficients:3045,
  fixed_directions:3037,natural_reference_sha256:index.natural_reference,
  midpoint_transform_sha256:index.midpoint_transform,original_2985_field:response.original_2985_parent,
  actual_3045_field:v,counts,primary_metrics:primary,measured_sources:measured,
  source_comparison:source,original_2985_to_3045_G5:space,
  accepted_continuation:{first_record:first,last_record:last,new_accepted_iterations:34,
    inherited_iterations:19,full_history_iterations:53,source:'G3'},
  retained_controls:{11:c.retained_neighbors['11'],12:index.reused_midpoint_result.x,13:c.retained_neighbors['13']},
  other_controls_not_refined_here:index.remaining_controls,archive:plan.archive,reader:plan.reader,
  original_sources:plan.sources,
  scope:'Only the actual full-amplitude endpoint is received. Three energies and three strain peaks pass both original 2 percent comparisons; S reaction and torque retain their failed spatial comparisons. No new integral or equilibrium is evaluated.'};
}

function main() {
 const [planPath,destination]=process.argv.slice(2),base=process.cwd();
 const plan=JSON.parse(fs.readFileSync(planPath,'utf8')),docs={};
 for(const [key,item] of Object.entries(plan.sources)) {
  const raw=fs.existsSync(path.join(base,item.path))?fs.readFileSync(path.join(base,item.path)):
   execFileSync('git',['-C',base,'show',item.ref+':./'+item.path],{maxBuffer:100000});
  check(raw.length===item.bytes&&crypto.createHash('sha256').update(raw).digest('hex')===item.sha256,
   'Different original document '+key);docs[key]=JSON.parse(raw);
 }
 fs.writeFileSync(destination,JSON.stringify(receive(plan,docs),null,2)+'\n');
}
if(process.argv[1]&&pathToFileURL(path.resolve(process.argv[1])).href===import.meta.url)main();
