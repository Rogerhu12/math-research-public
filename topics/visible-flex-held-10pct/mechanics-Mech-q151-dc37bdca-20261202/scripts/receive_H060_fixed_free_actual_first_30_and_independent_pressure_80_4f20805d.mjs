import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';

export function receive(reg, runs, docs) {
  const [path, pressure] = docs;
  const s = path['phase_history_status.json'];
  const chronology = path['source_path_progress.json'];
  const partial = Object.values(chronology.partial_measured_field_reads);
  if (Object.keys(chronology.nodes).join(',') !== '0,1,2,3,4,5,6' ||
      s.last_index !== 6 || s.requested_last_index !== 144 ||
      partial.length !== 1 || !partial[0].face || !partial[0].radial_probe || partial[0].angular_probe)
    throw Error('Different accepted chronology or partial source read');
  const states = [5,6].map((index) => {
    const row = path['source_step_00'+index+'.json'];
    const f = index===5 ? path['source_faces_005_source_predecessor.json'] : path['path_objects/'+partial[0].face];
    const axes = index===5 ? f.separate_source_axes : {radial_probe:path['path_objects/'+partial[0].radial_probe]};
    if (row.index !== index || row.selected_seed !== 'source_predecessor' ||
        !row.stationary_on_fine_rule || !row.sampled_stationary_chain_from_declared_anchor ||
        row.actual.source_rule!=='g5t512' || !row.actual.proper_pose || row.actual.projected_inf>2e-5 ||
        f.grid.join(',')!=='96,512' || runs[0].outputs[row.endpoint].sha256!==row.endpoint.split('/').pop().split('.')[0])
      throw Error('Different selected equilibrium at index '+index);
    return {index,angle_deg:row.theta_deg,endpoint:row.endpoint,prior:row.source_predecessor,
            selected_stability:row.selected_spectrum_classification,observed:row.actual,
            common_face_grid:f.grid,face_envelope:f.fine_envelope,peak_coordinates:f.peak_coordinates,
            independent_sources:Object.fromEntries(Object.entries(axes).map(([k,v])=>[k,
              {rule:v.rule,projected_inf:v.projected_inf,stationary:v.stationary,gradient_sha256:v.projected_gradient_sha256}]))};
  });
  if(states[1].prior!==states[0].endpoint || states[1].observed.x_sha256!==s.last.x_sha256 ||
     states[0].selected_stability!=='not_assessed_on_this_ordinary_stationary_field' ||
     states[1].selected_stability!=='resolved_positive') throw Error('Different predecessor or curvature status');
  const p=pressure['field/progress.json'];
  if(p.rule!=='g5t4096'||p.model_contract.allowed[1]!==4197 || p.observed.projected_inf<=2e-5 ||
     p.x_sha256!==p.observed.x_sha256 || runs[1].outputs['field/'+p.file].sha256!==p.state_sha256)
    throw Error('Different pressure correction endpoint');
  const matrix=path['previous_material_H/selected_endpoint.json'];
  if(matrix.accepted_x!==s.last.x_sha256) throw Error('Different saved search matrix owner');
  return {source:reg,chronology:{h_mm:0.6,fixture:'fixed opposing fingertips, free lower pole',
          requested_last_index:144,accepted_indices:Object.keys(chronology.nodes).map(Number),states,
          remaining_at_30_deg:['g5t256 independent angular read'],next_index:7,
          saved_search_matrix:matrix,previous_transport_replay:path['source_transport_actual_pending_gradient.json']},
          independent_80_deg_pressure_field:{h_mm:0.6,allowed_coordinates:4197,source:p.rule,
          checkpoint:p.file,checkpoint_sha256:p.state_sha256,operator:p.observed.operator_identity,
          observation:p.observed,stationary:false,final_stability:null,
          numerical_timing_seconds:pressure['field/search_rule_timing.json'],
          stop:pressure['failure_small.json'].message,scope:'Independent 80-degree pressure-patch iterate.'}};
}

if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href){
  const [registration,taskRoot,out]=process.argv.slice(2);
  const reg=JSON.parse(readFileSync(registration)),runs=[],docs=[];
  const read=(file,n,h)=>{const b=readFileSync(file);if(b.length!==n||createHash('sha256').update(b).digest('hex')!==h)throw Error('Different file '+file);return JSON.parse(b);};
  for(const r of reg){
    const dir=join(taskRoot,r.directory),run=read(join(dir,'run.json'),r.manifest_bytes,r.manifest_sha256);
    if(run.script_sha256!==r.producer||run.case!==r.case||run.source_sha!==r.source||run.run_id!==r.run) throw Error('Different source');
    runs.push(run);const d={};
    for(const [k,v] of Object.entries(r.members)){if(run.outputs[k].sha256!==v.sha256||run.outputs[k].bytes!==v.bytes)throw Error('Different member '+k);d[k]=read(join(dir,'output',k),v.bytes,v.sha256);}
    docs.push(d);
  }
  writeFileSync(out,JSON.stringify(receive(reg,runs,docs),null,2)+'\n');
}
