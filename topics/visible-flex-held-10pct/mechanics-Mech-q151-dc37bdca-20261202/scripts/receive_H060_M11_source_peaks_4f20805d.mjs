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
 const fractions=q=>Object.fromEntries(Object.entries(q.all_observables).map(([key,v])=>[key,
   {relative_to_fine:v.relative_to_abs_fine,absolute_difference:v.absolute_difference,passes:v.passes_fine_2pct}]));
 const scalar=d=>Object.fromEntries(['membrane_J','bending_J','total_J','C_mm','S_mm','C_over_C0','C_reaction_N','S_constraint_reaction_N',
  'torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','projected_inf','old_L1_reference_projected_inf',
  'retained_M9_projected_inf','retained_K41_projected_inf','constraint_pose_pass','stationarity_pass','min_area_ratio'].filter(k=>k in d).map(k=>[k,d[k]]));
 let output;
 {   const s=get('summary.json'),op=get('source.json'),cases={};
   check(s.contract===op.contract&&s.complete&&op.new_six_jets.passed,'Wrong M11 continuation');
   check(op.new_six_jets.old_M===9&&op.new_six_jets.new_M===11&&op.reference.maximal.source_blocks===328,'Wrong angular source hierarchy');
   for(const name of ['full90','well30','zero90']){
     const tag=s.points[name],k='points/'+name+'/',d=get(k+'result.json'),p=get(k+'peaks.json');point(d.field);
     check(d.physical_pass===tag.checked_quantities_pass&&d.angular_peak_2pct&&d.G3_source_pass&&d.G5_source_pass&&d.M9_M11_G5.energy_force_amplitude_2pct&&
       Object.entries(d.physical_peak_spatial_2pct).every(([a,b])=>Math.abs(Math.abs(b.coarse-b.fine)/Math.abs(b.fine)-b.relative_to_fine)<1e-12&&b.passes_2pct===(b.relative_to_fine<=.02)),
       'Wrong source residuals or angular peak comparison');
     check(tag.result_sha256===digests[k+'result.json']&&d.peak_file_sha256===digests[k+'peaks.json']&&
       d.field.x_sha256===tag.field.x_sha256&&d.complete&&p.field===d.field.x_sha256,'Wrong signed M11 case');
     cases[name]={section:name==='well30'?'free nonnegative C, S=0':'fixed C and S',source_parent:d.source_parent,
       peak_positions:p.target.peaks,physical_field:d.field,raw_dimensions:[d.M9_raw,d.M11_raw],gauge_removed_coordinates:d.reference_after_body_gauge.coordinates,
       G3:scalar(d.G3),G5:scalar(d.G5),source_stationarity:[d.G3_source_pass,d.G5_source_pass],
       G3_G5:fractions(d.G3_G5),M9_M11_G5:fractions(d.M9_M11_G5),peak_angles:p.target.angular_points,peak_angle_converged:d.angular_peak_2pct,
       M9_M11_global_with_equator_and_ring:d.physical_peak_spatial_2pct,B_registration:d.material_B_registration,
       M9_parents_resolved_again:d.M9_fields_resolved_again,all_required_spatial_quantities:d.physical_pass,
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
