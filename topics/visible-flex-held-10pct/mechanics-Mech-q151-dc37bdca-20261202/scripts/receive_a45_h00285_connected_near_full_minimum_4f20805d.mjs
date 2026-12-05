import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {resolve} from 'node:path';

function collect(p,d,seed,geometry){
  const check=(v)=>{if(!v)throw Error('Different connected branch or measured physical classification')};
  const q=d.qualified_root, m=q.measurement, steps=d.measured_neighbor_steps;
  check(d.role===p.role&&d.status==='solved_on_traced_finite_material_branch'&&d.h_mm===p.h_mm&&m.h_mm===d.h_mm&&q.candidate_class===d.role);
  check(seed.same_middle_field_for_both_branches===d.starting_x&&!seed.distant_flank_used_as_field_parent&&steps.length>0);
  const continuation=[], reached=new Map([[d.starting_x,d.starting_C_mm]]);let parent=d.starting_x,C=d.starting_C_mm;
  for(const s of steps){
    const v=s.local_continuation, n=s.measurement;
    parent=v.parent_x; C=reached.get(parent);
    check(s.continuation_accepted&&v.correction_to_predictor_ratio<=1&&v.oriented_actual_increment>0&&v.parent_C_mm===C&&v.literal_G3_parent.x_sha256===parent&&v.literal_G5_parent.x_sha256===n.by_rule.G3.x_sha256&&n.same_x);
    for(const [rule,blocks] of [['G3',328],['G5',556]])check(n.by_rule[rule].source_blocks===blocks&&n.by_rule[rule].fixed_section_positive&&n.by_rule[rule].section_g_inf<=2e-5);
    continuation.push({from_C_mm:C,to_C_mm:n.C_mm,from_x:parent,to_x:n.by_rule.G5.x_sha256,correction_to_predictor_ratio:v.correction_to_predictor_ratio,oriented_actual_increment:v.oriented_actual_increment,force_interval_N:n.measured_force_interval_N});
    C=n.C_mm;parent=n.by_rule.G5.x_sha256;
    check(!reached.has(parent)); reached.set(parent,C);
  }
  check(C===m.C_mm&&parent===m.by_rule.G5.x_sha256&&q.fixed_section_positive&&q.radial_inertia_sign===1&&m.measured_slope_interval_N_per_mm[0]>0);
  check(seed.actual_G5_full_tangent.replay.relaxed_radial_force_N<0&&steps.some(s=>s.measurement.measured_force_interval_N[0]>0));
  const by_rule=Object.fromEntries(['G3','G5'].map(k=>{const v=m.by_rule[k];return [k,{field_sha256:v.x_sha256,checkpoint:v.state,checkpoint_sha256:v.state_sha256,source_blocks:v.source_blocks,fixed_section_dimension:v.fixed_section_dimensions,fixed_section_projected_inf:v.section_g_inf,lowest_fixed_section_eigenvalue:v.minimum_fixed_eigenvalue,direct_r_N:v.force_N,relaxed_r_N:v.relaxed_force_N,k_N_per_mm:v.k_N_per_mm,observables:v.source_observables}]}));
  return {producer:p.producer,job_id:p.job_id,source_commit:p.source_commit,archive_bytes:p.archive_bytes,manifest_git_blob:p.manifest_git_blob,manifest_bytes:p.manifest_bytes,registered_source_sha256:Object.fromEntries(Object.entries(p.files).map(([k,v])=>[k,v[1]])),degree:45,h_mm:d.h_mm,role:d.role,common_middle_field:d.starting_x,common_middle_C_mm:d.starting_C_mm,middle_r_N:seed.actual_G5_full_tangent.replay.relaxed_radial_force_N,actual_continuation:continuation,opposite_sign_bracket_mm:d.same_branch_opposite_sign_bracket_mm,C_mm:m.C_mm,by_rule,local_resolution:q.resolution,r_interval_N:m.measured_force_interval_N,k_interval_N_per_mm:m.measured_slope_interval_N_per_mm,dr_dh_N_per_mm:steps.at(-1).radial_tangent.replay.dr_dh_N_per_mm,response_pair:m.physical_response,finite_material_space:{retained:geometry.retained,additional_coordinates:geometry.added_physical_labels.length,all_35_target_material_labels_reproduced:geometry.all_35_pass_on_native_and_independent_samples,independent_target_error_by_jet:Array.from({length:6},(_,j)=>Math.max(...geometry.independent_true_35_reconstruction_by_jet.map(v=>v[j])))},scope:'Near-full minimum located on the traced finite-dimensional branch at the stated positive thickness. The position and energy corrections are local resolution estimates. The saddle energy and critical thickness are separate measurements.'}
}
const base=fileURLToPath(new URL('../',import.meta.url));
const p=JSON.parse(readFileSync(resolve(base,'parameters/receive_a45_h00285_connected_near_full_minimum_4f20805d.json')));
const manifest=readFileSync(resolve(base,p.case_directory,'run.json'));
if(manifest.length!==p.manifest_bytes || createHash('sha1').update('blob '+manifest.length+String.fromCharCode(0)).update(manifest).digest('hex')!==p.manifest_git_blob)throw Error('Different producer manifest');
const producer=JSON.parse(manifest);
if(producer.source_sha!==p.source_commit || producer.solver_step!=='success')throw Error('Different source or physical solver status');
const data=Object.keys(p.files).map(n=>{const v=readFileSync(resolve(base,p.case_directory,n));const [size,h]=p.files[n];if(v.length!==size||createHash('sha256').update(v).digest('hex')!==h)throw Error('Changed registered input '+n);return JSON.parse(v)});
writeFileSync(resolve(base,p.output),JSON.stringify(collect(p,...data),null,2)+'\n');
