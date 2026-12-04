import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';

function reduce(inputs,source){
 const [run,releases,K12,K16,held]=inputs;
 if(!releases.completed || held.stage!=='complete' || run.source_sha!==source.producer || run.run_id!==source.run)throw Error('Wrong released or held source');
 if(releases.held_ritz_summary_sha256!==source.files['output/ritz_summary.json'].sha256 || releases.new_polar_material_phase_sha256!==source.files['output/released_K16_actual_slide.json'].sha256 || held.old_released_phase_probe_sha256!==source.files['output/released_K12_actual_slide.json'].sha256)throw Error('Different registered endpoint or material slide');
 const pick=(o,n)=>Object.fromEntries(n.filter(k=>k in o).map(k=>[k,o[k]]));
 const selected=['projected_inf','constraint_residual','proper_pose','amplitude_ratio','C_over_C0','projected_C_mm','projected_S_mm','finger_N','total_potential_J','membrane_J','bending_J','contact_J','x_sha256','extra_sha256','pose_rotation_rad','pose_translation_mm'];
 const cases=Object.fromEntries(Object.entries(releases.releases).map(([k,r])=>[k,{release:k,dimension:r.full_dimension,source:r.source,final_state:r.final_state,...pick(r,['progress_sha256','spectrum','smallest','face_grid','faces','shape']),current:pick(r.actual,selected),old:pick(r.old_actual,selected),old_to_new:r.adjacent,old_to_new_faces:r.matched_face_adjacent,independent:Object.fromEntries(Object.entries(r.source_axes).map(([n,v])=>[n,pick(v,['rule','projected_inf','stationary'])])),rigid_orbit:r.orbit?pick(r.orbit,['squared_lowest_mode_overlap','second_ordered_eigenvalue','negative_modes_below_minus_tolerance','modes_inside_numerical_zero_band','positive_transverse_to_this_orbit_at_declared_numerical_resolution']):null}]));
 const curves=Object.fromEntries([K12,K16].map(v=>[v.label,{K:v.K,actual_x:v.x_sha256,actual_pose:v.extra_sha256,release:'polar',phase_curve:v.phase_change,initial:pick(v.original,selected),primary:v.data.g5t512.rows,central_at_both_steps:Object.fromEntries(['1','2'].map(n=>[n,v.data.g5t512.finite_differences[n].potential_J])),resolution:v.derivative_resolution,independent_rules:Object.fromEntries(Object.entries(v.data).map(([k,a])=>[k,a.finite_differences['1']?.potential_J??a.finite_differences['2'].potential_J])),min_determinant_upper_alignment:Math.min(...v.finger_and_gauge.per_shift_upper_patch_registering_transform.map(r=>r.proper_determinant)),max_error_world_pose_compensation:Math.max(...v.finger_and_gauge.per_shift_upper_patch_registering_transform.map(r=>r.world_compensation_matrix_error)),fixed_world_centers:v.finger_and_gauge.fixed_world_centers_mm,active_counts:v.finger_and_gauge.active_node_counts,reference_area_angular_range:v.reference_axisymmetry.g5t512.reference_area_max_relative_range,scope:v.scope}]));
 return {origin:source,held_K16:{...pick(held.final,[...selected,'drive_torque_Nm']),spectrum:held.spectrum_head,K12_to_K16:held.quantities_adjacent},released:cases,material_slides:curves,scope:'Released pole with both fixed waist fingers still present. Negative material shift decreases total potential on both sampled K levels. The observed trial path excludes these two fields as equilibria against this missing direction; the eventual released state still requires relaxation. The state from releasing the waist fingers retains its separate boundary condition.'};
}

const [folder,registration,output]=process.argv.slice(2);
if(!folder || !registration || !output)throw Error('provide official run folder, registration JSON and output path');
const source=JSON.parse(readFileSync(registration));
const data=Object.entries(source.files).map(([file,id])=>{
 const raw=readFileSync(join(folder,file));
 if(raw.length!==id.bytes || createHash('sha256').update(raw).digest('hex')!==id.sha256)throw Error(file);
 return JSON.parse(raw);
});
writeFileSync(output,JSON.stringify(reduce(data,source),null,2)+'\n');
