function summarize(p,s){
 const m=s['G3/progress.json'], id=s['continuation_identity.json'], stop=s['incomplete.json'];
 assert.equal(m.angular_extension_contract,id.contract);
 assert.equal(id.request_sha256,p.physical_plan_sha256);
 assert.deepEqual([m.native_grid.u.shape,m.native_grid.q.shape,m.angle_deg,m.order,m.K,m.M,m.reference_seed_h_mm],[[128],[616],90,3,65,9,.024]);
 assert.equal(stop.status,'time_budget');
 assert.equal(m.status,'pre_relaxing_source_section');
 assert.equal(m.latest_observation.x_sha256,m.x_sha256);
 assert.deepEqual(m.solver_tolerances,{force:1e-7,curvature:3e-6,inner:1e-8});
 const raw=m.trace;
 assert.equal(raw.length,5);
 assert.equal(raw[0].x_sha256,p.previous_checkpoint_x_sha256);
 const sections=raw.map((r,i)=>{
   assert.equal(r.outer,i);
   assert.equal(r.all_fixed_coefficients,3736);
   assert.equal(r.physical_coefficients,3744);
   assert.ok(r.projected_inf<m.solver_tolerances.inner && r.fixed_section_lambda_min>0 && r.negative===0 && r.near_zero===0);
   for (const [key,name] of [['full_section_passes','full_section'],['derivative_passes','directional_derivatives']]){
     const scopes=r[key]; assert.ok(scopes.some(x=>x.field_sha256===r.x_sha256 && x.phase===name && x.total_blocks===328 &&
        x.status==='complete' && x.restored_blocks+x.new_completed_blocks===328));
   }
   assert.ok(r.force_N>0 && r.relaxed_radial_force_N>0 && r.k_N_per_mm>0);
   assert.ok(r.predicted_correction_h_C_mm[0]/r.h_mm < -.25);
   assert.ok(Math.abs(r.trial_to_h_C_mm[0]/r.h_mm-.97)<1e-12);
   if(i)assert.deepEqual([r.h_mm,r.C_mm],raw[i-1].trial_to_h_C_mm);
   return {outer:r.outer,inner:r.inner,h_mm:r.h_mm,C_mm:r.C_mm,x_sha256:r.x_sha256,
     total_J:r.energy_J,membrane_J:r.membrane_J,bending_J:r.bending_J,mid_abs:r.mid_abs,exterior_abs:r.exterior_abs,interior_abs:r.interior_abs,
     radial_force_N:r.force_N,relaxed_radial_force_N:r.relaxed_radial_force_N,unshifted_schur_N_per_mm:r.k_N_per_mm,
     relaxed_force_over_h3:r.relaxed_radial_force_N/r.h_mm**3,schur_over_h3:r.k_N_per_mm/r.h_mm**3,
     fixed_projected_inf:r.projected_inf,fixed_projected_l2:r.projected_l2,lowest_fixed_eigenvalue:r.fixed_section_lambda_min,
     negative:r.negative,near_zero:r.near_zero,predicted_h_C_increment_mm:r.predicted_correction_h_C_mm,
     actual_next_trial_h_C_mm:r.trial_to_h_C_mm,signed_full_section:r.full_section_passes.at(-1).contract_sha256,
     full_source_restored_blocks:r.full_section_passes.at(-1).restored_blocks,
     signed_directional_derivatives:r.derivative_passes.at(-1).contract_sha256};
 });
 assert.deepEqual([m.h_mm,m.C_mm],raw.at(-1).trial_to_h_C_mm);
 const checkpoints={};
 for(const [name,coverage] of Object.entries(m.source_block_coverage)){
   const key='G3/states/blocks/'+name+'/index.json';
   const index=s[key]; assert.equal(index.contract_sha256,coverage.contract_sha256);
   assert.equal(p.members[key],coverage.index_sha256);
   assert.equal(index.completed,coverage.completed_blocks);
   assert.equal(index.completed,328);
   checkpoints[name]={index:key,sha256:coverage.index_sha256,contract:index.contract_sha256,source_blocks:index.completed,
                       member_groups:Object.keys(index.members)};
 }
 assert.equal(checkpoints.full_section.contract,sections.at(-1).signed_full_section);
 assert.equal(checkpoints.directional_derivatives.contract,sections.at(-1).signed_directional_derivatives);
 return {producer:p.producer,source_sha:p.source_sha,job_id:p.job_id,run_manifest_sha256:p.manifest_sha256,run_manifest_git_blob_sha1:p.manifest_git_blob_sha1,
   request_sha256:p.physical_plan_sha256,earlier_actual_checkpoint:p.previous_producer,original_F15_center:id.original_center,
   angle_deg:90,original_grid:[64,128,25,5],native_material_arrays:m.native_grid,K:m.K,M:m.M,original_ring_q:m.original_ring_q,
   actual_physical_coordinates:3744,all_fixed_coordinates:3736,numerical_tolerances:m.solver_tolerances,
   source_G3_fixed_sections:sections,current_trial:{h_mm:m.h_mm,C_mm:m.C_mm,x_sha256:m.x_sha256,
      checkpoint_file:'G3/'+m.checkpoint_file,checkpoint_sha256:m.checkpoint_sha256,status:m.status,
      projected_inf:m.latest_observation.projected_inf,projected_l2:m.latest_observation.history.at(-1).projected_l2},
   original_block_incompatibilities_recorded:m.incompatible_block_index_count,latest_signed_indices:checkpoints,
   original_numerical_stop:stop.reason,source_G5_started:false,genuine_center_established:false,
   same_h_well_saddle_measured:false,critical_h_mm:null,branch_side_certified:false,
   scope:'Five measured positive G3 fixed-amplitude sections along limited wall-thickness steps. The curvature and force are still positive. The final pre-relaxation field has not passed its fixed-section force gate.'};
}

import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {join,resolve} from 'node:path';
const [project,registration,output,inputRoot]=process.argv.slice(2);
if(!project||!registration||!output)throw Error('Expected project, registration, receipt and optional staged run directory');
const reg=JSON.parse(readFileSync(resolve(project,registration)));
const root=join(inputRoot||project,reg.directory);
const raw=readFileSync(join(root,'run.json'));
const digest=(b)=>createHash('sha256').update(b).digest('hex');
assert.equal(createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex'),reg.manifest_git_blob_sha1);
assert.equal(raw.length,reg.manifest_bytes);assert.equal(digest(raw),reg.manifest_sha256);
const mf=JSON.parse(raw);
const [run,attempt,caseName]=reg.producer.split('/');
assert.deepEqual([String(mf.run_id),String(mf.attempt),mf.case,mf.source_sha,mf.script_sha256,mf.solver_step],
                 [run,attempt,caseName,reg.source_sha,reg.entry_sha256,'success']);
assert.equal(mf.job.args[mf.job.args.indexOf('--request-sha')+1],reg.physical_plan_sha256);
assert.equal(mf.job.args[mf.job.args.indexOf('--resume')+1],reg.previous_producer);
const actualPlan=readFileSync(join(project,mf.job.args[mf.job.args.indexOf('--request')+1]));
assert.equal(digest(actualPlan),reg.physical_plan_sha256);
const centerPlan=JSON.parse(actualPlan);const originalPlan=readFileSync(join(project,centerPlan.fold_plan));
assert.equal(digest(originalPlan),centerPlan.fold_plan_sha256);
assert.deepEqual(JSON.parse(originalPlan).original_grid,[64,128,25,5]);
assert.ok(!Object.hasOwn(mf.outputs,'rule_pair.json')&&!Object.keys(mf.outputs).some(k=>k.startsWith('G5/')));
const docs={};
for(const [n,sha] of Object.entries(reg.members)){
 const body=readFileSync(join(root,'output',n));assert.equal(digest(body),sha);assert.equal(mf.outputs[n].sha256,sha);docs[n]=JSON.parse(body);
 if(n.endsWith('/index.json'))for(const spans of Object.values(docs[n].members))for(const item of spans){
   const member=n.slice(0,-'index.json'.length)+item.file;assert.equal(mf.outputs[member].sha256,item.sha256);
 }
}
const checked=summarize(reg,docs);
const tr=checked.current_trial;
assert.equal(mf.outputs[tr.checkpoint_file].sha256,tr.checkpoint_sha256);
assert.equal(mf.outputs[tr.checkpoint_file].npy_raw_payload_sha256['x.npy'],tr.x_sha256);
writeFileSync(output,JSON.stringify(checked,null,2)+'\n');
