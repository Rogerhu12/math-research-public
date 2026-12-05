import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {fileURLToPath} from 'node:url';

function receive(p,read,sha) {
 const need=(test,msg)=>{if(!test)throw Error(msg);};
 const texts=Object.fromEntries(Object.entries(p.files).map(([path,h])=>{const s=read(p.source+'/output/'+path);need(sha(s)===h,'Changed source '+path);return [path,s];}));
 const doc=n=>JSON.parse(texts[n]);
 const rows=texts['phase_history.csv'].trimEnd().split(/\r?\n/).slice(1).map(r=>r.split(','));
 const id=doc('history_identity.json');
 need(id.h_mm===.1&&id.expected_degrees.length===73&&rows.length===33&&rows.every((r,j)=>+r[0]===j&&+r[1]===5*j&&r[2]==='out'&&r[13]==='True'),'Changed accepted controls');
 const measured=[32,33].map(i=>{
   const prefix='points/cycle_0'+i+'/',q=doc(prefix+'point_result.json'),s=doc(prefix+'progress.json');
   need(q.contract===id.contract&&q.node_contract===s.contract&&q.n_coeff===3009&&q.h_mm===.1&&q.index===i&&q.degree===i*5&&q.control.target_mm===null&&q.same_fixed_material_dictionary_for_every_control===true,'Changed equilibrium problem');
   const parent=q.actual_previous_parent;
   need(parent.index===i-1&&parent.document_sha256===rows[i-1].at(-1)&&s.actual_previous_parent.document_sha256===parent.document_sha256&&q.field.npz_sha256===s.field.npz_sha256&&s.field.x_sha256===q.field.x_sha256,'Changed parent or field');
   const accepted=i===32;
   need(q.source_stationarity_both===accepted&&q.field.iteration===(accepted?82:65)&&(!accepted||rows[i].at(-1)===p.files[prefix+'point_result.json']),'Changed status or checkpoint');
   const keys=['C_mm','total_J','membrane_J','bending_J','torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
   const obs=Object.fromEntries(keys.map(k=>{let v=q.G5[k];need(Number.isFinite(v),'Missing '+k);return[k,v];}));
   const rules={};
   for(const o of ['G3','G5']){
    const v=q[o],f=q[o+'_force'];
    need(v.constraint_pose_pass&&v.stationarity_gate===.00002&&v.stationarity_pass===accepted&&v.stationarity_pass===(v.projected_inf<=v.stationarity_gate)&&f.x_sha256===q.field.x_sha256&&f.contract===q.node_contract,'Changed projected source or state');
    rules[o]={projected_inf:v.projected_inf,projected_l2:v.projected_l2,force:f};
   }
   return {index:i,degree:q.degree,leg:'out',accepted,field:q.field,previous_parent:parent,source_forces:rules,G5_observables:obs,
           quadrature_fine_relative:Object.fromEntries(keys.map(k=>[k,q.source_quadrature.all_observables[k].relative_to_abs_fine]))};
 });
 const x=measured[1],y=measured[0],cache=doc('points/cycle_033/corrector_resume_cache.json');
 need(x.previous_parent.field.x_sha256===y.field.x_sha256&&cache.owner.physical_state_sha256===x.field.x_sha256&&cache.iteration===65&&cache.has_BFGS_inverse&&cache.owner.reduced_dimension===3002&&cache.owner.coefficient_count===3009&&cache.array.gradient_sha256===x.source_forces.G3.force.g_payload_sha256,'Current inverse does not match field');
 return {producer:p.producer,source_commit:p.source_commit,manifest:p.manifest,zip_bytes:p.zip_bytes,h_mm:.1,accepted_prefix:rows.length,
         requested_controls:id.expected_degrees.length,source_stationarity_gate:.00002,measured,
         numerical_restart:{iteration:cache.iteration,owner:cache.owner.physical_state_sha256,reduced_dimension:cache.owner.reduced_dimension,arrays:cache.array},
         scope:'Outgoing material-phase history with free nonnegative amplitude. The 165-degree field is an unconverged continuation iterate.'};
}

const base=dirname(dirname(fileURLToPath(import.meta.url)));
const read=n=>readFileSync(join(base,n),'utf8');
const sha=s=>createHash('sha256').update(s).digest('hex');
const p=JSON.parse(read('parameters/H010_outgoing160_and_actual_165_iteration65_4f20805d.json'));
const manifest=readFileSync(join(base,p.source,'run.json'));
const oid=createHash('sha1').update('blob '+manifest.length+'\0').update(manifest).digest('hex');
if(manifest.length!==p.manifest.bytes||oid!==p.manifest.git_blob_sha1)throw Error('Changed measured producer');
const m=JSON.parse(manifest);
if(m.source_sha!==p.source_commit||Object.entries(p.files).some(([n,h])=>m.outputs[n]?.sha256!==h))throw Error('Source member mismatch');
writeFileSync(join(base,'results/source_receipts/H010_outgoing160_and_actual_165_iteration65_4f20805d.json'),JSON.stringify(receive(p,read,sha),null,2)+'\n');
