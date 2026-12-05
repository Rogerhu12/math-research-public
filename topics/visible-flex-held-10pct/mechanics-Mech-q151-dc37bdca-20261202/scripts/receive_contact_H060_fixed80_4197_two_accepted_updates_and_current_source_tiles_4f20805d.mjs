import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';

function receive(p,d) {
  function check(test,label) { if (!test) throw Error(label); }
  const {run,prior,field,previous,received,stop,cache}=d;
  const obs=field.observed,old=previous.observed,c=field.model_contract;
  const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  check(run.run_id===p.current.run && prior.run_id===p.predecessor.run &&
    run.case===p.current.case && prior.case===p.predecessor.case && run.solver_step==='failure' &&
    stop.error==='TimeoutError' && stop.trace.includes('actual_tiles.npz') &&
    run.script_sha256===prior.script_sha256 && run.job.script===prior.job.script &&
    eq(c,previous.model_contract) && c.history_index===16 && c.h===.6 &&
    eq(c.coordinates,[4191,4203]) && eq(c.allowed,[4185,4197]) && eq(c.contact,[96,3072,256]) &&
    c.source===field.rule && field.rule==='g5t4096' && eq(previous.origin,field.origin),
    'Different physical source or budget endpoint');
  check(received.run===prior.run_id && received.x===old.x_sha256 && received.d===old.d_sha256 &&
    received.endpoint===previous.state_sha256 && received.operator===old.operator_identity &&
    received.restored_source_tiles===4436 &&
    prior.outputs['field/saved_g5_'+received.x+'.npz'].npy_raw_payload_sha256['gradient.npy']===received.true_shell_gradient &&
    obs.operator_identity===old.operator_identity && obs.x_sha256===field.x_sha256 &&
    obs.d_sha256===field.d_sha256 && obs.d_sha256===old.d_sha256 && obs.proper_pose &&
    obs.constraint_residual<1e-7 && obs.projected_inf>2e-5 && obs.projected_inf<old.projected_inf &&
    obs.total_potential_J<old.total_potential_J && Math.abs(obs.shell_J-obs.membrane_J-obs.bending_J)<1e-14 &&
    Math.abs(obs.total_potential_J-obs.shell_J-obs.finger_J-obs.contact_J)<1e-14,
    'Different accepted numerical updates, source, energy or force');
  const events=[field.previous,field.state_sha256];
  const states=events.map(sha=>{
    const ref=run.outputs['field/states/'+sha+'.npz'];
    check(ref.sha256===sha && ref.npy_raw_payload_sha256['d.npy']===field.d_sha256,'Different field archive');
    return {npz_sha256:sha,x_sha256:ref.npy_raw_payload_sha256['x.npy']};
  });
  check(states[0].x_sha256!==old.x_sha256 && states[1].x_sha256===field.x_sha256 &&
        states[0].x_sha256!==states[1].x_sha256,'Wrong actual accepted state files');
  const group=x=>'field/joint_trials_'+x+'/';
  const finished=group(old.x_sha256),active=group(field.x_sha256);
  const candidates=run.outputs[active+'candidates.npz'],partial=run.outputs[active+'actual_tiles.npz'];
  check(run.outputs[finished+'candidates.npz'].sha256===prior.outputs[finished+'candidates.npz'].sha256 &&
        run.outputs[finished+'actual_tiles.npz'].sha256!==prior.outputs[finished+'actual_tiles.npz'].sha256 &&
        candidates.npy_raw_payload_sha256['parents.npy']===run.outputs[finished+'candidates.npz'].npy_raw_payload_sha256['parents.npy'] &&
        ['U.npy','G.npy','metadata.npy','area.npy','lo.npy','hi.npy','valid.npy'].every(k=>partial.npy_raw_payload_sha256[k]) &&
        run.outputs['field/search_rule_timing.json'].sha256===prior.outputs['field/search_rule_timing.json'].sha256,
        'Different shared numerical source arrays or previous execution timing');
  const summary=v=>({x:v.x_sha256,d:v.d_sha256,projected_inf:v.projected_inf,projected_l2:v.projected_l2,
    membrane_J:v.membrane_J,bending_J:v.bending_J,shell_J:v.shell_J,contact_J:v.contact_J,
    finger_spring_J:v.finger_J,total_potential_J:v.total_potential_J,
    opening_reactions_per_finger_N:v.finger_N,upper_drive_torque_Nm:v.upper_drive_torque_Nm,
    lower_drive_torque_Nm:v.lower_drive_torque_Nm,finger_travel_mm:v.finger_travel_mm,
    finger_contact_area_mm2:v.finger_area_mm2,C_over_C0:v.C_over_C0,amplitude_ratio:v.amplitude_ratio,
    source_strain_extrema:v.quadrature_strain_extrema});
  const stat=cache.g5t4096;
  return {configuration:{h_mm:.6,gap:'fixed',lower_end:'free',outgoing_degrees:80,native_history_index:16,
      physical_coefficients:4203,allowed_coordinates:4197,independent_springs:0,
      contact:c.contact,source:c.source,operator:obs.operator_identity,allowed_frame:c.shell_allowed_sha256,
      coordinate_rows:c.pose_rows_sha256},prior:summary(old),last_accepted_iterate:summary(obs),
    intervening_and_final_states:states,material_gradient:run.outputs['field/saved_g5_'+field.x_sha256+'.npz'],
    source_arrays:{completed_previous_group:run.outputs[finished+'actual_tiles.npz'],current_vectors:candidates,
      incomplete_current_group:partial,cursor:'The exact saved integer is inside the registered NPZ metadata.'},
    source_geometry_cache:{misses:stat.misses,hits:stat.hits,stored_tiles:stat.stored,
      stored_compressed_bytes:stat.compressed_bytes,compressed_bytes_read:stat.bytes_read},
    stationarity_gate:2.e-5,stationary:false,spectrum:null,new_independent_sources:null,
    effective_per_finger_result_at_equilibrium:null,classification:'numerical continuation at the computation budget',
    scope:'The two accepted search updates decrease the true G5/4096 potential at this fixed control. The latest projected force still exceeds the source threshold. These values belong to the independent outgoing 80-degree refinement. No chronological prefix is advanced by this record. The earlier timing file has the same hash in both manifests.',
    original_archives:{previous:p.predecessor,current:p.current},new_physical_evaluations:0};
}

const base=process.argv[2]||'.';
const p=JSON.parse(fs.readFileSync(path.join(base,'parameters/contact_H060_fixed80_4197_two_accepted_updates_and_current_source_tiles_4f20805d.json'),'utf8'));
const inputs={};
for (const [k,v] of Object.entries(p.sources)) {
  const local=path.join(base,v.path);
  const bytes=fs.existsSync(local) ? fs.readFileSync(local) :
    execFileSync('git',['show',v.publication+':./'+v.path],{cwd:base,maxBuffer:100000});
  if (bytes.length!==v.bytes || createHash('sha256').update(bytes).digest('hex')!==v.sha256)
    throw Error('Changed '+v.path);
  inputs[k]=JSON.parse(bytes.toString('utf8'));
}
process.stdout.write(JSON.stringify(receive(p,inputs),null,2)+'\n');
