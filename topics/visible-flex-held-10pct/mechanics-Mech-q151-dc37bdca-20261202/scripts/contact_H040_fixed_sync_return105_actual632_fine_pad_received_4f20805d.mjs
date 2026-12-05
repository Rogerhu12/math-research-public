import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve} from 'node:path';

const derive=(q,m,s,t,sp,p)=>{
 const check=(ok,message)=>{if(!ok)throw Error(message)};
 check(m.case===q.case&&m.run_id===q.run&&m.source_sha===q.source_sha&&m.solver_step==='success','Different producer');
 check(t.origin.index===123&&t.origin.direction==='decreasing'&&Math.abs(t.origin.theta_deg-105)<1e-10&&s.complete_allowed===632&&s.shell_coordinates===639&&s.independent_spring_travels===0,'Different fixture');
 check(t.stage==='complete'&&s.stage==='complete'&&s.final.x_sha256===p.x_sha256&&s.final.d_sha256===p.d_sha256&&s.final.operator_identity===t.operator&&t.endpoint_sha256===p.state_sha256&&m.outputs['field/'+t.endpoint].sha256===t.endpoint_sha256&&s.terminal_sha256===m.outputs['field/terminal.json'].sha256,'Different endpoint');
 check(sp.owner[0]===p.x_sha256&&sp.owner[1]===p.d_sha256&&sp.owner[2]===t.operator&&sp.spectrum.sorted_eigenvalues.length===632&&t.spectrum_sha256===m.outputs['field/spectrum.json'].sha256,'Different curvature');
 for(const g of Object.values(t.gradient_arrays))check(m.outputs['field/'+g.path].sha256===g.npz_sha256,'Gradient identity changed');
 check(s.final_vectors.x_sha256===p.x_sha256&&s.twice_penalty_same_field.x===p.x_sha256&&s.final_vectors.d_sha256===p.d_sha256&&t.final.finger_travel_mm.every(v=>v===0),'Different pad or travel');
 return {run:q.run,case:q.case,source_sha:q.source_sha,artifact:q.artifact,origin:t.origin,registered_members:q.members,endpoint_sha256:t.endpoint_sha256,terminal_gradient_arrays:t.gradient_arrays,source_rule:t.final.source_rule,old_pad:s.original_pad,new_pad:s.target_pad,penalty_N_per_mm3:s.new_contract.penalty,original:s.old,initial_full_residual:s.first.projected_inf,current:t.final,old_to_new:s.old_to_new,independent_source_rules:Object.fromEntries(Object.entries(t.source_axes).map(([k,v])=>[k,{stationary:v.stationary,projected_inf:v.actual.projected_inf,shell_J:v.actual.shell_J,total_potential_J:v.actual.total_potential_J}])),spectrum:t.spectrum_head,pad_forces:s.final_vectors,finger_observations:t.hand.fingers,family_fit:t.hand.fit,matched_face_changes:s.matched_face,face_grid:t.face.grid,face_envelope:t.face.envelope,material_locations:t.face.coordinates,radial_face_gate:t.face.radial,angular_face_gate:t.face.angular,doubled_penalty_same_field:s.twice_penalty_same_field,scope:'One decreasing 105 degree fixed-gap synchronous station with seven controls and zero travel on each pad. Each torque belongs to the indicated pole patch. The doubled-penalty derivative was read at this terminal field.'};
};
const [base,output]=process.argv.slice(2);
if(!base||!output) throw Error('Usage: node '+process.argv[1]+' TOPIC_DIR OUTPUT_JSON');
const q=JSON.parse(readFileSync(resolve(base,'parameters/contact_H040_fixed_sync_return105_actual632_fine_pad_received_4f20805d.json'),'utf8'));
function read(path,hash){
  const bytes=readFileSync(resolve(base,path));
  if(createHash('sha256').update(bytes).digest('hex')!==hash)throw Error('Different source '+path);
  return JSON.parse(bytes);
}
const manifest=read(q.manifest_path,q.manifest_sha256);
const values=q.members.map(row=>{if(manifest.outputs[row.member].sha256!==row.sha256)throw Error(row.member);return read(row.path,row.sha256)});
writeFileSync(output,JSON.stringify(derive(q,manifest,...values),null,2)+'\n');
