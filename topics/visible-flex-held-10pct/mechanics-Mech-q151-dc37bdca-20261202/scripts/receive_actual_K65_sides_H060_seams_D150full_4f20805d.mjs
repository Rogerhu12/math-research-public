import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {join,resolve} from 'node:path';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';
export function extract(p,read,hash) {
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const checked=(n,h)=>{const s=read(n);ok(hash(s)===h,'Changed source '+n);return s};
 const obj=(n,h)=>JSON.parse(checked(n,h));
 const lower=obj(p.lower.path,p.lower.sha),request=obj(p.lower.contract_path,p.lower.contract_sha),
       anchor=obj(p.lower.recovered_center_path,p.lower.recovered_center_sha),center=obj(p.center.path,p.center.sha),upper=obj(p.upper.path,p.upper.sha);
 const h=center.centers.G5.h_mm,dh=center.original_K49_to_actual_K65_G5.h_mm;
 ok(center.both_center_equations_solved && center.source_rule_center_qualified && center.complete_target_fixed_sections_computed &&
    center.critical_thickness_spatial_adjacent_2pct && dh.fine===h && Math.abs(dh.coarse-h)/h===dh.relative_to_abs_fine &&
    center.centers.G5.K===65 && center.centers.G3.K===65 && center.centers.G5.x_sha256===anchor.parent.x_sha256 &&
    p.center.sha===request.parent.rule_pair_sha256 && request.contract===lower.contract && anchor.parent.h_mm===h,'Different fold center or section');
 ok(lower.side==='lower'&&lower.central_h_mm===upper.central_h_mm&&h===lower.central_h_mm&&
    Math.abs(lower.actual_side_h_mm-.99*h)<1e-14 && Math.abs(upper.actual_h_mm-1.01*h)<1e-14 &&
    lower.checks.both_rules_side_qualified && upper.both_rules && upper.same_branch_no_root_above,'Wrong signed side pair');
 const lowerRows={};
 for(const [kind,pair] of Object.entries(lower.points)){
   lowerRows[kind]={};
   for(const rule of ['G3','G5']){
     const row=pair[rule],o=row.observation;
     ok(row.status==='solved'&&row.h_mm===lower.actual_side_h_mm&&o.all_fixed_coefficients===2152&&o.negative===0&&o.near_zero===0&&
        o.fixed_section_minimum_resolved&&o.fixed_section_lambda_min>0,'Unresolved fixed-amplitude tangent at '+kind);
     lowerRows[kind][rule]={C_mm:row.C_mm,x_sha256:row.x_sha256,npz_sha256:row.npz_sha256,progress_sha256:row.progress_sha256,
       force_N:o.force_N,relaxed_force_N:o.relaxed_radial_force_N,k_N_per_mm:o.k_N_per_mm,direct_schur_N_per_mm:o.direct_schur_N_per_mm,
       fixed_section_lambda_min:o.fixed_section_lambda_min,projected_inf:o.projected_inf,energy_J:o.energy_J,radial_type:o.radial_type};
   }
 }
 const barriers={};
 for(const rule of ['G3','G5']) {
   const a=lowerRows.saddle[rule],b=lowerRows.minimum[rule],m=lowerRows.force_minimum[rule];
   barriers[rule]=a.energy_J-b.energy_J;
   ok(a.C_mm<m.C_mm&&m.C_mm<b.C_mm&&a.k_N_per_mm<0&&b.k_N_per_mm>0&&m.force_N<0&&barriers[rule]>0&&
      Math.abs(barriers[rule]-lower.checks[rule].lower_saddle_to_well_barrier_J)<1e-22,'Wrong lower-side energetic or radial ordering');
 }
 const delta=Math.abs(barriers.G5-barriers.G3);
 ok(Math.abs(delta/Math.abs(barriers.G5)-lower.checks.lower_barrier_adjacent_rule_check.relative_to_abs_G5)<1e-13,'Wrong barrier comparison');
 const fold={sources:{center:p.center,upper:p.upper,lower:p.lower},M:5,K:65,azimuth_deg:90,original_native_ring:[64,128],
   critical_h_mm:h,critical_C_mm:center.centers.G5.C_mm,conditional_critical_thickness_axes:{source_G3_G5:true,
   complete_fixed_harmonic_sections:true,K49_to_K65_fine_2pct:true,actual_lower_and_upper:true},K49_K65_h:dh,
   fixed_section_dimension:2152,center_source_replay:anchor.replayed_observables,lower_actual_h_mm:lower.actual_side_h_mm,
   upper_actual_h_mm:upper.actual_h_mm,lower_points:lowerRows,lower_margin_N:lower.checks.minimum_observed_side_margin_N,
   lower_maximum_force_difference_N:lower.checks.source_rule_force_difference_N,upper_margin_N:upper.minimum_force_margin_N,
   upper_maximum_force_difference_N:upper.source_force_difference_N,lower_same_h_barrier:{fine_G5_J:barriers.G5,coarse_G3_J:barriers.G3,
   absolute_difference_J:delta,relative_to_abs_G5:delta/Math.abs(barriers.G5),adjacent_source_rules_pass:delta/Math.abs(barriers.G5)<=.02,
   controls_critical_thickness_gate:false,adjacent_displacement_space_for_barrier_verified:false},
   different_critical_thickness_center_energies_gate_h:false,other_angular_harmonics_or_branches_claimed:false,
   large_lower_run_manifest_content_read:false,binary_arrays_opened_by_this_small_reception:false};
 function loadRun(spec){
   const m=obj(spec.path+'/run.json',spec.manifest_sha);
   ok(m.solver_step==='success'&&String(spec.run)===String(m.run_id),'Different successful source');
   const get=n=>{ok(m.outputs[n].bytes<100000,'Not a small result');return obj(spec.path+'/output/'+n,m.outputs[n].sha256)};
   const field=f=>{const v=m.outputs[f.member];ok(v.sha256===f.npz_sha256&&v.npy_raw_payload_sha256['x.npy']===f.x_sha256,'Wrong signed result field')};
   return {m,get,field};
 }
 const sm=loadRun(p.seams),ds=loadRun(p.full),incl=sm.get('summary.json'),dtable=ds.get('path_summary.json'),
   csv=checked(p.seams.original_table,p.seams.original_table_sha256).trimEnd().split('\n');
 const head=csv.shift().split(','),records=csv.map(l=>Object.fromEntries(l.split(',').map((v,i)=>[head[i],v])));
 const point=d=>Object.fromEntries(['energy_J','total_J','membrane_J','bending_J','C_mm','S_mm','C_reaction_N','S_constraint_reaction_N',
 'torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','projected_inf','old_L1_reference_projected_inf',
 'constraint_pose_pass','stationarity_pass'].filter(k=>k in d).map(k=>[k,d[k]]));
 const seamrows={};
 for(const [key,r] of Object.entries(incl.states)){
   const rel='pairs/'+key+'.json',d=sm.get(rel),ii=d.degree===45?[22,23]:[11,12];
   const end=ii.map(i=>records.find(v=>Number(v.angle_deg)===d.degree&&Number(v.i_from_full)===i));
   ok(d.complete&&d.status==='evaluated'&&d.original_endpoint_solves===0&&
      end.every((v,i)=>v.x_sha256===d.endpoints[i].x_sha256)&&r.history_meeting===d.history_meeting_at_engineering_resolution,'Different midpoint ancestry');
   for(const side of ['L','R'])sm.field(d.midpoint_fields[side]);
   const vals={};
   for(const k of ['L','R'])vals[k]={G3:point(d.G3[k]),G5:point(d.G5[k]),source_qualified:d.G5_correction_valid[k]};
   const s=d.actual_G5_shapes;
   const ratio=s.meeting.registered_RMS_mm/Math.min(s.left_motion.registered_RMS_mm,s.right_motion.registered_RMS_mm);
   ok(Math.abs(ratio-r.shape_ratio)<1e-12&&d.same_control_solutions_agree_in_listed_observables&&
      d.history_meeting_at_engineering_resolution===true,'Unresolved actual two-sided meeting');
   seamrows[key]={signed_report_sha256:sm.m.outputs[rel].sha256,degree:d.degree,indices:ii,common_C_mm:d.target_C_mm,
     i_parent_fields:d.endpoints,actual_midpoint_fields:d.midpoint_fields,from_each_side:vals,G5_displacements:s,
     maximum_difference_among_defined_relative_G5_observables:Math.max(...Object.values(d.same_control_L_and_R_G5.all_observables).map(v=>v.relative_to_abs_fine??0)),
     shape_discrepancy_relative_to_smaller_halfstep:ratio,history_meeting_at_engineering_resolution:true};
 }
 const seams={source:p.seams,producer:sm.m.source_sha,producer_script:sm.m.script_sha256,summary_sha256:sm.m.outputs['summary.json'].sha256,
   cases:seamrows,five_sampled_interior_meetings_pass:Object.keys(seamrows).length===5,existing_endpoints_reoptimized:0,
   terminal_i23_to_zero_verified:false,continuous_global_uniqueness_or_space_convergence_claimed:false,binaries_independently_reopened:false};
 const fullRows={};
 for(const [name,r] of Object.entries(dtable.points)){
   const d=ds.get(r.result);ds.field(d.field);
   ok(d.size==='D150'&&d.h_mm===.6&&d.index===0&&d.original.history==='from-full'&&d.field.x_sha256===r.field.x_sha256&&
      ds.m.outputs[r.result].sha256===r.result_sha256&&d.chain_source_qualified,'Wrong scaled actual full endpoint');
   fullRows[name]={degree:d.degree,C0_mm:d.C0_mm,actual_original_native:d.original,field:d.field,node_contract:d.node_contract,
     output_sha256:r.result_sha256,physical_size:d.size,linear_scale:d.scale,material_ring_q:d.material_ring_q,
     G3:point(d.G3),G5:point(d.G5),actual_source_stationarity_both:r.source_stationarity_both,
     source_energy_and_force_pass:r.rule_2pct,mid_and_both_pass:r.mid_and_both_2pct,source_each_face_pass:r.each_surface_2pct};
 }
 const full={source:p.full,producer:ds.m.source_sha,producer_script:ds.m.script_sha256,summary_sha256:ds.m.outputs['path_summary.json'].sha256,
    requested:4,actual_points:fullRows,all_four_source_qualified:dtable.all_requested_states_source_qualified,
    adjacent_displacement_spaces_verified:false,full_five_amplitude_curves_complete:false,binaries_independently_reopened:false};
 return [fold,seams,full].map(q=>JSON.stringify(q,null,2)+'\n');
}
if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
 const [plan,base,out]=process.argv.slice(2),p=JSON.parse(readFileSync(plan,'utf8'));mkdirSync(out,{recursive:true});
 const files=extract(p,rel=>readFileSync(join(base,rel),'utf8'),s=>createHash('sha256').update(s).digest('hex'));
 p.output_names.forEach((name,i)=>writeFileSync(join(out,name),files[i]));
}
