import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

export function receive(which,desc,run,read) {
  const check=(ok,message)=>{if(!ok)throw Error(message);};
  check(run.run_id===String(desc.run)&&run.source_sha===desc.source_sha&&run.case===desc.case&&run.solver_step==='success','Different physical producer');
  const val=k=>JSON.parse(read(k));
  const link=k=>({path:k,bytes:run.outputs[k].bytes,sha256:run.outputs[k].sha256});
  const short=r=>Object.fromEntries(['x_sha256','d_sha256','projected_inf','proper_pose','constraint_residual','total_potential_J','membrane_J','bending_J','shell_J','contact_J','finger_J','finger_N','finger_travel_mm','finger_area_mm2','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','C_over_C0','projected_C_mm','projected_S_mm','amplitude_ratio'].map(k=>[k,r[k]]));
  const state=(s,base,name)=>{let f=s.final,v=s.last_field;check(f.x_sha256===v.x_sha256&&f.d_sha256===v.d_sha256&&s.terminal_arrays.x_sha256===v.x_sha256&&s.terminal_arrays.d_sha256===v.d_sha256,'Terminal state mismatch');let n=base+name; check(run.outputs[n].sha256===v.state_sha256,'Different terminal file');read(n);return link(n);};
  const spectrum=(s,n,count)=>{const sp=val(n),a=sp.spectrum;check(a.dimension===s.spectrum_head.dimension&&a.dimension===count&&a.sorted_eigenvalues.length===count&&a.sorted_eigenvalues.every((v,i,u)=>Number.isFinite(v)&&(!i||v>=u[i-1])),'Incomplete spectrum');check(a.classification===s.spectrum_head.classification&&a.active_side_lowest===s.spectrum_head.active_side_lowest&&run.outputs[n].sha256===s.spectrum_sha256,'Different terminal spectrum');if(sp.owner)check(sp.owner.x_sha256===s.final.x_sha256&&sp.owner.d_sha256===s.final.d_sha256&&sp.owner.operator===s.final.operator_identity,'Different spectrum owner');return {...s.spectrum_head,source:link(n)};};
  const axes=m=>Object.fromEntries(Object.entries(m).map(([k,v])=>[k,{projected_inf:v.projected_inf,stationary:v.stationary}]));
  const result={fixture:which,archive:desc,producer_script_sha256:run.script_sha256};
  if(which==='H080_compliant_free_out270_M20'){
    const s=val('ritz_summary.json'),depth=val('local_exterior_indentation.json');
    check(s.stage==='complete'&&s.old_M===16&&s.target_M===20&&s.fixed_K===24&&s.fine_full_allowed===2963&&s.old_full_allowed===2387,'Different rich displacement space');
    check(depth.x_sha256===s.final.x_sha256&&depth.finger_travel_sha256===s.final.d_sha256&&s.local_exterior_indentation.sha256===run.outputs['local_exterior_indentation.json'].sha256,'Different exterior geometry');
    return {...result,summary:link('ritz_summary.json'),parent:s.parent,last:state(s,'',s.endpoint),source:short(s.final),source_axes:axes(s.source_axes),original_fine_pad_grid:[96,3072],penalty_N_mm3:128,measured_old_stability:s.old_effective_classification,adjacent_M:s.quantities_adjacent,adjacent_hand:s.hand_adjacent,matched_peak_grid:s.face_comparison_grid,matched_peaks:s.face_adjacent,peak_reading_axes:s.face_sampling,full_spectrum:spectrum(s,'current_soft_spectrum.json',2963),exterior_indentation:{receipt:link('local_exterior_indentation.json'),definition:depth.definition,quadratic_depth:depth.quadratic_depth,measurements:depth.fingers},scope:'One held .8 mm outgoing 270-degree shape, both real moving fingers. The listed strain peaks retain their own M16-to-M20 differences. The two ring radii give separate geometric depth definitions.'};
  }
  const root=val('soft_history_summary.json');
  check(root.frame.complete_allowed===623&&root.frame.free_fingers===2&&root.frame.shell_allowed===621,'Different soft-finger control');
  result.root_summary=link('soft_history_summary.json');result.fields={};
  for(const [name,index] of [['force_candidate',59],['surface_candidate',89]]){
    const b='branches/'+name+'/',summary=b+'branch_summary.json',s=val(summary),h=root.histories[name],m=val(b+'same_grid_physics.json');
    check(s.stage==='complete'&&root.branches[name].summary_sha256===run.outputs[summary].sha256&&s.origin.index===index&&m.actual_x===s.final.x_sha256&&m.actual_d===s.final.d_sha256,'Mismatched chronological field or peak readback');
    result.fields[name]={origin:s.origin,source_summary:link(summary),state:state(s,b,s.last_field.file),previous:short(h.native),fine_initial:short(s.initial_source),fine:short(s.final),source_axes:axes(s.independent_source),true_space:[12,8,'F15'],old_and_new_pad:[[48,1536],[96,3072]],kp_N_mm3:m.base_penalty_N_mm3,independent_peak_grid:m.grid,peak_comparison:m.adjacent,old_peak_read_48_to_96:m.previous_same_field_48_to_96,new_peak_read_48_to_96:m.current_same_field_48_to_96,same_field_kp256_projected_inf:m.same_field_kp256_projected_inf,hand:s.hand,peak_coordinates:s.peak_coordinates,physical:s.native_to_corrected,spectrum:spectrum(s,b+'spectrum.json',623),peak_source:link(b+'same_grid_physics.json')};
  }
  result.scope='Two separately inherited .4 mm soft/free fields; both use true G5 equilibrium, carried real spring displacements and the same shell coordinates. Finer-pad comparisons and unchanged-field doubled-penalty residuals are separate axes.';
  return result;
}

if(process.argv[1]&&fileURLToPath(import.meta.url)===path.resolve(process.argv[1])){
  const [planPath,archiveFolder,out]=process.argv.slice(2);
  if(!out)throw Error('Usage: node receiver.mjs parameters/registration.json archive_folder results/output.json');
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const sha=b=>createHash('sha256').update(b).digest('hex');
  const plan=JSON.parse(fs.readFileSync(planPath));const result={};
  for(const [key,p] of Object.entries(plan)){
    const signed=fs.readFileSync(path.join(root,p.receipt_path)),archive=path.join(archiveFolder,p.artifact_id+'.zip');
    if(sha(signed)!==p.receipt_sha256||fs.statSync(archive).size!==p.zip_bytes||sha(fs.readFileSync(archive))!==p.zip_sha256)throw Error('Wrong physical archive '+key);
    const run=JSON.parse(signed);
    result[key]=receive(key,p,run,name=>{const spec=run.outputs[name];const bytes=execFileSync('unzip',['-p',archive,name],{maxBuffer:spec.bytes+65536});if(bytes.length!==spec.bytes||sha(bytes)!==spec.sha256)throw Error('Different ZIP member '+name);return name.endsWith('.json')?bytes.toString('utf8'):null;});
  }
  fs.writeFileSync(out,JSON.stringify(result,null,2)+'\n');
}
