import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve} from 'node:path';

const derive=(q,m,e,t,p,s,completed)=>{
 const check=(ok,msg)=>{if(!ok)throw Error(msg)};
 check(m.source_sha===q.source_sha&&m.case===q.case&&m.run_id===q.run&&m.solver_step==='failure'&&e.type==='TimeoutError'&&e.trace.includes('spec,cal=ctrl.spectrum(high,x,d,guard)'),'Unexpected source or interrupt');
 check(t.stage==='accepted source, independent rules and peaks'&&t.full_allowed===635&&t.final.x_sha256===p.x_sha256&&t.final.d_sha256===p.d_sha256&&t.endpoint_sha256===p.state_sha256&&t.endpoint===p.file&&m.outputs['fields/surface_candidate/'+t.endpoint].sha256===t.endpoint_sha256&&t.final.operator_identity===t.operator&&t.final.projected_inf<=2e-5,'Wrong held return');
 check(t.origin.index===89&&t.origin.theta_deg===275&&t.origin.direction==='decreasing'&&completed.origin.index===59&&completed.stage==='complete'&&completed.endpoint_sha256!==t.endpoint_sha256&&!m.outputs['fields/surface_candidate/spectrum.json'],'Mixed directions or unavailable curvature');
 const prior=s.fields.surface_candidate;check(prior.new_allowed_dimension===635&&Object.keys(t.gradient_arrays).length===5&&Object.values(t.source_axes).every(x=>x.stationary),'Wrong full-gradient or source scope');
 for(const [k,v] of Object.entries(t.gradient_arrays))check(m.outputs['fields/surface_candidate/'+v.path].sha256===v.npz_sha256,'Gradient pointer mismatch '+k);
 const a=prior.actual_prior,b=t.final,quantities={};for(const [name,k] of Object.entries({opening_N:'finger_N',upper_torque_Nm:'upper_drive_torque_Nm',amplitude:'amplitude_ratio',shell_J:'shell_J',total_J:'total_potential_J',membrane_J:'membrane_J',bending_J:'bending_J'})){const old=k==='finger_N'?a[k][0]:a[k],val=k==='finger_N'?b[k][0]:b[k],delta=Math.abs(val-old)/Math.abs(val);quantities[name]={prior:old,current:val,relative_to_current:delta,within_two_percent:delta<=.02};}
 return {run:q.run,case:q.case,source_sha:q.source_sha,artifact:q.artifact,job:m.job,registration:q.members,origin:t.origin,endpoint_sha256:t.endpoint_sha256,physical_gradient_members:t.gradient_arrays,prior_restricted_623:prior.actual_prior,same_field_added_work_12_Nmm:prior.new_material_work,actual_635:t.final,adjacent_phase_quantities:quantities,independent_rules:Object.fromEntries(Object.entries(t.source_axes).map(([k,v])=>[k,{stationary:v.stationary,g_inf:v.actual.projected_inf,shell_J:v.actual.shell_J,total_J:v.actual.total_potential_J}])),fingertips:t.hand.fingers,family_fit:t.hand.fit,face_grid:t.face.grid,face_peaks:t.face.envelope,face_locations:t.face.coordinates,radial_face_comparison:t.face.radial,angular_face_comparison:t.face.angular,stability:{status:'budget reached while assembling this endpoint spectrum',failure_type:e.type,complete_spectrum:false},distinct_outgoing_295:{endpoint:completed.endpoint_sha256,full_allowed:completed.full_allowed,spectrum:completed.spectrum_head},scope:'The returning 275 degree equilibrium is a corrected state from the original descending history. It has two independently moving pads. The denser phase space changes the field. This receipt covers the registered station and its face samples.'};
};
const [base,output]=process.argv.slice(2);
if(!base||!output) throw Error('Usage: node '+process.argv[1]+' TOPIC_DIR OUTPUT_JSON');
const q=JSON.parse(readFileSync(resolve(base,'parameters/contact_H040_compliant_free_return275_actual635_received_4f20805d.json'),'utf8'));
function read(path,hash){
  const bytes=readFileSync(resolve(base,path));
  if(createHash('sha256').update(bytes).digest('hex')!==hash)throw Error('Different source '+path);
  return JSON.parse(bytes);
}
const manifest=read(q.manifest_path,q.manifest_sha256);
const values=q.members.map(row=>{if(manifest.outputs[row.member].sha256!==row.sha256)throw Error(row.member);return read(row.path,row.sha256)});
writeFileSync(output,JSON.stringify(derive(q,manifest,...values),null,2)+'\n');
