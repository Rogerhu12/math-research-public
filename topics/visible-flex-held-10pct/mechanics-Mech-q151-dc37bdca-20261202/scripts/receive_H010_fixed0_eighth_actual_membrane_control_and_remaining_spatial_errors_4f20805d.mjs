import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {pathToFileURL} from 'node:url';

function receiveH1I8(plan,docs){
 const check=(a,m)=>{if(!a)throw Error(m);},same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const r=docs.response,m=docs.manifest,c=docs.coarse,p=docs.progress,w=docs.window,s=docs.summary;
 const primary=["total_J","membrane_J","bending_J","quadrature_mid_abs","quadrature_exterior_abs","quadrature_interior_abs"];
 const metrics=[...primary,"C_mm","S_mm","C_reaction_N","S_constraint_reaction_N","torque_Nm","maximum_surface_abs"];
 check(Number(m.run_id)===plan.archive.run_id&&m.source_sha===plan.archive.source_commit&&m.case===plan.archive.archive_name.split("-1-")[1]&&
 m.solver_step==="success"&&m.source_recovery==="success"&&m.script_sha256===plan.producer.script_sha256&&m.job.script===plan.producer.script&&
 m.job.args.includes(plan.sources.producer_plan.sha256),"Original producer mismatch");
 check(r.h_mm===.1&&r.degree===0&&r.target_C_mm===c.control.target_mm&&c.index===8&&c.n_coeff===2985&&
 r.physical_coefficients===3045&&r.measured_fixed_directions===3037&&same(r.displacement_spaces,[2985,3045])&&
 r.source_stationarity_on_resolved_section&&r.full_3037_source_stationarity&&r.source_stationarity&&
 r.current_source==="G3"&&!r.original_field_reused&&r.correction_iterations===7&&r.actual_field.iteration===7&&
 r.original_2985_parent.x_sha256===c.field.x_sha256&&r.original_2985_parent.point_sha256===plan.sources.coarse.sha256&&
 c.field.npz_sha256===r.original_2985_parent.state_member_sha256,"Original control or displacement mismatch");
 for(const [key,member] of Object.entries({response:"fields/i08/material_midpoint_responses.json",progress:"fields/i08/correction/progress.json",
 window:"measured_zero_phase_membrane_energy_window.json",summary:"H010_0_actual_fixed_curve_material_comparison.json"})){
  const v=m.outputs[member];check(v.bytes===plan.sources[key].bytes&&v.sha256===plan.sources[key].sha256,"Original output mismatch "+key);
 }
 const nf=m.outputs["fields/i08/"+r.actual_field.member];
 check(nf.sha256===r.actual_field.sha256&&nf.npy_raw_payload_sha256["x.npy"]===r.actual_field.x_sha256&&
 nf.npy_raw_payload_sha256["g.npy"]===r.actual_field.g_sha256&&same(p.field,r.actual_field)&&
 p.contract===r.contract&&p.source==="G3"&&p.history.length===7&&p.history.at(-1).iteration===6,"Actual saved seventh field mismatch");
 const compare=(a,b,v)=>{
  const d=Math.abs(a-b),rel=b===0?null:d/Math.abs(b);
  check(Number.isFinite(a)&&Number.isFinite(b)&&v.first===a&&v.second===b&&v.abs_difference===d&&v.relative_to_second===rel&&
   v.zero_denominator===(b===0)&&v.passes_2pct===(rel===null?null:rel<=.02),"Original arithmetic mismatch");
  return v;
 };
 const source={},space={G3:{},G5:{}},counts={primary:{source:0,G3:0,G5:0,total:6},all:{source:0,G3:0,G5:0,total:12}};
 for(const [tag,blocks] of Object.entries({G3:328,G5:556})){
  const q=r.measured_sources[tag],v=q.current_force_provenance,n=m.outputs["fields/i08/"+v.member];
  check(q.qualified&&q.stationarity_pass&&q.projected_inf<=2e-5&&q.min_area_ratio>0&&c[tag].stationarity_pass&&
   v.coverage.blocks===blocks&&v.coverage.sha256===v.sha256&&v.coverage.rule.order===(tag==="G3"?3:5)&&
   v.coverage.rule.nt===128&&v.coverage.rule.source_aligned&&v.member.includes(r.actual_field.x_sha256)&&
   n.sha256===v.sha256&&n.npy_raw_payload_sha256["gradient.npy"]===v.gradient_sha256,"Incomplete or different source "+tag);
  for(const k of metrics){
   const oldValue=k==='maximum_surface_abs'&&c[tag][k]===undefined?Math.max(c[tag].quadrature_exterior_abs,c[tag].quadrature_interior_abs):c[tag][k];
   space[tag][k]=compare(oldValue,q[k],r.original_2985_to_3045[tag][k]);
   for(const category of primary.includes(k)?["primary","all"]:["all"])counts[category][tag]+=Number(space[tag][k].passes_2pct===true);
  }
 }
 for(const k of metrics){
  source[k]=compare(r.measured_sources.G3[k],r.measured_sources.G5[k],r.between_two_integrations[k]);
  for(const category of primary.includes(k)?["primary","all"]:["all"])counts[category].source+=Number(source[k].passes_2pct===true);
  check(s.results["8"].G5[k]===r.measured_sources.G5[k]&&w.samples["8"].G5[k]===r.measured_sources.G5[k],"Copied measured sample mismatch");
 }
 check(counts.primary.source===6&&counts.primary.G3===2&&counts.primary.G5===2&&
 same(s.new_controls,[8])&&s.results["8"].x===r.actual_field.x_sha256&&w.samples["8"].x_sha256===r.actual_field.x_sha256&&
 w.actual_i8_sha256===plan.sources.response.sha256&&
 w.i8_minus_i7_membrane_J===w.samples["8"].G5.membrane_J-w.samples["7"].G5.membrane_J&&
 w.i8_minus_i24_membrane_J===w.samples["8"].G5.membrane_J-w.samples["24"].G5.membrane_J,"Measured sample or convergence count mismatch");
 return {schema:"q151-H010-zero-eighth-measured-control-and-retained-space-errors-v1",size:"H150",h_mm:.1,degree:0,index:8,
 C_mm:r.target_C_mm,actual_field:r.actual_field,original_2985_parent:r.original_2985_parent,
 primary_metrics:primary,measured_sources:r.measured_sources,original_2985_to_3045:space,source_comparison:source,counts,
 measured_membrane_window:w,progress:p,archive:plan.archive,producer:plan.producer,original_sources:plan.sources,
 scope:"The actual seventh 3045-coefficient field and its complete G3/G5 responses are received without new integration. All six primary source comparisons pass; the old 2985-to-3045 membrane energy and three strain peaks fail the original 2% gate. A single intermediate 3009 field is pending. The reported neighboring samples are measured controls and do not prove a continuous maximum or a global minimum."};
}

export const receive=receiveH1I8;
function main(){
 const [input,destination]=process.argv.slice(2),base=process.cwd(),plan=JSON.parse(fs.readFileSync(input,'utf8')),docs={};
 for(const [key,item] of Object.entries(plan.sources)){
  const raw=fs.existsSync(path.join(base,item.path))?fs.readFileSync(path.join(base,item.path)):execFileSync('git',['-C',base,'show',item.ref+':./'+item.path],{maxBuffer:100000});
  if(raw.length!==item.bytes||crypto.createHash('sha256').update(raw).digest('hex')!==item.sha256)throw Error('Original document mismatch '+key);
  docs[key]=JSON.parse(raw);
 }
 fs.writeFileSync(destination,JSON.stringify(receive(plan,docs),null,2)+'\n');
}
if(process.argv[1]&&pathToFileURL(path.resolve(process.argv[1])).href===import.meta.url)main();
