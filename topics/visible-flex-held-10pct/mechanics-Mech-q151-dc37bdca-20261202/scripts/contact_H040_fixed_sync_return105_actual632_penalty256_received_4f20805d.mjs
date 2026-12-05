import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve} from 'node:path';

const derive=(q,m,s,t,sp,p,oldm,old)=>{
 const check=(ok,msg)=>{if(!ok)throw Error(msg)};
 const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 check(m.run_id===q.run&&m.case===q.case&&m.source_sha===q.source_sha&&m.solver_step==='success'&&t.stage===s.stage&&t.stage==='complete','Wrong completed calculation');
 check(t.origin.index===123&&t.origin.direction==='decreasing'&&Math.abs(t.origin.theta_deg-105)<1e-9&&t.full_allowed===632&&s.finger_grid.join(',')==='96,3072'&&t.final.finger_travel_mm.every(v=>v===0)&&s.contract.penalty===256&&s.old_vectors.penalty_N_per_mm3===128,'Different returning field or pad rule');
 check(oldm.run_id===q.parent.run&&oldm.source_sha===q.parent.source_sha&&oldm.outputs['field/terminal.json'].sha256===q.parent_terminal_sha256&&same(old.final,s.original)&&old.full_allowed===632&&old.stage==='complete'&&old.final.d_sha256===t.final.d_sha256,'Different original stationary 632 field');
 check(s.same_field_traversals===0&&s.terminal_sha256===m.outputs['field/terminal.json'].sha256&&t.endpoint===p.file&&t.endpoint_sha256===p.state_sha256&&t.endpoint_sha256===m.outputs['field/'+t.endpoint].sha256&&t.final.x_sha256===s.vectors.x_sha256&&t.final.d_sha256===s.vectors.d_sha256&&same(t.final,p.observed),'Different measured terminal point');
 check(sp.owner[0]===t.final.x_sha256&&sp.owner[1]===t.final.d_sha256&&sp.owner[2]===t.operator&&t.spectrum_sha256===m.outputs['field/spectrum.json'].sha256&&sp.spectrum.sorted_eigenvalues.length===632,'Different terminal curvature');
 for(const g of Object.values(t.gradient_arrays))check(m.outputs['field/'+g.path].sha256===g.npz_sha256,'Changed derivative');
 const adj={};for(const k of ['upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','amplitude_ratio']){
   const before=old.final[k],val=t.final[k],relative=val===0?null:Math.abs(val-before)/Math.abs(val);
   adj[k]={prior:before,current:val,absolute_difference:Math.abs(val-before),relative_to_current:relative,within_two_percent:relative===null?null:relative<=.02};
 }
 return {run:q.run,case:q.case,source_sha:q.source_sha,artifact:q.artifact,members:q.members,parent:q.parent,parent_terminal:q.parent_terminal_sha256,parent_endpoint:old.endpoint_sha256,current_endpoint:t.endpoint_sha256,current_gradient_members:t.gradient_arrays,origin:t.origin,penalty_N_per_mm3:[128,256],fingertip_grid:s.finger_grid,shape_coordinates:639,active_polar_constraints:7,allowed_shape_dimension:t.full_allowed,spring_coordinates:0,initial_doubled_same_field:s.initial,prior_equilibrium:old.final,current_equilibrium:t.final,actuator_changes:adj,adjacent_source_state_changes:s.adjacent,adjacent_matched_faces:s.adjacent_faces,per_finger_changes:s.finger_comparison,current_vectors:s.vectors,current_fingers:t.hand.fingers,current_family_fit:t.hand.fit,independent_source_rules:Object.fromEntries(Object.entries(t.source_axes).map(([k,v])=>[k,{stationary:v.stationary,projected_inf:v.actual.projected_inf,total_J:v.actual.total_potential_J}])),source_specific_curvature:t.spectrum_head,prior_curvature:old.spectrum_head,face_grid:t.face.grid,face_envelope:t.face.envelope,peak_material_positions:t.face.coordinates,radial_peak_grid:t.face.radial,angular_peak_grid:t.face.angular,scope:'The same 27-phase space, seven constraints, two zero finger travels and fine fingertip quadrature are used at both penalties. The registered area, overlap and contact penalty potential change separately from the measured forces, moments, shell and total potentials, and surface peaks. This comparison is local to the returning 105 degree field.'};
};
const [base,output]=process.argv.slice(2);
if(!base||!output) throw Error('Usage: node '+process.argv[1]+' TOPIC_DIR OUTPUT_JSON');
const q=JSON.parse(readFileSync(resolve(base,'parameters/contact_H040_fixed_sync_return105_actual632_penalty256_received_4f20805d.json'),'utf8'));
function read(path,hash){
  const bytes=readFileSync(resolve(base,path));
  if(createHash('sha256').update(bytes).digest('hex')!==hash)throw Error('Different source '+path);
  return JSON.parse(bytes);
}
const manifest=read(q.manifest_path,q.manifest_sha256);
const values=q.members.map(row=>{if(manifest.outputs[row.member].sha256!==row.sha256)throw Error(row.member);return read(row.path,row.sha256)});
const previous=read(q.parent.receipt_path,q.parent.receipt_sha256);
const previousTerminal=read(q.parent_terminal_path,q.parent_terminal_sha256);
writeFileSync(output,JSON.stringify(derive(q,manifest,...values,previous,previousTerminal),null,2)+'\n');
