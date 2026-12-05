import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';

export function receive(reg, runs, docs) {
  const [history, pressure] = docs;
  const pointer=history['source_path_progress.json'], status=history['phase_history_status.json'];
  const indices=Object.keys(pointer.nodes).map(Number);
  if(indices.join(',')!=='0,1,2,3,4,5,6,7,8'||status.last_index!==8||status.requested_last_index!==144||
     history['failure_small.json'].type!=='TimeoutError'||!history['source_transport_actual_pending_gradient.json'].passed)
    throw Error('Different temporal range or transport owner');
  const face=history['source_faces_006_source_predecessor.json'];
  const points=[7,8].map(i=>{
    const row=history['source_step_00'+i+'.json'],v=row.actual;
    const cand=pointer.candidates[i+'/source_predecessor'],earlier=pointer.candidates[(i-1)+'/source_predecessor'];
    if(!cand.completed||!row.sampled_stationary_chain_from_declared_anchor||!row.stationary_on_fine_rule||
       v.source_rule!=='g5t512'||!v.proper_pose||v.projected_inf>2e-5||row.theta_deg!==5*i||
       pointer.nodes[i].selected!=='source_predecessor'||row.source_predecessor!=='path_objects/'+earlier.state||
       row.endpoint!=='path_objects/'+cand.state||runs[0].outputs[row.endpoint].sha256!==cand.state.split('.')[0]||
       v.x_sha256!==cand.x_sha256||v.d_sha256!==cand.d_sha256||v.operator_identity!==cand.operator_identity||
       row.selected_spectrum_classification!=='not_assessed_on_this_ordinary_stationary_field')throw Error('Different true accepted predecessor at '+i);
    return {index:i,theta_deg:row.theta_deg,predecessor:row.source_predecessor,endpoint:row.endpoint,
      selected_stability:row.selected_spectrum_classification,observed:v};
  });
  const phase=pointer.candidates['9/source_predecessor'],matrix=history['previous_material_H/selected_endpoint.json'];
  const current='path_objects/'+pointer.same_field_material.g5t512[phase.x_sha256];
  if(phase.completed||phase.seed_x!==points[1].observed.x_sha256||phase.x_sha256!==matrix.accepted_x||
     matrix.source_control!==phase.operator_identity||matrix.linearization_x!==phase.x_sha256||
     runs[0].outputs['previous_material_H/last_shell_H.json'].sha256!==matrix.pointer_sha256||
     status.last.x_sha256!==points[1].observed.x_sha256||face.index!==6||
     !Object.values(face.separate_source_axes).every(a=>a.stationary&&a.complete_gradient_dimension===4125)||
     face.grid.join(',')!=='96,512')throw Error('Different partial 45-degree search or completed 30-degree read');
  const cache=history['phase_sample_cache_stats.json'].g5t512;
  const ptr=pressure['field/progress.json'],source=pressure['received_search_start.json'];
  const dir='field/joint_trials_'+ptr.x_sha256+'/';
  const accu=runs[1].outputs[dir+'actual_tiles.npz'],cand=runs[1].outputs[dir+'candidates.npz'];
  if(pressure['failure_small.json'].error!=='TimeoutError'||ptr.rule!=='g5t4096'||ptr.model_contract.allowed[1]!==4197||
     ptr.x_sha256!==source.x||ptr.d_sha256!==source.d||ptr.state_sha256!==source.endpoint||source.restored_source_tiles!==4436||
     ptr.observed.projected_inf<=2e-5||runs[1].outputs['field/'+ptr.file].sha256!==ptr.state_sha256||
     accu.npy_raw_payload_sha256['valid.npy']!=='377a23f52c6b357696238c3318f677a082dd3430bb6691042bd550a5cda28ebb'||
     !cand.npy_raw_payload_sha256['vectors.npy']||!accu.npy_raw_payload_sha256['G.npy'])throw Error('Different shared trial accumulator or true source root');
  const perf=pressure['fixed_source_cache.json'].g5t4096;
  return {sources:reg,held_from_natural_A:{h_mm:.6,fixture:'fixed fingertips / free lower pole',allowed:4125,
    accepted_indices:indices,requested_return_index:144,completed_30_degree_read:{x:face.x_sha256,grid:face.grid,
      both_axes:Object.fromEntries(Object.entries(face.separate_source_axes).map(([key,a])=>[key,{rule:a.rule,projected_inf:a.projected_inf,
        stationary:a.stationary,gradient_sha256:a.projected_gradient_sha256,above_two_percent:a.quantities.above_two_percent}])),
      face_peaks:face.fine_envelope},new_accepted_fields:points,
    pending_45_degrees:{completed:false,source_predecessor:points[1].endpoint,field:phase,stored_G5_shell_gradient:current,
      shell_gradient_raw_sha256:runs[0].outputs[current].npy_raw_payload_sha256['gradient.npy'],saved_search_matrix:matrix},
    fine_rule_transport:Object.fromEntries(['original_tiles','builds','build_s','mapped_tiles','mapped_hits','logical_mapped_bytes_returned',
      'mapped_read_setup_s','compressed_tiles','compressed_hits','compressed_bytes_read','compressed_read_s'].map(q=>[q,cache[q]]))},
    separate_80_degree_pressure_anchor:{h_mm:.6,index:16,allowed:4197,source_rule:'g5t4096',source_endpoint:ptr.state_sha256,
      x:ptr.x_sha256,d:ptr.d_sha256,actual_remaining_projected_inf:ptr.observed.projected_inf,actual:ptr.observed,
      candidate_directions:cand,cumulative_true_tiles:accu,source_cache:{hits:perf.hits,misses:perf.misses,stored:perf.stored},
      restored_initial_phase_work_tiles:source.restored_source_tiles,trial_count:5,updated_equilibrium:false,
      scope:'The five trial fields retain joint partial material sums. The verified metadata inside actual_tiles.npz selects the first unconsumed tile; the five true energies and gradients must finish before selection.'}};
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
