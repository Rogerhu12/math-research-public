import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';

// Invoke from the engineering directory: node scripts/contact_held_measured_neighbors_4f20805d.mjs parameters/REGISTRATION.json . results/OUTPUT.json
const hash=s=>createHash('sha256').update(s).digest('hex');
function check(ok,message){if(!ok)throw new Error(message)}
function equal(a,b,message){
 const stable=x=>JSON.stringify(x,(k,v)=>v&&!Array.isArray(v)&&typeof v==='object'?Object.fromEntries(Object.entries(v).sort(([i],[j])=>i.localeCompare(j))):v);
 check(stable(a)===stable(b),message);
}
function adjacent(table,names){
 const items={};
 for(const name of names){
  const v=table[name];check(v&&Number.isFinite(v.coarse)&&Number.isFinite(v.fine),'missing neighbor '+name);
  const absolute=Math.abs(v.fine-v.coarse),relative=v.fine?absolute/Math.abs(v.fine):null;
  check(relative===null?v.relative_to_fine===null:Math.abs(relative-v.relative_to_fine)<=1e-12*Math.max(1,relative),'fine denominator '+name);
  items[name]={coarse:v.coarse,fine:v.fine,absolute,relative_to_fine:relative,within_two_percent:relative===null?null:relative<=.02};
 }
 return {items,failed:Object.keys(items).filter(k=>items[k].within_two_percent===false),zero_denominator:Object.keys(items).filter(k=>items[k].within_two_percent===null)};
}
function receive(d,read,H){
 const runPath='results/runs/'+d.run_id+'/extension-1-'+d.case+'/';
 const runText=read(runPath+'run.json'),r=JSON.parse(runText),args=r.job.args;
 equal([r.run_id,r.case,r.source_sha,r.script_sha256,H(runText)],[d.run_id,d.case,d.head_sha,d.worker_sha256,d.run_sha256],'different Actions run');
 const ppath=args[args.indexOf('--plan')+1].replace('{task}/',''),pt=read(ppath),plan=JSON.parse(pt);equal(H(pt),args[args.indexOf('--plan-sha256')+1],'plan bytes');
 function official(n){const v=read(runPath+'output/'+n);equal(H(v),r.outputs[n].sha256,'member '+n);return JSON.parse(v)}
 const s=official('ritz_summary.json'),sp=official(d.spectrum_member).spectrum,progress=official('progress.json');
 equal(s.plan_sha256,H(pt),'plan source');equal(s.parent,plan.anchor,'accepted parent');equal(s.producer_sha256,r.script_sha256,'worker');
 const e=r.outputs[s.endpoint],x=s.final.x_sha256,ds=s.final.d_sha256;
 equal([e.npy_raw_payload_sha256['x.npy'],e.npy_raw_payload_sha256['d.npy'],e.sha256],[x,ds,progress.state_sha256],'signed endpoint coefficients');
 equal(progress.observed,s.final,'registered observation');equal(progress.origin,s.parent,'registered history');equal(s.detailed_sha256,r.outputs['ritz_result.json'].sha256,'complete detail');
 const a=d.artifact;equal([a.workflow_run.id,a.workflow_run.head_sha,a.name],[Number(d.run_id),d.head_sha,'q151-extension-'+d.run_id+'-1-'+d.case],'different artifact');
 check(/^sha256:[a-f0-9]{64}$/.test(a.digest)&&a.id>0&&a.size_in_bytes>0,'archive metadata');
 const sc=s.spectrum_head,n=s.inclusion.fine_coordinates,oldShell=s.inclusion.old_allowed,shell=s.inclusion.fine_allowed,b=s.finger_stiffness_N_per_mm!==undefined?2:0;
 equal([s.stage,s.inclusion.old_columns_retained_exact,s.old_full_allowed,s.fine_full_allowed,n-6,sc.dimension],[ 'complete',true,oldShell+b,shell+b,shell,shell+b],'nesting or full dimension');
 equal(s.spectrum_sha256,r.outputs[d.spectrum_member].sha256,'full spectrum member');for(const[k,v]of Object.entries(sc))equal(sp[k],v,'spectrum '+k);
 const eigen=sp.sorted_eigenvalues;check(eigen.length===sc.dimension&&eigen.every((x,i)=>Number.isFinite(x)&&(!i||x>=eigen[i-1]))&&eigen[0]===sc.active_side_lowest,'all sorted allowed eigenvalues');
 const files=s.terminal_arrays.files,shape={A:[6,n],shell_gradient:[n],contact_gradient:[n],contact_travel_gradient:[2],projected_total:[sc.dimension]};
 shape[b?'spring_gradient':'fixed_gap_travel']=[2];for(const[k,width] of [['W',shell],['H0',n]])for(let at=0;at<n;at+=d.matrix_block_rows)shape[k+'_rows_'+at]=[Math.min(d.matrix_block_rows,n-at),width];
 for(const[k,dims] of Object.entries(shape)){const spec=files[k];equal(spec.shape,dims,'shape '+k);const m=r.outputs[spec.path];equal([m.sha256,m.npy_raw_payload_sha256['values.npy']],[spec.npz_sha256,spec.raw_sha256],'array '+k);}
 equal([s.terminal_arrays.x_sha256,s.terminal_arrays.d_sha256,s.target_frame_identity.A_sha256,s.target_frame_identity.W_sha256],[x,ds,progress.model_contract.A_sha256,progress.model_contract.W_sha256],'registered frame');
 const names=['finger_N_0','finger_N_1','drive_torque_Nm','membrane_J','bending_J','shell_J','total_potential_J','C_over_C0','amplitude_ratio',...(b?['finger_J','plus_travel_mm','minus_travel_mm']:[])];
 const face=['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain'];
 const source={};for(const k of ['g3t512','g5t256']){const z=s.source_axes[k];source[k]={projected_inf:z.projected_inf,stationary:z.stationary,quantities:adjacent(z.physics,[...names,...face])};}
 const sampling={};for(const k of ['radial','angular'])sampling[k]=adjacent(s.face_sampling[k].items,['membrane_J','bending_J','shell_J',...face]);
 const control=progress.model_contract;
 return {schema:'q151-hand-current-source-nested-neighbor-reception-v1',source:{run:r.run_id,job:d.job_id,case:r.case,producer:r.source_sha,worker_sha256:r.script_sha256,plan_sha256:H(pt),run_sha256:H(runText),small_head_sha256:r.outputs['ritz_summary.json'].sha256,detailed_sha256:s.detailed_sha256,progress_sha256:r.outputs['progress.json'].sha256,artifact_id:a.id,archive_bytes:a.size_in_bytes,archive_sha256:a.digest.slice(7)},original_parent:s.parent,radial:[s.old_K??s.fixed_K,s.target_K??s.fixed_K],angular:[s.old_M??s.fixed_M,s.target_M??s.fixed_M],contact:{nr:control.contact_radial,nt:control.contact_angular,penalty_N_per_mm3:control.penalty},endpoint:s.endpoint,endpoint_sha256:e.sha256,current:s.final,old_spectrum:s.old_spectrum,current_spectrum:sc,spectrum_sha256:s.spectrum_sha256,eigenvalue_count:eigen.length,highest_eigenvalue:eigen.at(-1),registered_array_count:Object.keys(shape).length,frame:s.target_frame_identity,inclusion:s.inclusion,source_checks:source,adjacent_physics:adjacent(s.quantities_adjacent,names),adjacent_face_peaks:adjacent(s.face_adjacent,face),face_sampling:sampling,comparison_grid:s.face_comparison_grid??d.face_grid,current_hand:s.current_hand,switch_read:s.spectrum_refinement??s.spectrum_switch_refinement??null,actual_same_field_pad:s.moving_pad_same_field??null,virtual_opposite:s.opposite_control??null,timing_seconds:s.timing_s,scope:'Measurements at this signed physical history, contact operator and space only. Archive member digests are read from its producer. Large binary members are verified by the subsequent physical loader.'};
}
const [descriptor,root,out]=process.argv.slice(2);
const registration=JSON.parse(readFileSync(descriptor,'utf8'));
writeFileSync(out,JSON.stringify(receive(registration,p=>readFileSync(join(root,p),'utf8'),hash),null,2)+'\n');
