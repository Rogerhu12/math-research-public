import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

function collect(p,read){
  const m=read('run.json'), owner=read('output/refinement_identity.json');
  const d=read('output/first5_material_midpoint_result.json');
  const require=(v)=>{if(!v)throw Error('Different material field, source, or measured coordinate frame')};
  const [run,attempt,tag]=p.producer.split('/');
  require(m.solver_step==='success'&&m.source_sha===p.source_commit&&String(m.run_id)===run&&String(m.attempt)===attempt&&m.case===tag&&owner.contract===d.contract&&owner.source.x===d.point_x_sha256);
  require(m.outputs['first5_material_midpoint_result.json'].sha256===p.files['output/first5_material_midpoint_result.json'][1]);
  const source={};
  for(const [label,n] of [['G3',328],['G5',556]]){
    const row=d.by_rule[label],stage=d.source[label];
    require(stage.blocks===n&&m.outputs[stage.member].sha256===stage.sha256&&row.old_section.stationarity_pass&&row.old_section.C_mm>0);
    require(row.full_resolved_section_inf===Math.max(...row.sampled_phase_work.map(Math.abs),row.old_section.projected_inf));
    source[label]={blocks:n,archived:stage.member,archived_sha256:stage.sha256,original_stationarity:row.old_section.projected_inf,expanded_stationarity:row.full_resolved_section_inf,expanded_l2:row.full_resolved_section_l2,same_field_torque_Nm:row.torque_Nm,original_torque_Nm:row.original_to_same_field_observables.torque_Nm.original,defined_C_mm:row.old_section.C_mm};
  }
  const strongest=d.strongest_same_G3_direction_on_both_rules;
  require(strongest.both_same_sense_over_gate&&['G3','G5'].every(k=>strongest[k]===d.by_rule[k].sampled_phase_work[strongest.index]));
  const ranges={};
  for(const [name,values] of Object.entries({independent_normalized:d.normalized_material_error_by_coordinate_and_jet,raw_reconstruction:d.reconstruction_error_by_angle_and_jet})){
    ranges[name]=Array.from({length:6},(_,k)=>Math.max(...values.map(v=>v[k])));
  }
  return {producer:p.producer,job_id:p.job_id,source_sha:p.source_commit,manifest_sha256:p.files['run.json'][1],source_document_sha256:p.files['output/first5_material_midpoint_result.json'][1],degree:d.degree,h_mm:d.h_mm,control:d.controls,x_sha256:d.point_x_sha256,old_coordinates:d.old_physical_coordinates,old_allowed:d.old_allowed_directions,added_dimension:d.fixed_S_natural_complement.rank,added_material_angles_deg:d.material_angles,geometric_reconstruction:d.full_material_displacements_replayed,geometry_error_by_jet:ranges,fixed_S_coordinate_replay:d.fixed_S_natural_complement,strongest_same_direction:strongest,source,stationarity_gate:d.by_rule.G5.old_section.stationarity_gate,qualified_stationarity:d.same_field_meets_original_resolved_gate,qualified_adjacent_response:d.measured_adjacent_response_pass_on_resolved_coordinates,new_equilibrium_solves:d.new_equilibrium_solves,scope:'The old and expanded fields coincide at this source measurement. Both measured directional derivatives exclude stationarity of the initial field in the expanded fixed-S space. A response comparison after relaxation requires the new equilibrium.'};
}
const base=fileURLToPath(new URL('../',import.meta.url));
const config=JSON.parse(readFileSync(resolve(base,'parameters/receive_H060_first5_F2p5_actual_material_work_4f20805d.json')));
const result=collect(config,n=>{const data=readFileSync(resolve(base,config.directory,n));const [size,sha]=config.files[n];if(data.length!==size||createHash('sha256').update(data).digest('hex')!==sha)throw Error('Changed registered source '+n);return JSON.parse(data)});
writeFileSync(resolve(base,config.output),JSON.stringify(result,null,2)+'\n');
