import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';

function receive(r,rr,s,p,extra) {
  const check=(v,msg)=>{if(!v)throw Error(msg);};
  check(rr.run_id===r.run&&rr.case===r.case&&rr.source_sha===r.source_sha&&rr.script_sha256===r.producer_sha256&&
        rr.outputs['progress.json'].sha256===r.progress_sha256&&rr.outputs['ritz_summary.json'].sha256===r.summary_sha256&&
        rr.outputs[p.file].sha256===p.state_sha256&&s.parent.index===r.index&&s.parent.direction==='decreasing'&&
        s.parent.theta_deg===r.theta_deg&&s.last_field.state_sha256===p.state_sha256&&s.producer_sha256===r.producer_sha256,
        'Wrong signed numerical history');
  if(r.index===82){
    const obs=s.final,spec=extra.spectrum,ds=spec.sorted_eigenvalues;
    check(rr.solver_step==='success'&&s.stage==='complete'&&s.spectrum_sha256===rr.outputs[r.additional].sha256&&
      s.spectrum_head.dimension===spec.dimension&&ds.length===1808&&ds[0]===s.spectrum_head.active_side_lowest&&
      ds.every((v,i)=>Number.isFinite(v)&&(!i||ds[i-1]<=v))&&p.x_sha256===obs.x_sha256&&
      p.d_sha256===obs.d_sha256&&obs.proper_pose&&obs.projected_inf<=2e-5&&s.fixed_K===24&&s.old_M===8&&s.target_M===12&&
      Math.abs(obs.upper_drive_torque_Nm+obs.lower_drive_torque_Nm-obs.drive_torque_Nm)<1e-12,
      'Wrong synchronous fixed return or full spectrum');
    const essential=['finger_N_0','finger_N_1','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','membrane_J','bending_J','shell_J','total_potential_J','amplitude_ratio'];
    const peaks=['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain'];
    const selected=(v,ks)=>Object.fromEntries(ks.map(k=>[k,v[k]]));
    return {source:r,space:'K24/M8 to K24/M12, same F15 and fixed/synchronous seven physical control rows',
      physical_ritz_coordinates:1815,allowed:1808,inclusion:s.inclusion,stationary:obs,
      complete_spectrum:s.spectrum_head,pad_contact:s.current_hand.fingers,same_space_reactions:s.zero_extension_control_torques_Nm,
      measured_adjacent:selected(s.quantities_adjacent,essential),common_face_grid:s.face_comparison_grid,
      matched_face_changes:selected(s.face_adjacent,peaks),face_grid_failed:{radial:s.face_sampling.radial.failed,angular:s.face_sampling.angular.failed},
      source_axes:Object.fromEntries(Object.entries(s.source_axes).map(([k,y])=>[k,{projected_inf:y.projected_inf,stationary:y.stationary}])),
      finer_pad:s.same_field_finer_pad,scope:'Independent source and face reads apply to this held return state. Both the shell azimuthal comparison and the same-field finer pad residual are unresolved.'};
  }
  check(r.index===85&&rr.solver_step==='failure'&&extra.type==='TimeoutError'&&s.target_K===20&&s.old_K===16&&
    p.rule==='g3t256'&&p.observed.projected_inf>2e-5&&p.observed.proper_pose&&
    !Object.hasOwn(s,'endpoint')&&!Object.hasOwn(s,'spectrum_head')&&s.target_frame_identity.W_sha256===p.model_contract.W_sha256,
    'Unexpected partial status or physical coordinate frame');
  return {source:r,space:'K16 to K20 on 96 by 3072 pads, M8 and F15, two independently moving fingers at 1 N/mm',
    dimension:s.fine_full_allowed,source_parent:s.parent,initial_G5:s.initial.actual,retained_gradient_inf:s.initial.retained_full_system_inf,
    added_direction_inf:s.initial.added_shell_residual_inf,progress:{path:p.file,state_sha256:p.state_sha256,x_sha256:p.x_sha256,d_sha256:p.d_sha256,rule:p.rule,observed:p.observed},
    error:extra,reference_frame:s.target_frame_identity,completed_fine_equilibria:0,
    scope:'A signed G3 iterate from the returning 295-degree path. Fine stationarity, branch classification and final quantities remain open.'};
}
const home=resolve(dirname(fileURLToPath(import.meta.url)),'..');
if(process.argv.length<4)throw Error('Expected plan and output JSON paths');
const plan=JSON.parse(readFileSync(process.argv[2]));
const out={};
for(const [key,r] of Object.entries(plan)){
  function read(path,sha){const b=readFileSync(resolve(home,r.directory,path));if(createHash('sha256').update(b).digest('hex')!==sha)throw Error('Changed source '+path);return JSON.parse(b);}
  const rr=read('run.json',r.receipt_sha256);
  out[key]=receive(r,rr,...['ritz_summary.json','progress.json',r.additional].map(name=>read('output/'+name,rr.outputs[name].sha256)));
}
writeFileSync(process.argv[3],JSON.stringify(out,null,2)+'\n');
