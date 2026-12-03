import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';

export function receive(runText,summaryText,parentText,artifact,hash){
 const run=JSON.parse(runText),s=JSON.parse(summaryText),p=JSON.parse(parentText);
 assert.equal(hash(parentText),'efd97646ea4b831ee3c76c5be624ba52eb48b1b8003d98263639ea8285b70d6a');
 assert.equal(run.script_sha256,'b441d5f2d38553afa7bea3312f30a9f570c6f14f203ce3b42a090203e2d50c63');
 assert.equal(run.solver_step,'success');assert.equal(s.stage,'complete');
 assert.equal(run.outputs['contact_grid_summary.json'].sha256,hash(summaryText));
 assert.equal(run.outputs['contact_grid_result.json'].sha256,s.detailed_sha256);
 assert.equal(artifact.name,'q151-extension-'+run.run_id+'-'+run.attempt+'-'+run.case);
 assert.equal(s.source.x_sha256,p.x_sha256);assert.equal(s.source.zip_sha256,p.zip_sha256);
 assert.equal(s.frame.parent_W_sha256,p.parent_W_sha256);
 const at=(name)=>run.job.args[run.job.args.indexOf(name)+1];
 assert.equal(at('--fine-radial'),'96');assert.equal(at('--fine-angular'),'3072');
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
 const shapes=group(s.shape_and_energy_changes,['membrane_J','bending_J','shell_J','contact_J','total_potential_J','drive_torque_Nm','finger_N_0','finger_N_1','C_over_C0','amplitude_ratio']);
 const faces=group(s.between_equilibria_face_values,['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain']);
 const vm=group(s.between_equilibria_face_values,['exterior_von_mises_MPa','interior_von_mises_MPa','surface_von_mises_MPa']);
 return {schema:'q151-held-actual-finger-quadrature-comparison-v1',source:{run:run.run_id,commit:run.source_sha,case:run.case,
  job:artifact.job_id,artifact_id:artifact.id,zip_bytes:artifact.size_in_bytes,zip_sha256:artifact.digest.slice(7),
  official_sha256:hash(runText),summary_sha256:hash(summaryText),detailed_sha256:s.detailed_sha256,driver_sha256:run.script_sha256},
  signed_80deg_parent:p,endpoint:s.endpoint,endpoint_sha256:endpoint.sha256,physical:f,new_equilibria:s.new_equilibria,
  original_known_gradient_to_refined:s.initial_residual,actual_terminal_gradient:s.terminal_gradient_arrays,
  coarse_grid:[48,1536],fine_grid:[96,3072],quadrature_outer_finger_radius_mm:10,frozen_penalty_N_per_mm3:128,
  same_field_observations:s.same_field_hand_changes,nearby_equilibria_shapes:shapes,nearby_equilibria_shell_faces:faces,
  nearby_equilibria_finger_geometry_and_reactions:s.two_equilibria_hand_changes,additional_VM:vm,
  independent_source:s.independent_source,independent_sampling:s.physical_sampling,spectrum:s.spectrum,
  spectral_perturbation_if_used:s.spectral_bound??null,
  measured_fixed_field_double_penalty:s.twice_penalty_on_final_fixed_field,
  scope:'Joint refinement of the two material contact quadratures at the one sampled 80-degree outgoing K12/M8/F15 state. Zero denominators and the fixed-field doubled penalty have separate records.'};
}

if(process.argv[2]){
 const [official,summary,parent,artifact,out]=process.argv.slice(2);
 const read=p=>fs.readFileSync(p,'utf8');
 const result=receive(read(official),read(summary),read(parent),JSON.parse(read(artifact)),s=>createHash('sha256').update(s).digest('hex'));
 fs.writeFileSync(out,JSON.stringify(result,null,2)+'\n');
}
