import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,join} from 'node:path';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';

export function receive(p,read,hash){
 const check=(v,m)=>{if(!v)throw Error(m)};
 const get=(path,sha)=>{const v=read(path);check(hash(v)===sha,'Wrong signed source '+path);return JSON.parse(v)};
 const run=get(p.path+'/run.json',p.manifest_sha256);
 check(run.source_sha===p.producer&&run.script_sha256===p.solver_sha256&&run.solver_step==='success'&&Number(run.run_id)===p.run,'Wrong source or event');
 const member=n=>{const v=run.outputs[n];check(v.bytes<100000,'Small reception size exceeded '+n);return get(p.path+'/output/'+n,v.sha256)};
 check(run.outputs['path_summary.json'].sha256===p.summary_sha256,'Wrong path summary');
 const s=member('path_summary.json'),rows=[];
 for(const h of p.requested_thicknesses_mm)for(const angle of p.angles){
   const label='H150_h'+String(Math.round(100*h)).padStart(3,'0')+'-a'+angle+'-i00';
   const child=s.points[label],d=member(child.result),field=run.outputs[d.field.member];
   check(field.sha256===d.field.npz_sha256&&field.npy_raw_payload_sha256['x.npy']===d.field.x_sha256&&
     child.result_sha256===run.outputs[child.result].sha256&&child.field.x_sha256===d.field.x_sha256,'Wrong archived field or receipt');
   check(d.h_mm===h&&d.degree===angle&&d.size==='H150'&&d.scale===1&&d.index===0&&d.n_coeff===2985&&
     d.original.history==='from-full'&&d.original.index===0&&d.original.ordinal===50*[0,30,45,60,90].indexOf(angle)&&
     d.actual_previous_parent.field.x_sha256===d.original.x_sha256&&d.chain_source_qualified&&child.source_stationarity_both,'Wrong full-end body or source');
   const readLevel=v=>Object.fromEntries(['total_J','membrane_J','bending_J','C_mm','S_mm','C_reaction_N','S_constraint_reaction_N',
     'torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs','B_registered_rms_mm',
     'projected_inf','old_L1_reference_projected_inf','constraint_pose_pass','stationarity_pass'].map(k=>[k,v[k]]));
   const rs=d.quadrature;
   for(const lev of ['G3','G5']){
     const v=d[lev];
     check(v.stationarity_pass&&v.constraint_pose_pass&&v.projected_inf<=v.stationarity_gate&&v.old_L1_reference_projected_inf<=v.stationarity_gate&&
       Math.abs(v.C_mm-d.C0_mm)<1e-8&&Math.abs(v.S_mm)<1e-8,'Full endpoint failed material control or stationarity '+label);
   }
   rows.push({label,h_mm:h,degree:angle,C0_mm:d.C0_mm,original_x_sha256:d.original.x_sha256,original_ordinal:d.original.ordinal,
     actual_L2_field:d.field,node_contract:d.node_contract,source_result_sha256:child.result_sha256,G3:readLevel(d.G3),G5:readLevel(d.G5),
     source_force_energy_and_amplitude_2pct:rs.energy_force_amplitude_2pct,source_midsurface_and_maximum_face_2pct:rs.membrane_and_cross_surface_peak_2pct,
     source_each_physical_face_2pct:rs.each_physical_face_2pct,local_energy_derivative_strictly_positive_both:d.G3.C_reaction_N>0&&d.G5.C_reaction_N>0});
 }
 check(rows.length===s.actual_assessed&&s.requested===s.actual_assessed&&s.all_requested_states_source_qualified,'Source endpoint set incomplete');
 return JSON.stringify({source:p,states:rows,count:rows.length,each_source_stationary:true,
   displacement_space_or_deformed_stability_measured:false,binary_arrays_reopened_by_this_reception:false},null,2)+'\n';
}
if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
 const [plan,base,out]=process.argv.slice(2);
 writeFileSync(out,receive(JSON.parse(readFileSync(plan,'utf8')),p=>readFileSync(join(base,p),'utf8'),s=>createHash('sha256').update(s).digest('hex')));
}
