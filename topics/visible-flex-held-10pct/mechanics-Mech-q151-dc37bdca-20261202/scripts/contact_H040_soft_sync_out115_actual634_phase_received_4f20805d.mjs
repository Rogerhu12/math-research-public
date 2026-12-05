import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve} from 'node:path';

const derive=(q,m,t,sp,p,newton,replay)=>{
 const require=(ok,msg)=>{if(!ok)throw Error(msg)};
 const b=t.final, o=t.origin, c=p.model_contract, f=t.hand.fit;
 require(m.run_id===q.run&&m.case===q.case&&m.source_sha===q.source_sha&&m.solver_step==='success'&&t.stage==='complete','Different completed field');
 require(c.fixture==='h040-compliant-sync'&&c.contact.join(',')==='48,1536,128,1'&&c.index===23&&o.index===23&&o.theta_deg===115&&o.direction==='increasing'&&t.full_allowed===634&&b.finger_travel_mm.length===2&&replay.frame.A_sync.shape.join(',')==='7,639'&&replay.frame.W_sync.shape.join(',')==='639,632','Different geometry or controls');
 require(replay.last.x_sha256===newton.actual.x_sha256&&replay.last.d_sha256===newton.actual.d_sha256&&replay.last.projected_inf===newton.actual.projected_inf&&newton.source_integrals_at_replay===0,'Different recovered iterate');
 require(t.endpoint===p.file&&t.endpoint_sha256===p.state_sha256&&m.outputs['field/'+p.file].sha256===t.endpoint_sha256&&b.operator_identity===t.operator&&p.x_sha256===b.x_sha256&&p.d_sha256===b.d_sha256&&newton.terminal_sha256===m.outputs['field/terminal.json'].sha256,'Different field or controller');
 require(sp.owner[0]===b.x_sha256&&sp.owner[1]===b.d_sha256&&sp.owner[2]===t.operator&&sp.spectrum.sorted_eigenvalues.length===634&&m.outputs['field/spectrum.json'].sha256===t.spectrum_sha256,'Different terminal spectrum');
 for(const g of Object.values(t.gradient_arrays))require(m.outputs['field/'+g.path].sha256===g.npz_sha256,'Different terminal derivative');
 require(newton.finger_vectors.x_sha256===b.x_sha256&&newton.finger_vectors.d_sha256===b.d_sha256&&f.projected_amplitude_ratio===b.amplitude_ratio,'Different hand or shape sample');
 return {run:q.run,case:q.case,source_sha:q.source_sha,artifact:q.artifact,registered_members:q.members,source_geometry:m.source_fields_sha256,native_origin:o,previous_iterate:{source:newton.origin,projected_inf:replay.last.projected_inf,x_sha256:replay.last.x_sha256,d_sha256:replay.last.d_sha256,shell_integrations_at_replay:newton.source_integrals_at_replay},terminal_state:t.endpoint_sha256,terminal_gradient_arrays:t.gradient_arrays,frame:replay.frame,contact_grid:c.contact,allowed_dimension:t.full_allowed,actual:b,independent_sources:Object.fromEntries(Object.entries(t.source_axes).map(([k,v])=>[k,{stationary:v.stationary,projected_inf:v.actual.projected_inf,shell_J:v.actual.shell_J,total_potential_J:v.actual.total_potential_J}])),spectrum:t.spectrum_head,finger_vectors:newton.finger_vectors,fingers:t.hand.fingers,family_fit:f,face:t.face,scope:'This equilibrium was corrected from the ascending 115 degree native force and control-torque peak candidate at the original fingertip quadrature. The force peak of the enriched chronological cycle still requires its own natural-A path. The indentation reported relative to the fitted family is a radial offset from that family.'};
};
const [base,output]=process.argv.slice(2);
if(!base||!output) throw Error('Usage: node '+process.argv[1]+' TOPIC_DIR OUTPUT_JSON');
const q=JSON.parse(readFileSync(resolve(base,'parameters/contact_H040_soft_sync_out115_actual634_phase_received_4f20805d.json'),'utf8'));
function read(path,hash){
  const bytes=readFileSync(resolve(base,path));
  if(createHash('sha256').update(bytes).digest('hex')!==hash)throw Error('Different source '+path);
  return JSON.parse(bytes);
}
const manifest=read(q.manifest_path,q.manifest_sha256);
const values=q.members.map(row=>{if(manifest.outputs[row.member].sha256!==row.sha256)throw Error(row.member);return read(row.path,row.sha256)});
writeFileSync(output,JSON.stringify(derive(q,manifest,...values),null,2)+'\n');
