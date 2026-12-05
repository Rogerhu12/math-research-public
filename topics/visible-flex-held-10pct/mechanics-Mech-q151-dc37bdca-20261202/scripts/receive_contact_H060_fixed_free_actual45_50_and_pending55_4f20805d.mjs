import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';
export function receive(r,run,docs) {
  const ptr=docs['source_path_progress.json'],status=docs['phase_history_status.json'],release=docs['phase_release_candidates.json'],elig=release.parents['9'];
  const ch=(i)=>ptr.candidates[i+'/'+ptr.nodes[i].selected];
  const require=(ok,reason)=>{if(!ok)throw Error(reason)};
  require(run.case===r.case &&
       run.run_id===r.run &&
       run.source_sha===r.source_commit &&
       run.script_sha256===r.producer_sha256 &&
       run.solver_step==='failure' &&
       docs['failure_small.json'].type==='TimeoutError','Different actual execution');
  require(status.last_index===10 &&
       status.requested_last_index===144 &&
       status.completed_explicitly.join(',')==='9,10' &&
       Object.keys(ptr.nodes).map(Number).join(',')==='0,1,2,3,4,5,6,7,8,9,10','Different held range');
  const states=[9,10].map(i=> {
    const row=docs['source_step_'+String(i).padStart(3,'0')+'.json'],cand=ch(i),v=row.actual;
  require(cand.completed &&
       cand.seed_x===ch(i-1).x_sha256 &&
       row.source_predecessor==='path_objects/'+ch(i-1).state &&
       row.endpoint==='path_objects/'+cand.state &&
       row.operator_identity===cand.operator_identity &&
       row.stationary_on_fine_rule &&
       v.source_rule==='g5t512' &&
       v.proper_pose &&
       v.projected_inf<=2e-5 &&
       v.x_sha256===cand.x_sha256 &&
       v.d_sha256===cand.d_sha256 &&
       row.theta_deg===i*5 &&
       run.outputs[row.endpoint].sha256===cand.state.split('.')[0],'Different held predecessor');
  return {index:i,
      theta_deg:row.theta_deg,
      endpoint:row.endpoint,
      source_predecessor:row.source_predecessor,
      selected_stability:row.selected_spectrum_classification,
      observed:v}
  });
  const faces=[7,8,9].map(i=> {
    const f=docs['source_faces_'+String(i).padStart(3,'0')+'_source_predecessor.json'],a=f.separate_source_axes;
  require(f.index===i &&
       f.x_sha256===ch(i).x_sha256 &&
       f.d_sha256===ch(i).d_sha256 &&
       f.operator_identity===ch(i).operator_identity &&
       f.grid.join(',')==='96,512' &&
       a.radial_probe.rule==='g3t512' &&
       a.angular_probe.rule==='g5t256' &&
       Object.values(a).every(q=>q.complete_gradient_dimension===4125 &&
       q.stationary),'Different independent read');
  return {index:i,
      theta_deg:5*i,
      x:f.x_sha256,
      grid:f.grid,
      independent_rules:Object.fromEntries(Object.entries(a).map(([k,q])=>[k,{rule:q.rule,
      projected_inf:q.projected_inf,
      stationary:q.stationary,
      above_two_percent:q.quantities.above_two_percent,gradient_sha256:q.projected_gradient_sha256}])),
      fine_envelope:f.fine_envelope,
      material_family_fit:f.physical_fingers.fit,
      fingers:f.physical_fingers.fingers,
      radial_and_angular_face_sampling:f.face_sampling}
  });
  const v=ptr.candidates['11/source_predecessor'],h=docs['previous_material_H/last_shell_H.json'],edge=docs['previous_material_H/selected_endpoint.json'],g='path_objects/'+ptr.same_field_material.g5t512[v.x_sha256];
  require(!v.completed &&
       v.seed_x===states[1].observed.x_sha256 &&
       edge.accepted_x===v.x_sha256 &&
       h.meta.source_control===edge.source_control &&
       edge.source_control===v.operator_identity &&
       edge.pointer_sha256===r.members['previous_material_H/last_shell_H.json'].sha256 &&
       edge.linearization_x===h.meta.linearization_x &&
       edge.linearization_x!==v.x_sha256 &&
       h.matrix_sha256===edge.matrix_sha256 &&
       h.meta.owner.shape.join(',')==='4131,4125' &&
       h.chunks.length===33 &&
       h.chunks.every(c=>run.outputs['previous_material_H/'+c.file].sha256===c.file_sha256),'Different advanced iterate or local search matrix');
  require(!release.first_loading_cycle_complete &&
       elig.endpoint===states[0].endpoint &&
       elig.node.detail===ptr.nodes['9'].detail &&
       elig.requested_hands.join(',')==='waist,polar' &&
       Object.keys(release.parents).length===1,'Different release parent');
  const cache=docs['phase_sample_cache_stats.json'].g5t512;
  require(docs['source_transport_actual_pending_gradient.json'].passed &&
       cache.mapped_tiles===cache.original_tiles &&
       cache.original_tiles===2218,'Different high-rule tile coverage');
  return {source:r,
      wall_mm:.6,
      fixture:'fixed fingertips and freely rotating lower pole',
      shell_coordinates:4131,
      admissible_directions:4125,
      accepted_indices:[0,1,2,3,4,5,6,7,8,9,10],
      requested_return_index:144,
      accepted_fields:states,
      independent_field_reads:faces,pending_55_degrees:{candidate:v,
      gradient_member:g,
      raw_shell_gradient:run.outputs[g].npy_raw_payload_sha256['gradient.npy'],
      retained_matrix:edge,
      original_HVP_relative:h.meta.original_HVP_check,
      row_chunks:h.chunks.length,
      scope:'The old tangent belongs to the indicated linearization in this 55-degree control and is a search approximation at the last iterate.'},
      release_registration:release,
      unfinished_independent_read_indices:[10],
      source_timing:Object.fromEntries(['original_tiles','mapped_tiles','builds','build_s','mapped_hits','logical_mapped_bytes_returned','mapped_read_setup_s','mapped_write_verify_s','compressed_hits','compressed_bytes_read','compressed_read_s','compressed_write_s'].map(k=>[k,cache[k]]))
  };
}
if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href){
 const [registration,base,destination]=process.argv.slice(2);const r=JSON.parse(readFileSync(registration));
 const read=(name,n,h)=>{const b=readFileSync(join(base,r.directory,name));if(b.length!==n||createHash('sha256').update(b).digest('hex')!==h)throw Error('Different source '+name);return JSON.parse(b)};
 const manifest=read('run.json',r.manifest_bytes,r.manifest_sha256),docs={};
 for(const [k,m] of Object.entries(r.members)){if(manifest.outputs[k].sha256!==m.sha256||manifest.outputs[k].bytes!==m.bytes)throw Error('Different registered member '+k);docs[k]=read('output/'+k,m.bytes,m.sha256)}
 writeFileSync(destination,JSON.stringify(receive(r,manifest,docs),null,2)+'\n');
}
