import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
export function collect(p,docs) {
  const ok=(v,m)=>{if(!v)throw Error(m);};
  const find=s=>{const key=Object.keys(docs).find(k=>k.endsWith(s));ok(key,'Missing original '+s);return docs[key];};
  const manifest=find('/run.json'), summary=find('/angular_summary.json'), terminal=find('/field/terminal.json');
  const progress=find('/field/progress.json'), initial=find('/initial2048.json'), failure=find('/failure_small.json');
  ok(manifest.run_id===p.run_id&&manifest.case===p.case&&manifest.source_sha===p.source_commit&&
     manifest.script_sha256===p.producer_script_sha256&&manifest.solver_step==='failure','Different original producer');
  for(const [path,expected] of Object.entries(p.files)) {
    if(path.endsWith('/run.json'))continue;
    const member=path.split('/output/')[1],actual=manifest.outputs[member];
    ok(actual&&actual.bytes===expected.bytes&&actual.sha256===expected.sha256,'Different original ZIP member '+member);
  }
  ok(!manifest.outputs['field/spectrum.json']&&failure.type==='TimeoutError'&&
     failure.traceback.includes('ctrl.spectrum')&&failure.traceback.includes('tangent'),'Different unfinished operation');
  ok(terminal.stage==='accepted source, independent rules and peaks'&&terminal.full_allowed===p.allowed_dimension&&
     terminal.operator===p.operator&&terminal.final.x_sha256===p.terminal_x&&terminal.final.d_sha256===p.zero_finger_d&&
     terminal.endpoint_sha256===progress.state_sha256&&progress.x_sha256===p.terminal_x&&progress.d_sha256===p.zero_finger_d&&
     JSON.stringify(terminal.final)===JSON.stringify(progress.observed),'Different actual terminal or checkpoint');
  const final=terminal.final;
  const gate=o=>o.proper_pose&&o.constraint_residual<1e-7&&o.projected_inf<=p.stationarity_gate&&
      o.x_sha256===p.terminal_x&&o.d_sha256===p.zero_finger_d&&o.operator_identity===p.operator;
  ok(gate(final)&&final.source_rule==='g5t2048'&&final.finger_travel_mm.every(x=>x===0),'Terminal source or fixed gap differs');
  ok(terminal.face.radial.passes&&terminal.face.angular.passes&&
     terminal.face.radial.failed.length===0&&terminal.face.angular.failed.length===0,'Face sampling not accepted');
  const metrics=o=>({...Object.fromEntries(['membrane_J','bending_J','shell_J','contact_J','total_potential_J','drive_torque_Nm',
       'upper_drive_torque_Nm','lower_drive_torque_Nm','C_over_C0','amplitude_ratio','projected_S_mm'].map(k=>[k,o[k]])),
       ...o.quadrature_strain_extrema,
       ...Object.fromEntries(o.finger_N.map((v,i)=>['finger_opening_N_'+i,v])),
       ...Object.fromEntries(o.finger_area_mm2.map((v,i)=>['active_area_mm2_'+i,v]))});
  const compare=(a,b)=>Object.fromEntries(Object.entries(metrics(b)).map(([k,fine])=>{
      const coarse=metrics(a)[k],absolute=Math.abs(fine-coarse);
      return [k,{coarse,fine,absolute,relative_to_fine:fine===0?(absolute===0?0:null):absolute/Math.abs(fine)}];}));
  const maxRelative=c=>Math.max(...Object.values(c).map(v=>v.relative_to_fine??0));
  const axes={};
  for(const name of ['g3t2048','g5t4096']) {
    const v=terminal.source_axes[name];ok(v&&v.stationary&&gate(v.actual)&&v.actual.source_rule===name,'Different independent source');
    const comparison=compare(v.actual,final);
    axes[name]={actual:v.actual,shell_gradient:v.shell_gradient,
      comparison_to_same_field_2048:comparison,maximum_relative_difference:maxRelative(comparison),
      original_comparison_metric_count:Object.keys(v.source_difference_at_final).length,
      original_comparison_maximum_relative_difference:Math.max(...Object.values(v.source_difference_at_final).map(q=>q.relative_to_fine)),
      all_nonzero_responses_within_two_percent:maxRelative(comparison)<=p.adjacent_relative_gate};
  }
  const old=summary.parent_1024;
  ok(old.source_rule==='g5t1024'&&old.proper_pose&&old.projected_inf<=p.stationarity_gate&&
     old.constraint_residual<1e-7&&old.d_sha256===p.zero_finger_d&&
     terminal.initial.x_sha256===old.x_sha256&&summary.initial_2048.x_sha256===old.x_sha256,'Different original 1024 equilibrium');
  const adjacent=compare(old,final);
  const faceMax=x=>Math.max(...Object.values(x.items).map(v=>v.relative_to_fine));
  const f=terminal.face.envelope;
  return {schema:'q151-measured-held-terminal-before-deformed-spectrum-v1',original: {
      run_id:p.run_id,job_id:p.job_id,case:p.case,source_commit:p.source_commit,publication_ref:p.publication_ref,
      archive:p.archive,input_files:p.files},fixture:{h_mm:.8,theta_deg:310,direction:'decreasing',
      finger_gap:'fixed at original short-axis width',pole_end:'synchronous',allowed_directions:p.allowed_dimension,
      coefficient_dimension:p.coefficient_dimension,operator:p.operator},
    measured_terminal:{endpoint:terminal.endpoint,endpoint_sha256:terminal.endpoint_sha256,
      full_field:final,gradient_arrays:terminal.gradient_arrays,proper_pose:true,source_stationarity_pass:true},
    original_1024_equilibrium:old,adjacent_relaxed_angular_sources:{comparison:adjacent,
      maximum_relative_difference:maxRelative(adjacent),all_nonzero_responses_within_two_percent:maxRelative(adjacent)<=p.adjacent_relative_gate},
    same_field_source_checks:axes,
    independent_face_sampling:{grid:terminal.face.grid,envelope:f,coordinates:terminal.face.coordinates,
      radial:terminal.face.radial,angular:terminal.face.angular,
      maximum_radial_relative_difference:faceMax(terminal.face.radial),maximum_angular_relative_difference:faceMax(terminal.face.angular),
      maximum_absolute_surface_principal_strain:Math.max(f.exterior_max_abs_strain,f.interior_max_abs_strain)},
    measured_hand:terminal.hand,finger_vectors:terminal.finger_vectors,
    unfinished:{operation:'Deformed material tangent and complete allowed spectrum at this exact final field',
      original_failure_type:failure.type,original_message:failure.message,spectrum_file_present:false,
      full_space_stability_classification:null,full_displacement_space_convergence_verified:false,
      complete_first_cycle_verified:false},
    scope:'One actual returning 310-degree field in the registered retained space. Same-field source and face checks pass, and the 1024/2048 equilibria are compared directly. The accepted state and reads are reused. A missing deformed spectrum is not replaced by the initial or search matrix. Face-sampling energies are auxiliary observations; shell energy in measured_terminal uses the actual G5/2048 source.',
    new_equilibria:0,new_shell_integrations:0};
}

const base=process.argv[2]||'.';
const p=JSON.parse(fs.readFileSync(path.join(base,'parameters/H080_fixed_sync_return310_actual2048_stationary_before_spectrum_4f20805d.json'),'utf8'));
const docs={};
for(const [file,want] of Object.entries(p.files)){
 const data=fs.readFileSync(path.join(base,file));
 if(data.length!==want.bytes||createHash('sha256').update(data).digest('hex')!==want.sha256)throw Error('Original source mismatch '+file);
 docs[file]=JSON.parse(data);
}
process.stdout.write(JSON.stringify(collect(p,docs),null,2)+'\n');
