import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {pathToFileURL} from 'node:url';

const check=(a,m)=>{if(!a)throw Error(m);},same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const primary=['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
const metrics=[...primary,'C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm','maximum_surface_abs'];
function compare(a,b,v){
 const d=Math.abs(a-b),r=b===0?null:d/Math.abs(b);
 check(Number.isFinite(a)&&Number.isFinite(b)&&v.first===a&&v.second===b&&v.abs_difference===d&&
  v.relative_to_second===r&&v.zero_denominator===(b===0)&&v.passes_2pct===(r===null?null:r<=.02),
  'Different original arithmetic');return v;
}
export function receive(plan,docs){
 const {response:r,coarse:c,identity:i,work:w,progress:p,manifest:m,old_manifest:om,producer_plan:pp}=docs;
 check(Number(m.run_id)===plan.archive.run_id&&m.source_sha===plan.archive.source_commit&&
  m.case===plan.archive.archive_name.split('-1-')[1]&&m.solver_step==='success'&&m.source_recovery==='success'&&
  m.script_sha256===plan.producer.script_sha256&&i.inputs.plan===plan.sources.producer_plan.sha256&&
  pp.point.sha256===plan.sources.coarse.sha256&&pp.manifest.sha256===plan.sources.old_manifest.sha256&&
  Number(om.run_id)===pp.archive.run_id&&om.source_sha===pp.archive.source_commit,'Different original producer');
 check(r.h_mm===.6&&r.degree===30&&r.target_C_mm===c.controls.target_mm&&c.degree===30&&
  r.physical_coefficients===3045&&r.measured_fixed_directions===3037&&
  same(r.displacement_spaces,[3009,3045])&&r.source_stationarity_on_resolved_section&&
  r.full_3037_source_stationarity&&r.source_stationarity&&r.current_source==='G3'&&
  !r.original_field_reused&&r.correction_iterations===1&&c.source_stationarity_pass&&
  same(r.parent_3009,c.field)&&same(i.inputs.field,c.field)&&same(w.field,c.field)&&
  i.inputs.parent===c.contract&&w.contract===i.contract&&i.inputs.additional_material_directions===36&&
  i.inputs.h_mm===.6&&i.inputs.control===0,'Different fixed-control material spaces');
 const oldField=om.outputs[c.field.member],field=m.outputs['angles/30/'+r.actual_field.member];
 check(c.field.iteration===31&&oldField.sha256===c.field.npz_sha256&&
  oldField.npy_raw_payload_sha256['x.npy']===c.field.x_sha256&&
  field.sha256===r.actual_field.sha256&&field.npy_raw_payload_sha256['x.npy']===r.actual_field.x_sha256&&
  field.npy_raw_payload_sha256['g.npy']===r.actual_field.g_sha256&&same(p.field,r.actual_field)&&
  p.contract===r.contract&&p.source==='G3'&&p.history.length===1&&p.history[0].iteration===0&&
  p.history[0].step===1&&p.history[0].energy_J===r.measured_sources.G3.total_J,
  'Different actual displacement or accepted step');
 for(const [key,member] of Object.entries({response:'angles/30/material_midpoint_responses.json',
  identity:'identity.json',work:'measured_work_at_original_full_field.json',
  progress:'angles/30/correction/progress.json'})){
  check(m.outputs[member].sha256===plan.sources[key].sha256&&
   m.outputs[member].bytes===plan.sources[key].bytes,'Different original '+key);
 }
 const source={},spatial={G3:{},G5:{}},counts={primary:{source:0,space_G3:0,space_G5:0,total:6},
  all:{source:0,space_G3:0,space_G5:0,total:12}};
 for(const [tag,blocks] of Object.entries({G3:328,G5:556})){
  const q=r.measured_sources[tag],obs=q.current_force_provenance,n=m.outputs['angles/30/'+obs.member],
   old=c.source[tag],a=old.archive,oldN=om.outputs[a.file],s=w.source[tag];
  check(q.qualified&&q.projected_inf<=2e-5&&q.min_area_ratio>0&&old.all_three_stationarity_pass&&
   obs.member.includes(r.actual_field.x_sha256)&&obs.coverage.blocks===blocks&&
   obs.coverage.sha256===obs.sha256&&same(obs.coverage.rule,i.inputs.rules[tag==='G3'?0:1])&&
   n.sha256===obs.sha256&&n.npy_raw_payload_sha256['gradient.npy']===obs.gradient_sha256&&
   oldN.sha256===a.sha256&&oldN.npy_raw_payload_sha256['gradient.npy']===a.joined_gradient_sha256&&
   a.field_sha256===c.field.x_sha256&&a.blocks===blocks&&s.old_gradient===a.joined_gradient_sha256&&
   i.inputs.current_forces[tag]===s.old_gradient&&same(s.old_source,a)&&
   s.added_work.length===36&&s.shared_sweep.block_count===blocks,'Different measured source '+tag);
  for(const k of metrics){
   spatial[tag][k]=compare(old[k],q[k],r.held_and_midpoint_comparison[tag][k]);
   for(const g of primary.includes(k)?['primary','all']:['all'])
    counts[g]['space_'+tag]+=Number(spatial[tag][k].passes_2pct===true);
  }
 }
 for(const k of metrics){
  source[k]=compare(r.measured_sources.G3[k],r.measured_sources.G5[k],r.between_two_integrations[k]);
  for(const g of primary.includes(k)?['primary','all']:['all'])counts[g].source+=Number(source[k].passes_2pct===true);
 }
 check(counts.primary.source===6&&counts.primary.space_G3===6&&counts.primary.space_G5===6,
  'Primary comparison not passed');
 return {schema:'q151-H060-fixed30-full-three-material-spaces-v1',h_mm:.6,size:'H150',degree:30,
  C_mm:r.target_C_mm,original_3009_field:c.field,actual_3045_field:r.actual_field,
  physical_coefficients:3045,fixed_directions:3037,additional_material_directions:36,
  original_2985_to_3009_G5:c.old_to_new_at_G5,measured_sources:r.measured_sources,
  actual_3009_to_3045:spatial,source_comparison:source,counts,primary_metrics:primary,
  natural_reference:{original:i.inputs.reference_3009,current:i.inputs.reference_3045,frame:i.inputs.frame,
   full_rank_added:i.natural_border.condition.fixed_C_S.rank},
  progress:p,archive:plan.archive,producer:plan.producer,original_sources:plan.sources,
  scope:'Only the original 30 degree full-amplitude middle-surface exception is resolved here. One accepted material correction gives both source and both adjacent-space comparisons of the three energies and three strain peaks. The older 2985 to 3009 midplane exception is preserved; near-zero S is reported by its absolute difference. No new physical evaluation is performed by this receiver.'};
}

function main(){
 const [input,destination]=process.argv.slice(2),base=process.cwd(),plan=JSON.parse(fs.readFileSync(input,'utf8')),docs={};
 for(const [key,item] of Object.entries(plan.sources)){
  const raw=fs.existsSync(path.join(base,item.path))?fs.readFileSync(path.join(base,item.path)):
   execFileSync('git',['-C',base,'show',item.ref+':./'+item.path],{maxBuffer:100000});
  check(raw.length===item.bytes&&crypto.createHash('sha256').update(raw).digest('hex')===item.sha256,
   'Different original document '+key);docs[key]=JSON.parse(raw);
 }
 fs.writeFileSync(destination,JSON.stringify(receive(plan,docs),null,2)+'\n');
}
if(process.argv[1]&&pathToFileURL(path.resolve(process.argv[1])).href===import.meta.url)main();
