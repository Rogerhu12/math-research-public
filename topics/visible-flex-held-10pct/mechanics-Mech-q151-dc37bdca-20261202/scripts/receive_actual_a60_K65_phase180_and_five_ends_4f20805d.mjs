import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {resolve,join} from 'node:path';
import {pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';
export function receive(p,read,hash){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const source=s=>{
   const text=read(s.path+'/run.json');ok(hash(text)===s.manifest_sha256,'Changed official manifest');
   const mf=JSON.parse(text);ok(mf.case===s.case&&String(mf.run_id)===s.run&&mf.solver_step==='success','Different run or solver');
   const get=n=>{const v=mf.outputs[n];ok(v.bytes<100000,'Not a small report');const t=read(s.path+'/output/'+n);
     ok(hash(t)===v.sha256,'Changed reported member '+n);return JSON.parse(t)};
   const field=f=>{const v=mf.outputs[f.member];ok(v.sha256===f.npz_sha256&&v.npy_raw_payload_sha256['x.npy']===f.x_sha256,'Different signed coefficients')};
   ok(mf.outputs[s.report].sha256===s.report_sha256,'Changed summary');
   return {mf,get,field,sm:get(s.report),source:{...s,producer:mf.source_sha,script_sha256:mf.script_sha256}};
 };
 const phys=v=>Object.fromEntries(['C_mm','S_mm','C_over_C0','torque_Nm','C_reaction_N','total_J','membrane_J','bending_J',
  'quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs','min_area_ratio',
  'B_registered_rms_mm','projected_inf','old_L1_reference_projected_inf','constraint_pose_pass','stationarity_pass'].filter(k=>k in v).map(k=>[k,v[k]]));
 const fold=source(p.a60),pair=fold.sm,ff={};
 for(const [name,rec] of Object.entries(pair.centers)){
   const o=rec.observation;
   fold.field({member:rec.checkpoint_file,npz_sha256:rec.checkpoint_sha256,x_sha256:rec.x_sha256});
   ok(rec.status==='solved'&&o.all_fixed_coefficients===2152&&o.fixed_section_minimum_resolved&&o.negative===0&&o.near_zero===0&&
     Math.abs(o.force_N)<1e-7&&Math.abs(o.k_N_per_mm)<3e-6&&o.projected_inf<=1e-8&&o.directional_condition.fold_rank_resolved,
     'Incomplete original-ring K65 fold');
   ff[name]={field:rec.checkpoint_file,npz_sha256:rec.checkpoint_sha256,x_sha256:rec.x_sha256,progress_sha256:rec.progress_sha256,
     h_mm:rec.h_mm,C_mm:rec.C_mm,section: Object.fromEntries(['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs',
     'projected_inf','force_N','relaxed_radial_force_N','k_N_per_mm','direct_schur_N_per_mm','fixed_section_lambda_min','fixed_section_lambda_max',
     'all_fixed_coefficients','physical_coefficients','negative','near_zero','directional_condition'].map(k=>[k,o[k]]))};
 }
 const fd=pair.same_ring_K49_K65.h_mm;
 ok(pair.angle_deg===60&&pair.original_control_grid.join(',')==='48,128,21,5'&&Math.abs(fd.relative_to_abs_fine-Math.abs(fd.coarse-fd.fine)/Math.abs(fd.fine))<1e-14&&fd.passes_2pct&&pair.source_center_h_adjacent_2pct,'Wrong meridian or source comparison');
 const central={source:fold.source,angle_deg:60,original_native_ring:[48,128],M:5,target_K:65,states:ff,
     old_and_fine_h_mm:fd,source_rule:pair.G3_G5,other_observables_at_changing_critical_h:pair.same_ring_K49_K65,
     complete_fixed_amplitude_sections:true,critical_h_meridian_2pct:true,source_side_brackets_verified:false,
     M_or_source_angular_axis_closed:false,reopened_binary_arrays:false};
 const ph=source(p.r135),release=[];
 let old='7c7d1ff38bc753d1d366087de663272520531069ca1934377d2451813c5a69f6';
 for(const [i,r] of ph.sm.states.entries()){
   const n='points/forward_a'+r.degree+'/source_result.json',d=ph.get(n);
   ok(ph.mf.outputs[n].sha256===r.source_result_SHA256&&r.degree===140+5*i&&r.previous.x_sha256===old&&
     d.actual_previous_parent.x_sha256===old&&r.field.x_sha256===d.field.x_sha256&&d.L2_source_qualified&&
     r.continuous_stationary_prefix&&r.continuous_relative_observables_prefix&&d.G3.stationarity_pass&&d.G5.stationarity_pass,'Broken increasing phase history');
   ph.field(d.field);old=d.field.x_sha256;
   for(const v of [d.G3_force,d.G5_force]){const m=ph.mf.outputs[v.member];ok(m.sha256===v.npz_sha256&&Object.values(m.npy_raw_payload_sha256).includes(v.g_payload_sha256),'Wrong physical force array')}
   release.push({degree:r.degree,actual_previous:d.actual_previous_parent,field:d.field,physical_control_contract:d.node_contract,
     signed_point_result_sha256:r.source_result_SHA256,G3:phys(d.G3),G5:phys(d.G5),G3_force:d.G3_force,G5_force:d.G5_force,
     all_reported_source_observables_2pct:r.all_reported_relative_source_gates});
 }
 const fig=ph.get('fixed125_figure/H060_L2_figure_source.json'),png=ph.mf.outputs['fixed125_figure/H060_L2_five_fixed_amplitude_energies.png'];
 ok(release.length===9&&ph.sm.previous_45_to_135_states_resolved_again===0&&ph.sm.independent_G5_stationarity_prefix_deg===180&&
   png.sha256===fig.figure_sha256&&png.bytes===fig.figure_bytes&&fig.points===125&&fig.physical_solves===0,'Incomplete release or fixed-curve plot');
 const sweep={source:ph.source,original_arc:ph.sm.true_original_arc,from_135_increasing:release,stationary_prefix_end_deg:180,
   applicable_source_observables_prefix_end_deg:180,earlier_arc_resolved_again:false,reverse_sweep_verified:false,
   fixed125_plot:{...fig,member:'fixed125_figure/H060_L2_five_fixed_amplitude_energies.png',image_binary_opened_by_reducer:false},
   spatial_convergence_by_point_or_deformed_stability_claimed:false};
 const en=source(p.zeroends),ends=[];
 for(const deg of [0,30,45,60,90]){
   const r=en.sm.cases[deg],d=en.get(r.file);en.field(d.actual_corrected_state);
   const x=d.actual_corrected_state;
   ok(r.sha256===en.mf.outputs[r.file].sha256&&deg===d.degree&&d.accepted_common.x_sha256==='35e1c784d64ab1ba6e7c35dc494be05d6a29feb8a45f1bdca3a9bad37059294c'&&
     d.state_storage_producer==='current signed run artifact'&&d.state_storage_contract===r.state_storage_contract&&d.dual_source_stationarity&&
     d.source_observables_pass_2pct&&d.sampled_meeting_at_reported_engineering_resolution&&d.source_G3_status==='G3_assessed'&&
     Math.abs(d.registered_RMS_fraction_of_actual_incoming_step-d.G5_common_to_corrected.registered_RMS_mm/d.G5_common_to_i23.registered_RMS_mm)<1e-12,
     'Wrong actual terminal connection');
   ends.push({degree:deg,source_sha256:r.sha256,i23:d.original_i23,accepted_common:d.accepted_common,corrected_terminal_field:x,
     state_storage_contract:r.state_storage_contract,incoming_history_contract:d.incoming_history_node,
     original_G3_status:d.source_G3_status,accepted_G3_steps:d.source_G3_steps,G3:phys(d.source_G3),G5:phys(d.source_G5),
     registered_common_to_corrected_mm:d.G5_common_to_corrected.registered_RMS_mm,
     registered_common_to_i23_mm:d.G5_common_to_i23.registered_RMS_mm,discrepancy_over_incoming_step:d.registered_RMS_fraction_of_actual_incoming_step,
     exact_coefficients:d.byte_identical_to_common,sampled_meeting:true});
 }
 const zero={source:en.source,terminal_connections:ends,all_five_sampled_terminal_meetings:true,
   common_zero_resolved_again:en.sm.common_zero_resolved_again,full_displacement_space_or_global_uniqueness_claimed:false};
 return [central,sweep,zero].map(v=>JSON.stringify(v,null,2)+'\n');
}
if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
 const [plan,base,out]=process.argv.slice(2),p=JSON.parse(readFileSync(plan,'utf8'));mkdirSync(out,{recursive:true});
 const files=receive(p,n=>readFileSync(join(base,n),'utf8'),s=>createHash('sha256').update(s).digest('hex'));
 p.output_names.forEach((n,i)=>writeFileSync(join(out,n),files[i]));
}
