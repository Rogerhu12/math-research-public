import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve} from 'node:path';

const derive=(q,m,t,sp,p,newton,replay,stats)=>{
 const check=(ok,msg)=>{if(!ok)throw Error(msg)};
 check(m.case===q.case&&m.run_id===q.run&&m.source_sha===q.source_sha&&m.solver_step==='success'&&t.stage==='complete','Different completed calculation');
 const b=t.final,o=t.origin,c=p.model_contract;
 check(o.fixture==='h020-fixed-sync'&&o.index===54&&o.theta_deg===270&&o.direction==='increasing'&&c.h_mm===.2&&t.full_allowed===632&&b.finger_travel_mm.every(v=>v===0)&&c.contact.join(',')==='48,1536,128,1','Different hand or material rule');
 check(b.x_sha256===p.x_sha256&&b.d_sha256===p.d_sha256&&b.operator_identity===t.operator&&t.endpoint===p.file&&t.endpoint_sha256===p.state_sha256&&m.outputs['field/'+t.endpoint].sha256===t.endpoint_sha256,'Different accepted field');
 check(newton.terminal_sha256===m.outputs['field/terminal.json'].sha256&&replay.passed&&replay.dimension===639&&newton.spectrum_head.classification===t.spectrum_head.classification&&sp.owner[0]===b.x_sha256&&sp.owner[1]===b.d_sha256&&sp.owner[2]===t.operator&&m.outputs['field/spectrum.json'].sha256===t.spectrum_sha256&&sp.spectrum.sorted_eigenvalues.length===632,'Different replay or spectrum');
 for(const g of Object.values(t.gradient_arrays))check(m.outputs['field/'+g.path].sha256===g.npz_sha256,'Different saved terminal gradient');
 const caches=stats.g5t512,fit=t.hand.fit;
 check(newton.finger_vectors.x_sha256===b.x_sha256&&newton.finger_vectors.d_sha256===b.d_sha256&&fit.projected_amplitude_ratio===b.amplitude_ratio&&fit.projected_C_mm===b.projected_C_mm,'Different force or shape sample');
 return {run:q.run,case:q.case,source_sha:q.source_sha,artifact:q.artifact,registered_members:q.members,source_geometry:m.source_fields_sha256,origin:o,endpoint_sha256:t.endpoint_sha256,terminal_gradients:t.gradient_arrays,contact_grid:c.contact,required_shape_controls:7,allowed_dimension:t.full_allowed,own_G5_equilibrium:b,independent_source_rules:Object.fromEntries(Object.entries(t.source_axes).map(([k,v])=>[k,{stationary:v.stationary,projected_inf:v.actual.projected_inf,shell_J:v.actual.shell_J,total_J:v.actual.total_potential_J}])),spectrum:t.spectrum_head,weakest_direction_checks:sp.spectrum.weakest_original_full_gradient,finger_vectors:newton.finger_vectors,fingers:t.hand.fingers,family_fit:fit,face_grid:t.face.grid,face_envelope:t.face.envelope,material_peak_positions:t.face.coordinates,radial_face_gate:t.face.radial,angular_face_gate:t.face.angular,transport_validation:{field:replay.x_sha256,source:replay.original_raw_g,actual:replay.replayed_raw_g,maximum_abs_gradient_error:replay.max_abs_delta_material_gradient,cached_tiles:replay.accepted_array_tiles,passed:replay.passed},cache_counters:Object.fromEntries(Object.entries(caches).filter(([k,v])=>typeof v==='number'||typeof v==='boolean')),scope:'This corrected field descends from the original ascending 270 degree candidate. The six upper constraints and lower yaw are retained, both fixed pads have zero travel, and the signed laboratory cosine is reported separately from the positive lobe amplitude. Stability remains unresolved at the registered tolerance. Whole-cycle continuation starts independently at natural A.'};
};
const [base,output]=process.argv.slice(2);
if(!base||!output) throw Error('Usage: node '+process.argv[1]+' TOPIC_DIR OUTPUT_JSON');
const q=JSON.parse(readFileSync(resolve(base,'parameters/contact_H020_fixed_sync_out270_actual632_phase_received_4f20805d.json'),'utf8'));
function read(path,hash){
  const bytes=readFileSync(resolve(base,path));
  if(createHash('sha256').update(bytes).digest('hex')!==hash)throw Error('Different source '+path);
  return JSON.parse(bytes);
}
const manifest=read(q.manifest_path,q.manifest_sha256);
const values=q.members.map(row=>{if(manifest.outputs[row.member].sha256!==row.sha256)throw Error(row.member);return read(row.path,row.sha256)});
writeFileSync(output,JSON.stringify(derive(q,manifest,...values),null,2)+'\n');
