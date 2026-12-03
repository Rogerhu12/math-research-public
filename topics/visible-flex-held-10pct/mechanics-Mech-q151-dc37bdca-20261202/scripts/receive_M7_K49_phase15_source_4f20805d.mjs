import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';
export function receive(spec,read,hash) {
 const check=(v,m)=>{if(!v)throw Error(m)};
 const mani=read(spec.path+'/run.json'),m=JSON.parse(mani);
 check(hash(mani)===spec.manifest_sha256 && m.source_sha===spec.source && m.case===spec.case &&
       String(m.run_id)===String(spec.run) && m.solver_step==='success','Invalid source receipt');
 const digests={};
 const get=n=>{const v=read(spec.path+'/output/'+n),e=m.outputs[n];
   check(e.bytes<=100000&&e.sha256===hash(v),'Changed small member '+n);digests[n]=e.sha256;return JSON.parse(v)};
 const point=f=>{const e=m.outputs[f.member];check(e.sha256===f.npz_sha256&&e.npy_raw_payload_sha256['x.npy']===f.x_sha256,'Wrong saved field')};
 const scalar=d=>Object.fromEntries(['membrane_J','bending_J','total_J','C_mm','S_mm','C_over_C0','C_reaction_N','S_constraint_reaction_N',
  'torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','projected_inf','old_L1_reference_projected_inf',
  'retained_M5_projected_inf','retained_K41_projected_inf','constraint_pose_pass','stationarity_pass','min_area_ratio'].filter(k=>k in d).map(k=>[k,d[k]]));
 let output;
 if(spec.case.includes('true-A-forward')) {
   const s=get('path_segment_summary.json'), route=Object.values(s.routes)[0];
   check(route.complete&&route.initial==='natural0'&&route.points.length===3,'Missing natural history');
   let prev=hash('\0'.repeat(2985*8)); const path=[];
   for(const [i,name] of route.points.entries()) {
     const v=s.points[name], d=get(v.result);point(d.field);
     check(m.outputs[v.result].sha256===v.sha256&&d.field.x_sha256===v.state.x_sha256&&d.actual_previous_parent.x_sha256===prev&&
       d.degree===(i+1)*5&&d.target_mm===null,'Wrong forward starting history');
     path.push({degree:d.degree,actual_previous_x_sha256:prev,field:d.field,G3:scalar(d.G3),G5:scalar(d.G5),
       source_stationarity:d.L2_source_qualified,source_quadrature:d.source_quadrature});prev=d.field.x_sha256;
   }
   output={analytic_A_at_zero:true,original48x128:true,actual_forward:path,last_genuine_angle_deg:15,
     independently_seeded_reverse_20_25_30_connected:false,return_path_verified:false};
 } else if(spec.case.includes('F1p875')) {
   const d=get('K49_result.json');point(d.correction);
   check(d.degree===5&&d.h_mm===.1&&d.fixed_phase_spacing_deg===1.875&&d.actual_parent_K===41&&d.target_K===49&&d.M===5&&d.complete,'Wrong thin-shell axis');
   output={h_mm:d.h_mm,degree:d.degree,M:d.M,F_spacing_deg:d.fixed_phase_spacing_deg,radial_K:[41,49],parent:d.parent,
     old_x:d.actual_parent_x_sha256,new_field:d.correction,retained:d.retained_coordinates,added:d.added_zero_coordinates,
     six_jet_relative:d.six_jet_relative,new_natural_reference_rank_identified:[d.target_native_rank,d.target_G3_rank,d.target_G3_half_rank].map(r=>r.identified),
     old_parent_embedded_G3:scalar(d.embedded_G3),G3:scalar(d.G3),G5:scalar(d.G5),G5_half:scalar(d.G5_half),
     source_stationarity:d.source_stationarity_all_three,G3_G5_primary:d.G3_to_G5.all_primary_2pct,G5_interlaced_primary:d.G5_to_half_step.all_primary_2pct,
     K41_to_K49:d.K41_to_K49,radial_displacement_space_qualified:d.radial_space_qualified,other_angles_claimed:false};
 } else {
   const s=get('summary.json'),op=get('source.json'),cases={};
   check(s.contract===op.contract&&s.complete&&op.new_six_jets.passed,'Wrong M7 continuation');
   for(const name of ['full90','well30','zero90']){
     const tag=s.points[name],k='points/'+name+'/',d=get(k+'result.json'),p=get(k+'peaks.json');point(d.field);
     check(tag.result_sha256===digests[k+'result.json']&&d.peak_file_sha256===digests[k+'peaks.json']&&
       d.field.x_sha256===tag.field.x_sha256&&d.complete&&p.field===d.field.x_sha256,'Wrong signed M7 case');
     cases[name]={section:name==='well30'?'free nonnegative C, S=0':'fixed C and S',source_parent:d.source_parent,
       physical_field:d.field,raw_dimensions:[d.M5_raw,d.M7_raw],gauge_removed_coordinates:d.reference_after_body_gauge.coordinates,
       G3:scalar(d.G3),G5:scalar(d.G5),source_stationarity:[d.G3_source_pass,d.G5_source_pass],
       G3_G5:d.G3_G5,M5_M7_G5:d.M5_M7_G5,peak_angles:p.target.angular_points,peak_angle_converged:d.angular_peak_2pct,
       M5_M7_global_with_equator_and_ring:d.physical_peak_spatial_2pct,B_registration:d.material_B_registration,
       M5_parents_resolved_again:d.M5_fields_resolved_again,all_required_spatial_quantities:d.physical_pass,
       complete_deformed_spectrum:d.actual_deformed_spectrum_computed};
   }
   output={original_48_ring:true,K57_F15:true,common_natural_reference:op.reference,six_jet_checks:op.new_six_jets.maximum_relative_bound_by_jet,
           cases,complete_deformed_spectrum:false};
 }
 return JSON.stringify({schema:'q151-authenticated-source-equilibrium-reception-v1',...spec,
   producer_script_sha256:m.script_sha256,request_sha256:m.request_sha256,verified_text_members:digests,
   archive_binary_reopened_by_this_reducer:false,...output},null,2)+'\n';
}
if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
 const [file,base,out]=process.argv.slice(2),p=JSON.parse(readFileSync(file,'utf8'));
 mkdirSync(out,{recursive:true});
 for(const e of p.inputs) writeFileSync(join(out,e.name),receive(e,rel=>readFileSync(join(base,rel),'utf8'),s=>createHash('sha256').update(s).digest('hex')));
}
