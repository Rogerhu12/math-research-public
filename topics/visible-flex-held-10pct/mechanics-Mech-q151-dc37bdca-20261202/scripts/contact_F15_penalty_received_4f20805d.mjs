import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';

export function receive(runText,summaryText,parentText,artifact,hash){
 const run=JSON.parse(runText),s=JSON.parse(summaryText),p=JSON.parse(parentText);
 assert.equal(hash(parentText),'909fefb87613519062d8724b94e8d434ba7cd103004a8f9fb0e77ff5ebc5a4a3');
 assert.equal(run.script_sha256,'966ab46a560998e9aa6e11bb510d8883a5d198b0dce027a51a7a592e2180f4ce');
 assert.equal(run.solver_step,'success');assert.equal(s.stage,'complete');
 assert.equal(run.outputs['penalty_summary.json'].sha256,hash(summaryText));
 assert.equal(run.outputs['penalty_result.json'].sha256,s.detailed_sha256);
 assert.equal(artifact.name,'q151-extension-'+run.run_id+'-'+run.attempt+'-'+run.case);
 assert.equal(s.source.x_sha256,p.x_sha256);assert.equal(s.source.zip_sha256,p.zip_sha256);
 assert.equal(s.frame.parent_W_sha256,p.W_sha256);
 const at=(name)=>run.job.args[run.job.args.indexOf(name)+1];
 assert.equal(at('--penalty'),'256');assert.equal(s.unchanged_material_contact.radial,96);assert.equal(s.unchanged_material_contact.angular,3072);
 assert.equal(s.unchanged_material_contact.prior_penalty,128);assert.equal(s.unchanged_material_contact.new_penalty,256);
 assert.equal(s.unchanged_material_contact.original_prediction.full_projected_inf,p.observed_doubled_penalty_residual);
 const f=s.final;
 assert.ok(f.proper_pose && f.constraint_residual<1e-7 && f.projected_inf<=2e-5);
 const endpoint=run.outputs[s.endpoint];
 assert.equal(endpoint.npy_raw_payload_sha256['x.npy'],f.x_sha256);
 assert.equal(f.x_sha256,s.terminal_gradient_arrays.x_sha256);
 for(const info of Object.values(s.terminal_gradient_arrays.files)){
    assert.equal(run.outputs[info.path].sha256,info.npz_sha256);
    assert.equal(run.outputs[info.path].npy_raw_payload_sha256['values.npy'],info.raw_sha256);
 }
 function group(entries,keys){
   const d={};for(const k of keys){
    const row=entries[k];assert.ok(row&&Number.isFinite(row.fine)&&Number.isFinite(row.coarse),k);
    const abs=Math.abs(row.fine-row.coarse),rel=row.fine!==0?abs/Math.abs(row.fine):null;
    if(rel===null)assert.equal(row.relative_to_fine,null);
    else assert.ok(Math.abs(row.relative_to_fine-rel)<1.e-12*Math.max(1,rel));
    d[k]={coarse:row.coarse,fine:row.fine,absolute_difference:abs,relative_to_fine:rel};
   }
   return {items:d,above_two_percent:keys.filter(k=>d[k].relative_to_fine!==null&&d[k].relative_to_fine>.02),
    zero_fine_denominator:keys.filter(k=>d[k].relative_to_fine===null)};
 }
 const shapes=group(s.shape_and_energy_changes,['membrane_J','bending_J','shell_J','total_potential_J','drive_torque_Nm','finger_N_0','finger_N_1','C_over_C0','amplitude_ratio']);
 const faces=group(s.between_equilibria_face_values,['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain']);
 const vm=group(s.between_equilibria_face_values,['exterior_von_mises_MPa','interior_von_mises_MPa','surface_von_mises_MPa']);
 const area=group(s.two_equilibria_hand_changes,['plus_active_area_mm2','minus_active_area_mm2']);
 const indent=group(s.two_equilibria_hand_changes,['plus_inward_from_fitted_family_mm','minus_inward_from_fitted_family_mm']);
 const centerNormal=group(s.two_equilibria_hand_changes,['plus_outward_center_force_N','minus_outward_center_force_N','plus_pressure_normal_force_N','minus_pressure_normal_force_N']);
 const numerical=group(s.two_equilibria_hand_changes,['contact_J','plus_peak_overlap_mm','minus_peak_overlap_mm']);
 return {schema:'q151-held-actual-fixed-grid-penalty-comparison-v1',source:{run:run.run_id,commit:run.source_sha,case:run.case,
  job:artifact.job_id,artifact_id:artifact.id,zip_bytes:artifact.size_in_bytes,zip_sha256:artifact.digest.slice(7),
  official_sha256:hash(runText),summary_sha256:hash(summaryText),detailed_sha256:s.detailed_sha256,driver_sha256:run.script_sha256},
  signed_80deg_parent:p,endpoint:s.endpoint,endpoint_sha256:endpoint.sha256,physical:f,new_equilibria:s.new_equilibria,
  original_known_gradient_to_refined:s.initial_residual,actual_terminal_gradient:s.terminal_gradient_arrays,
  same_material_grid:[96,3072],finger_radius_mm:10,coarse_penalty_N_per_mm3:128,fine_penalty_N_per_mm3:256,
  same_field_observations:s.same_field_hand_changes,nearby_equilibria_shapes:shapes,nearby_equilibria_shell_faces:faces,
  measured_finger_contact_area:area,measured_fitted_material_family_indentation:indent,center_and_surface_normal_force_sums:centerNormal,
  numerical_overlap_and_penalty_energy:numerical,additional_VM:vm,
  independent_source:s.independent_source,independent_sampling:s.physical_sampling,spectrum:s.spectrum,
  spectral_perturbation_if_used:s.spectral_bound??null,
  measured_fixed_field_double_penalty:s.twice_penalty_on_final_fixed_field,
  scope:'Two actual held equilibria on the same fine material finger grid at 80 degrees. Penalty energy and finite overlap are numerical quantities. Finger indentation is measured against the fitted material family. The 512 penalty test is fixed-field only.'};
}

if(process.argv[2]){
 const [official,summary,parent,artifact,out]=process.argv.slice(2);
 const read=p=>fs.readFileSync(p,'utf8');
 const result=receive(read(official),read(summary),read(parent),JSON.parse(read(artifact)),s=>createHash('sha256').update(s).digest('hex'));
 fs.writeFileSync(out,JSON.stringify(result,null,2)+'\n');
}
