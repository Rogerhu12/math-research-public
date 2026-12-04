/** Reduce signed small Actions outputs. No shell solve or large-array transport. */
import fs from "node:fs";
import path from "node:path";
import { createHash } from "node:crypto";
import { fileURLToPath } from "node:url";

function reduceFirstPoint(reg,d){
 function need(ok,message){if(!ok)throw new Error(message);}
 const {manifest:m,finished:f,point:p,references:r,components:c,source:s}=d;
 need(m.source_sha===reg.source.source_commit&&m.script_sha256===reg.source.entry_sha256&&m.solver_step==="success","Unexpected actual producer");
 need(f.contract===s.contract&&p.contract===s.contract&&r.contract===s.contract&&s.parameter_sha256===reg.source.parameter_sha256,"Changed physical contract");
 need(f.status==="actual_first_point_assessed"&&f.source_stationarity_both&&p.source_stationarity_both,"Incomplete actual first point");
 need(f.result_sha256===reg.documents.point.sha256&&f.field.x_sha256===p.field.x_sha256&&f.field.npz_sha256===p.field.npz_sha256,"Changed actual first field");
 need(p.h_mm===.6&&p.size==="H150"&&p.degree===5&&p.n_coeff===3009&&p.actual_previous_parent.actual_natural_A_ancestry_preserved,"Different actual point");
 need(p.G3.stationarity_pass&&p.G5.stationarity_pass&&p.G3.constraint_pose_pass&&p.G5.constraint_pose_pass,"Existing equilibrium gates did not pass");
 need(p.natural_component_contract===c.contract&&c.source_blocks===328&&c.new_physical_columns===39&&c.reused_bulk_columns===2970&&c.current_normalized_source_columns_pass,"Incomplete accepted natural border");
 need(r.physical_component_receipt_sha256===reg.documents.components.sha256,"Changed natural component receipt");
 const refs={};
 for(const label of ["full","retained"]){
  const a=r[label].assessment;
  need(a.identified&&a.all_natural_eigenvalues_positive&&!a.eigenvalues_clipped&&a.maximum_entry_whitening_error<a.whitening_error_gate&&a.whitened_rigid_gauge_inf<a.rigid_gauge_gate,"Existing natural reference gate failed");
  refs[label]={coefficient_dimension:r[label].identity.dimension,allowed_dimension:a.allowed_dimension,H_sha256:r[label].identity.H_sha256,W_sha256:a.actual_whitening_sha256,W_npz_sha256:r[label].npz_sha256,natural_eigenvalue_range:a.natural_eigenvalue_range,all_eigenvalues_positive:a.all_natural_eigenvalues_positive,eigenvalues_clipped:a.eigenvalues_clipped,maximum_entry_whitening_error:a.maximum_entry_whitening_error,whitening_error_gate:a.whitening_error_gate,rigid_gauge_inf:a.whitened_rigid_gauge_inf,rigid_gauge_gate:a.rigid_gauge_gate,actual_whitened_eigenvalue_range:a.actual_whitened_natural_eigenvalue_range};
 }
 const named={C_mm:"C_mm",total_J:"total_J",membrane_J:"membrane_J",bending_J:"bending_J",torque_Nm:"torque_Nm",membrane_peak_abs:"quadrature_mid_abs",exterior_peak_abs:"quadrature_exterior_abs",interior_peak_abs:"quadrature_interior_abs",maximum_surface_abs:"maximum_surface_abs"};
 const fine={},comparisons={};
 for(const [name,key] of Object.entries(named)){
  fine[name]=p.G5[key];
  const a=p.actual_one_F5_to_canonical_F5.all_observables[key], relative=Math.abs(a.coarse-a.fine)/Math.abs(a.fine);
  need(a.fine===p.G5[key]&&Math.abs(relative-a.relative_to_abs_fine)<1e-14,"Changed measured comparison "+key);
  comparisons[name]={coarse:a.coarse,fine:a.fine,absolute_difference:Math.abs(a.coarse-a.fine),relative_to_abs_fine:relative,passes_original_2pct:relative<=.02};
 }
 need(Object.values(comparisons).every(q=>q.passes_original_2pct),"One-point dictionary comparison failed");
 const q=p.source_quadrature;
 need(q.energy_force_amplitude_2pct&&q.membrane_and_cross_surface_peak_2pct&&Object.values(q.each_physical_face_2pct).every(Boolean),"First-point source quadrature failed");
 return {schema:"q151-actual-canonical-F5-first-point-receipt-v1",session:reg.session,status:"actual_first_point_source_stationary",source:reg.source,input_documents:reg.documents,contract:p.contract,node_contract:p.node_contract,field:p.field,size:p.size,h_mm:p.h_mm,degree:p.degree,C0_mm:p.C0_mm,material_ring_q:p.material_ring_q,actual_previous_parent:p.actual_previous_parent,natural_components:{contract:c.contract,source_blocks:c.source_blocks,material_nodes:c.current_explicit_coordinate_checks.material_nodes,reused_bulk_columns:c.reused_bulk_columns,new_physical_columns:c.new_physical_columns,component_sha256:c.component_sha256,component_skew:c.component_skew,block_HVP_relative:c.maximum_block_HVP_relative,complete_source_bulk_HVP_relative:c.complete_source_bulk_HVP_relative,maximum_normalized_column_relative:Math.max(...c.current_explicit_coordinate_checks.maximum_relative_by_column_and_jet.flat()),natural_relative:c.current_explicit_coordinate_checks.natural_relative,border_archive:c.border_archive,border_archive_sha256:c.border_archive_sha256,old_extra_natural_blocks_reused:c.accepted_legacy_extra_blocks_reused},natural_references:refs,measured_G5:fine,C_over_C0:p.G5.C_over_C0,G3_projected_inf:p.G3.projected_inf,G5_projected_inf:p.G5.projected_inf,stationarity_gate:p.G5.stationarity_gate,source_quadrature:q,one_F5_to_fixed_F5_at_first_5_degrees:comparisons,scope:{original_2pct_passes_at_this_point:true,full_control_history_complete:false,phase_step_convergence_complete:false,complete_deformed_stability_classification:false,full_space_convergence_complete:false,natural_positive_spectrum_is_deformed_stability:false,accepted_natural_tensors_must_be_reused:true},interpretation:"This is the actual natural-A-to-5-degree equilibrium in the fixed explicit material F5 dictionary. The previous one-F5 point and this point agree within the original 2% rule for all recorded requested observables. This one point does not establish a full history, deformed stability, phase-step convergence, or convergence of the entire admissible deformation space."};
}

const base=path.resolve(process.argv[2] || path.join(path.dirname(fileURLToPath(import.meta.url)), ".."));
const registration=JSON.parse(fs.readFileSync(path.join(base, "parameters/amplitude_actual_canonical_F5_first_point_receipt_inputs_4f20805d.json"), "utf8"));
const documents={};
for(const [key,spec] of Object.entries(registration.documents)){
  const data=fs.readFileSync(path.join(base,spec.path));
  if(data.length!==spec.bytes || createHash("sha256").update(data).digest("hex")!==spec.sha256) throw new Error("Changed signed source "+spec.path);
  documents[key]=JSON.parse(data.toString("utf8"));
}
process.stdout.write(JSON.stringify(reduceFirstPoint(registration,documents),null,2)+"\n");
