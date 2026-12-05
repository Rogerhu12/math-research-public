import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname,join} from 'node:path';
import {createHash} from 'node:crypto';
function receive(q,run,members){
 const assert=(v,n)=>{if(!v)throw Error(n);};const t=members['field/terminal.json'],p=members['field/progress.json'],s=members['phase_comparison.json'],fail=members['failure_small.json'],rp=members['received_search_start.json'];
 const f=t.final,axis=t.source_axes.g3t4096,contract=p.model_contract,prior=s.previous;
 assert(run.run_id===q.run&&run.case===q.case&&run.source_sha===q.source&&run.script_sha256===q.producer&&run.solver_step==='failure','Producer changed');
 assert(t.stage==='real source field'&&t.full_allowed===3011&&contract.coordinates.join(',')==='3003,3015'&&contract.allowed.join(',')==='2999,3011'&&contract.h===0.8&&contract.source==='g5t4096'&&contract.history_index===54&&s.origin.index===54&&s.origin.theta_deg===270&&s.origin.direction==='increasing','Different controlled field or source');
 assert(t.origin.x===prior.x_sha256&&t.origin.d===prior.d_sha256&&prior.source_rule===contract.source&&t.origin.donor===s.origin.endpoint_sha256&&s.frame.criteria.joint_A_sha256===contract.pose_rows_sha256&&s.frame.criteria.joint_W_sha256===contract.shell_allowed_sha256,'Embedded source changed');
 const st=run.outputs['field/'+t.endpoint];assert(st.sha256===p.state_sha256&&t.endpoint_sha256===p.state_sha256&&st.npy_raw_payload_sha256['x.npy']===f.x_sha256&&st.npy_raw_payload_sha256['d.npy']===f.d_sha256&&f.x_sha256===p.x_sha256&&f.d_sha256===p.d_sha256&&JSON.stringify(f)===JSON.stringify(p.observed)&&f.operator_identity===t.operator&&f.proper_pose&&f.constraint_residual<1e-7&&f.projected_inf<=2e-5,'Stationary endpoint changed');
 function checkArray(rec,dir){const z=run.outputs[dir+rec.path];assert(z.sha256===rec.npz_sha256&&z.npy_raw_payload_sha256['values.npy']===rec.raw_sha256,'Different '+dir+rec.path);}
 for(const a of Object.values(t.gradient_arrays))checkArray(a,'field/');
 assert(t.gradient_arrays.shell_gradient.shape[0]===3015&&t.gradient_arrays.projected_total.shape[0]===3011&&t.gradient_arrays.contact_travel_gradient.shape[0]===2&&t.gradient_arrays.spring_gradient.shape[0]===2,'Different physical derivatives');
 assert(Object.keys(t.source_axes).length===1&&axis.stationary&&axis.actual.projected_inf<=2e-5&&axis.actual.x_sha256===f.x_sha256&&axis.actual.d_sha256===f.d_sha256&&axis.actual.source_rule==='g3t4096','Different independent source');
 checkArray(axis.shell_gradient,'field/independent/g3t4096/');
 assert(t.finger_vectors.checked&&t.finger_vectors.actual.x_sha256===f.x_sha256&&t.finger_vectors.actual.d_sha256===f.d_sha256&&t.initial.projected_inf>2e-5&&!t.face&&!t.spectrum_head&&fail.error==='TimeoutError'&&rp.restored_source_tiles===4436,'Different readback stage');
 return {producer:q,origin:s.origin,source_stage:t.stage,operator:t.operator,allowed_shell:3009,spring_coordinates:2,raw_shell_coordinates:3015,previous_2999_at_4096:prior,initial_3011_at_4096:t.initial,stationary_3011_at_4096:f,adjacent_at_same_4096:t.initial_to_final,endpoint:st,terminal_derivatives:t.gradient_arrays,independent_g3_at_4096:axis,measured_fingers:t.finger_vectors.actual,family_fit:t.hand.fit,original_accepted_start:rp,pending:['G5 at 8192 angular samples','global surface evaluation at the accepted 3011 field','deformed spectrum at the accepted 3011 field'],stop:{type:fail.error,message:fail.message}};
}
const [root,plan,output]=process.argv.slice(2);
const q=JSON.parse(readFileSync(plan));
function read(path,meta){ const bytes=readFileSync(path); if(bytes.length!==meta.bytes||createHash('sha256').update(bytes).digest('hex')!==meta.sha256)throw Error(path); return JSON.parse(bytes); }
const path=resolve(root,q.directory,'run.json');
const r=read(path,{bytes:q.manifest_bytes,sha256:q.manifest_sha256});
const data=Object.fromEntries(Object.entries(q.members).map(([key,meta])=>{ if(r.outputs[key].sha256!==meta.sha256)throw Error(key); return [key, read(join(dirname(path),'output',key),meta)]; }));
writeFileSync(output,JSON.stringify(receive(q,r,data),null,2)+'\n');
