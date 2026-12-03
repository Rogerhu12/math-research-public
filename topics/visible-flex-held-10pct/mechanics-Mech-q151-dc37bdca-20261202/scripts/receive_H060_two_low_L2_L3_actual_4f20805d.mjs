import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';

function receive(files,hash) {
  const inputs=[{"key":"run","path":"results/runs/47122671430/extension-1-H060-actual-L2-zero-well-to-broad-L3-plus-H080-archive/run.json","bytes":7668,"sha256":"6a6c084d67d10ce12abe3343999440c8a77ccb31c50d68ee83a76b1970d7bb79"},{"key":"progress","path":"results/runs/47122671430/extension-1-H060-actual-L2-zero-well-to-broad-L3-plus-H080-archive/output/anchor_progress.json","bytes":38249,"sha256":"5cc8493e5301354ea1aa91d8686b8e48c1857602fe460e1bc29bfbe56d315b81"},{"key":"well30","path":"results/runs/47122671430/extension-1-H060-actual-L2-zero-well-to-broad-L3-plus-H080-archive/output/well30_L3_result.json","bytes":23858,"sha256":"141555ca6a4db6ab26d1ac14693c695cc64a736204b127e2a38867254680394a"},{"key":"zero90","path":"results/runs/47122671430/extension-1-H060-actual-L2-zero-well-to-broad-L3-plus-H080-archive/output/zero90_L3_result.json","bytes":22624,"sha256":"51c0a5e03be6edb79ea6e91ca426818c305342136a63447ba1a5366e2f44b471"},{"key":"well30_peaks","path":"results/runs/47122671430/extension-1-H060-actual-L2-zero-well-to-broad-L3-plus-H080-archive/output/peaks/well30_pair.json","bytes":5341,"sha256":"8bf9f9a2bd5e8758297312203d4f75433897303fbda0632a83a61152aec0d5d6"},{"key":"zero90_peaks","path":"results/runs/47122671430/extension-1-H060-actual-L2-zero-well-to-broad-L3-plus-H080-archive/output/peaks/zero90_pair.json","bytes":5166,"sha256":"6554f5707d9dd0350c1402c79553332ebfb99604bf8843d1b3b2f79d000b6efb"}];
  const need=(ok,msg)=>{if(!ok)throw Error(msg);};
  const close=(a,b,tol=1e-11)=>Math.abs(a-b)<=tol*Math.max(1,Math.abs(a),Math.abs(b));
  const raw={};for(const e of inputs){const text=files[e.key];need(typeof text==='string'&&hash(text)===e.sha256,'Signed input mismatch '+e.key);need(unescape(encodeURIComponent(text)).length===e.bytes,'Input bytes '+e.key);raw[e.key]=JSON.parse(text);}
  const run=raw.run,state=raw.progress;
  need(String(run.run_id)==='47122671430'&&run.source_sha==='aa3a8472cd7ed0a8da9dd622c07c809a09a427b9','Producer mismatch');
  need(run.script_sha256==='9614f9a3bca36c9e21f23cbf3ad2fd69313d546156644ea8a81573a33a2711ae'&&run.solver_step==='success','Producer script/status');
  need(state.contract==='df7c87ffa072f7988771a90c3d6e1860ba29e3269a4f20ff8b8e30abe91e74cb'&&state.complete===true,'State/contract incomplete');
  for(const e of inputs.filter(x=>x.key!=='run')){const member=e.path.split('/output/')[1],registered=run.outputs[member];need(registered&&registered.bytes===e.bytes&&registered.sha256===e.sha256,'Run manifest mismatch '+member);}
  function comparison(v,label){
    need(Number.isFinite(v.coarse)&&Number.isFinite(v.fine),'Nonfinite comparison '+label);
    const abs=Math.abs(v.coarse-v.fine);need(close(abs,v.absolute_difference,1e-13),'Absolute comparison '+label);
    const key='relative_to_abs_fine' in v?'relative_to_abs_fine':'relative_to_fine',flag='passes_fine_2pct' in v?'passes_fine_2pct':'passes_2pct';
    if(v.fine!==0){const rel=abs/Math.abs(v.fine);need(close(rel,v[key],1e-12),'Relative comparison '+label);need(v[flag]===(rel<=0.02),'2pct flag '+label);}
    return {...v};
  }
  const cases=[];
  for(const name of ['well30','zero90']){
    const r=raw[name],p=raw[name+'_peaks'];
    need(r.name===name&&r.source_contract===state.contract&&r.field.contract===state.contract,'Result identity '+name);
    need(r.physical_size===3447&&r.all_original_L2_coordinates_retained===true&&r.embedding.old_dimension===2985&&r.embedding.new_dimension===3447,'Nested space '+name);
    need(r.source_parent.x_sha256===r.embedding.source_x_sha256&&p.parent.x_sha256===r.embedding.embedded_x_sha256&&p.target.x_sha256===r.field.x_sha256,'Actual field chain '+name);
    const manifest=run.outputs[r.field.member];need(manifest&&manifest.sha256===r.field.npz_sha256&&manifest.npy_raw_payload_sha256['x.npy']===r.field.x_sha256,'Actual NPZ registration '+name);
    need(r.sampled_peak_pair.sha256===inputs.find(x=>x.key===name+'_peaks').sha256,'Peak payload identity '+name);
    need(r.embedding.six_jet_relative.every(x=>x<=1e-9)&&r.embedding.old_material_control_difference_mm<=1e-9&&r.embedding.original_gauge_difference<=1e-9&&r.embedding.independent_local_adjoint_relative<=1e-9,'Same-field embedding '+name);
    for(const level of ['G3','G5']){const q=r[level];need(q.stationarity_gate===0.00002&&q.stationarity_pass&&q.projected_inf<=0.00002&&q.retained_L2_reference_projected_inf<=0.00002&&q.constraint_pose_pass,'Source equilibrium '+name+'/'+level);need(close(q.membrane_J+q.bending_J,q.total_J,1e-13),'Energy components '+name+'/'+level);}
    for(const table of ['G3_G5','L2_L3_G5','L2_L3_with_q0_and_original_ring']){for(const [k,v]of Object.entries(r[table].values))comparison(v,name+'/'+table+'/'+k);need(r[table].all_required_adjacent_2pct,'Required quantity axis '+name+'/'+table);}
    for(const which of ['parent','target']){need(p[which].angular_pass===true,'Angular reading '+name+'/'+which);for(const[k,v]of Object.entries(p[which].angular_adjacent))comparison(v,name+'/'+which+'/'+k);}
    for(const[k,v]of Object.entries(p.displacement))comparison(v,name+'/peak_space/'+k);
    need(Object.values(p.displacement).every(v=>v.passes_2pct===true),'Physical face space '+name);
    need(r.actual_deformed_source_spectrum_computed===false&&r.local_minimum_classification_not_assumed===true,'Uncomputed spectrum boundary '+name);
    need(r.peak_reading_axes_pass&&r.all_listed_source_and_space_physics_pass&&r.source_gradient_and_body_control_pass,'Producer qualification '+name);
    cases.push({name,controls:name==='well30'?'alpha30 S=0; C free, C>=0':'alpha90 C=0,S=0',field:r.field,parent:r.source_parent,actual_embedding:r.embedding,physical_coordinates:3447,rigid_gauges:6,
      G3:r.G3,G5:r.G5,source_comparison:r.G3_G5,meridian_L2_L3:r.L2_L3_G5,meridian_with_original_ring_and_q0:r.L2_L3_with_q0_and_original_ring,
      physical_peaks_parent:p.parent,physical_peaks_target:p.target,physical_peak_space_comparison:p.displacement,
      B_registration_current:r.material_B_registration[r.field.x_sha256],
      acceptance:{source_equilibrium_and_constraints:true,source_quantities:true,meridian_displacement_quantities:true,each_physical_face_peak_space:true,angular_peak_reading:true,circumferential_displacement_M5_successor:false,deformed_full_spectrum:false,local_minimum_not_claimed:true}});
  }
  const natural=state.source_natural_metric,ng=run.outputs[natural.field];need(ng&&ng.sha256===natural.npz_sha256,'Natural matrix archived hash');
  need(natural.source_blocks===328&&natural.original_raw_matrix_hash_matches&&natural.physical_matrix_sha256===natural.original_matrix_sha256&&natural.used_as_metric_only===true,'Shared actual natural metric');
  const receipt={schema:'q151-H060-two-low-actual-L3-reception-v1',session:'Mech-q151-4f20805d-20261202',source:{run_id:47122671430,job_id:144310667960,producer_commit:run.source_sha,artifact_id:15730129569,artifact_bytes:64193442,artifact_zip_sha256:'8070e4f0349dbbfc9d46956aed3ab6f2992f5fd81ac40feb77df3d7cd35113da',script:run.job.script,script_sha256:run.script_sha256,request_sha256:run.request_sha256,plan_sha256:state.request_sha256,source_contract:state.contract},signed_small_inputs:inputs,
    model:{geometry:'H150',thickness_mm:0.6,E_MPa:1300,nu:0.38,material:'PA12; material-linear geometric-nonlinear Koiter',material_rings:48,native_angles:128,K:57,M:5,F:15},
    cases,natural_metric:{...natural,conditioning:state.natural_reference_conditioning,large_npz_available_only_as_Actions_artifact:true,receiver_did_not_redownload_large_arrays:true},
    same_L3_endpoint_difference_J:cases[1].G5.total_J-cases[0].G5.total_J,endpoint_difference_is_escape_barrier:false,
    new_equilibria_performed_by_receiver:0,new_energy_gradient_or_Hessian_integrations_by_receiver:0,validation_scope:'Checks signed small files, producer manifest identities, actual parent/target/control lineage, recomputed adjacent comparisons and explicit acceptance boundaries. Large NPZ payloads are producer-verified; this reader does not claim an independent binary reread.',
    completed_axes_stop_here:['G3/G5 source equilibrium and necessary quantities at these two actual fields','L2/L3 meridian displacement quantities at these two fields','128/256 whole-field angular peak reading'],remaining_axes:['circumferential displacement space','actual deformed-source stability','other states and path junctions as separately recorded']};
  const header=['name','source_run','source_job','source_commit','x_sha256','rule','C_mm','C_over_C0','membrane_J','bending_J','total_J','torque_Nm','C_reaction_N','projected_inf','retained_L2_projected_inf','physical_mid_abs','physical_exterior_abs','physical_interior_abs','physical_surface_abs','B_registered_rms_mm','circumferential_displacement_passed','deformed_spectrum_computed'];
  const lines=[header.join(',')];for(const c of cases)for(const rule of ['G3','G5']){const q=c[rule],p=c.physical_peaks_target.peaks;lines.push([c.name,47122671430,144310667960,run.source_sha,c.field.x_sha256,rule,q.C_mm,q.C_over_C0,q.membrane_J,q.bending_J,q.total_J,q.torque_Nm??'',q.C_reaction_N??'',q.projected_inf,q.retained_L2_reference_projected_inf,p.mid.value,p.exterior.value,p.interior.value,p.surface.value,c.B_registration_current[rule].B_registered_rms_mm,false,false].join(','));}
  return {receipt,csv:lines.join('\n')+'\n'};
}

const root=resolve(process.argv[2]||resolve(dirname(fileURLToPath(import.meta.url)),'..'));
const inputs=[{"key":"run","path":"results/runs/47122671430/extension-1-H060-actual-L2-zero-well-to-broad-L3-plus-H080-archive/run.json","bytes":7668,"sha256":"6a6c084d67d10ce12abe3343999440c8a77ccb31c50d68ee83a76b1970d7bb79"},{"key":"progress","path":"results/runs/47122671430/extension-1-H060-actual-L2-zero-well-to-broad-L3-plus-H080-archive/output/anchor_progress.json","bytes":38249,"sha256":"5cc8493e5301354ea1aa91d8686b8e48c1857602fe460e1bc29bfbe56d315b81"},{"key":"well30","path":"results/runs/47122671430/extension-1-H060-actual-L2-zero-well-to-broad-L3-plus-H080-archive/output/well30_L3_result.json","bytes":23858,"sha256":"141555ca6a4db6ab26d1ac14693c695cc64a736204b127e2a38867254680394a"},{"key":"zero90","path":"results/runs/47122671430/extension-1-H060-actual-L2-zero-well-to-broad-L3-plus-H080-archive/output/zero90_L3_result.json","bytes":22624,"sha256":"51c0a5e03be6edb79ea6e91ca426818c305342136a63447ba1a5366e2f44b471"},{"key":"well30_peaks","path":"results/runs/47122671430/extension-1-H060-actual-L2-zero-well-to-broad-L3-plus-H080-archive/output/peaks/well30_pair.json","bytes":5341,"sha256":"8bf9f9a2bd5e8758297312203d4f75433897303fbda0632a83a61152aec0d5d6"},{"key":"zero90_peaks","path":"results/runs/47122671430/extension-1-H060-actual-L2-zero-well-to-broad-L3-plus-H080-archive/output/peaks/zero90_pair.json","bytes":5166,"sha256":"6554f5707d9dd0350c1402c79553332ebfb99604bf8843d1b3b2f79d000b6efb"}];
const files=Object.fromEntries(inputs.map(v=>[v.key,readFileSync(resolve(root,v.path),'utf8')]));
const hash=text=>createHash('sha256').update(text,'utf8').digest('hex');
const got=receive(files,hash);
writeFileSync(resolve(root,'results/free_shell_H060_two_low_L2_L3_actual_received_4f20805d.json'),JSON.stringify(got.receipt,null,2)+'\n');
writeFileSync(resolve(root,'results/free_shell_H060_two_low_L2_L3_actual_received_4f20805d.csv'),got.csv);
console.log(JSON.stringify({cases:got.receipt.cases.length,source_run:got.receipt.source.run_id,remaining:got.receipt.remaining_axes}));
