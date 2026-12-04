import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
const [project,registration,output,inputs]=process.argv.slice(2);
if (!project || !registration || !output) throw Error('Expected project, plan, receipt and optional staged source root');
const sha=b=>createHash('sha256').update(b).digest('hex');
const plan=JSON.parse(readFileSync(join(project,registration)));
const directory=join(inputs||project,plan.directory);
function read(name,expected) {
  const data=readFileSync(join(directory,name));
  assert.equal(sha(data),expected,name);
  return JSON.parse(data);
}
const manifest=read('run.json',plan.manifest_sha256);
const raw=readFileSync(join(directory,'run.json'));
assert.equal(raw.length,plan.manifest_bytes);
assert.equal(createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex'),plan.manifest_git_blob);
const [run,attempt,caseName]=plan.producer.split('/');
assert.deepEqual([manifest.run_id,manifest.attempt,manifest.case,manifest.source_sha,manifest.script_sha256,manifest.solver_step],
                 [run,attempt,caseName,plan.source_sha,plan.script_sha256,'success']);
const argv=manifest.job.args;
assert.equal(argv[argv.indexOf('--request-sha')+1],plan.physical_request_sha256);
const actualPlan=readFileSync(join(project,argv[argv.indexOf('--request')+1]));
assert.equal(sha(actualPlan),plan.physical_request_sha256);
const docs={};
for(const [name,digest] of Object.entries(plan.members)) {
  assert.equal(manifest.outputs[name].sha256,digest);
  docs[name]=read('output/'+name,digest);
}
const root='points/minimum_force/G3/';
const profile=docs['fixed_wall_force_profile.json'];
const previous=docs['actual_parent.json'];
const replay=docs[root+'incoming_tangent_replay.json'];
const m=docs[root+'progress.json'];
const stop=docs['incomplete.json'];
assert.equal(m.fixed_wall_profile_contract,profile.contract);
assert.deepEqual(profile.source_parent,previous.producer);
assert.equal(profile.source_parent.manifest_sha256,previous.manifest_sha256);
assert.equal(replay.original_source_index,profile.source_parent.index_sha256.full_section);
assert.ok(previous.unchanged_radial_rule && replay.replay_new_probes_on_original_matrix);
assert.equal(replay.direct_signed_block_reuse,false);
assert.deepEqual([m.mode,m.status,stop.status,m.K,m.M,m.angle_deg,m.order,m.reference_seed_h_mm],
                 ['reaction_minimum','outer_iteration_budget','time_budget',65,9,45,3,.034]);
assert.deepEqual([m.native_grid.q.shape,m.native_grid.u.shape],[[464],[128]]);
assert.deepEqual(m.solver_tolerances,{inner:1e-8,curvature:3e-6,force:1e-7});
assert.deepEqual(profile.by_rule,{});
assert.ok(!profile.well_saddle_pair_solved&&!profile.positive_wall_fold_solved);
assert.ok(!Object.keys(manifest.outputs).some(n=>n.includes('/G5/')||n.startsWith('points/left')||n.startsWith('points/right')));
const stateByX=new Map();
for(const [path,info] of Object.entries(manifest.outputs)) {
  if(path.startsWith(root+'states/')&&info.npy_raw_payload_sha256?.['jets.npy'] && info.npy_raw_payload_sha256?.['x.npy']){
    assert.ok(path.endsWith('/'+info.sha256+'.npz'));
    stateByX.set(info.npy_raw_payload_sha256['x.npy'],{path,sha256:info.sha256});
  }
}
const rows=m.trace.map((r,i,trace)=>{
  assert.equal(r.outer,i);
  assert.deepEqual([r.h_mm,r.physical_coefficients,r.all_fixed_coefficients,r.negative,r.near_zero],
                   [profile.h_mm,3744,3736,0,0]);
  assert.ok(r.fixed_section_minimum_resolved && r.projected_inf<m.solver_tolerances.inner);
  assert.ok(r.fixed_section_lambda_min>0 && Math.abs(r.actual_C_S_mm[0]-r.C_mm)<1e-9 && Math.abs(r.actual_C_S_mm[1])<1e-9);
  assert.ok(r.force_N>0 && r.relaxed_radial_force_N>m.solver_tolerances.force && r.k_N_per_mm>0);
  if(i===0) assert.equal(r.x_sha256,profile.source_parent.x_sha256);
  else assert.deepEqual([r.h_mm,r.C_mm],trace[i-1].trial_to_h_C_mm);
  const state=stateByX.get(r.x_sha256); assert.ok(state);
  const passes=[r.full_section_passes.at(-1),r.derivative_passes.at(-1)];
  assert.deepEqual(passes.map(p=>p.phase),[i?'full_section':'same_x_new_frame_probes','directional_derivatives']);
  for(const pass of passes) {
    assert.ok(pass.field_sha256===r.x_sha256 && pass.total_blocks===328 &&
              pass.restored_blocks+pass.new_completed_blocks===328 && pass.status==='complete');
  }
  return {iteration:i,C_mm:r.C_mm,C_over_natural_C:r.C_mm/m.natural_C_mm,x_sha256:r.x_sha256,
    archived_state:state,force_N:r.force_N,relaxed_radial_force_N:r.relaxed_radial_force_N,
    schur_N_per_mm:r.k_N_per_mm,direct_schur_N_per_mm:r.direct_schur_N_per_mm,
    dk_dC_N_per_mm2:r.directional_hessian_derivatives.richardson[0],
    dk_dC_half_full_difference_N_per_mm2:r.directional_hessian_derivatives.half_minus_full_abs[0],
    fixed_gradient_inf:r.projected_inf,fixed_gradient_l2:r.projected_l2,lowest_fixed_eigenvalue:r.fixed_section_lambda_min,
    energy_J:r.energy_J,membrane_J:r.membrane_J,bending_J:r.bending_J,
    mid_abs:r.mid_abs,exterior_abs:r.exterior_abs,interior_abs:r.interior_abs,
    predicted_h_C_increment_mm:r.predicted_correction_h_C_mm,actual_next_trial_h_C_mm:r.trial_to_h_C_mm??null,
    section_pass:passes[0].contract_sha256,derivative_pass:passes[1].contract_sha256};
});
assert.equal(rows.length,13);
const first=rows[0],last=rows.at(-1);
assert.deepEqual([m.h_mm,m.C_mm,m.x_sha256],[profile.h_mm,last.C_mm,last.x_sha256]);
assert.equal(m.latest_observation.x_sha256,m.x_sha256);
assert.equal(manifest.outputs[root+m.checkpoint_file].sha256,m.checkpoint_sha256);
assert.equal(manifest.outputs[root+m.checkpoint_file].npy_raw_payload_sha256['x.npy'],last.x_sha256);
const endIndices={};
for(const [phase,contract] of [['full_section',last.section_pass],['directional_derivatives',last.derivative_pass]]) {
  const prefix=root+'states/blocks/'+phase+'/', index=docs[prefix+'index.json'];
  assert.equal(index.contract_sha256,contract);
  assert.equal(index.completed,328);
  for(const parts of Object.values(index.members)) for(const part of parts) assert.equal(manifest.outputs[prefix+part.file].sha256,part.sha256);
  endIndices[phase]={contract,blocks:index.completed,index_sha256:plan.members[prefix+'index.json']};
}
assert.ok(rows.slice(0,-1).every(row=>row.dk_dC_N_per_mm2>0) && last.dk_dC_N_per_mm2<0);
const result={producer:plan.producer,artifact_bytes:plan.artifact_bytes,manifest_sha256:plan.manifest_sha256,
  source_sha:manifest.source_sha,script_sha256:manifest.script_sha256,physical_request_sha256:plan.physical_request_sha256,
  original_source:profile.source_parent,source_rule:'G3, original 48-ring model, 128 material angles',angle_deg:45,
  radial_K:65,angular_M:9,additional_material_directions:24,h_mm:profile.h_mm,natural_C_mm:m.natural_C_mm,
  physical_coordinates:3744,fixed_section_coordinates:3736,original_ring_q:m.original_ring_q,
  original_tolerances:m.solver_tolerances,source_contract:profile.contract,original_tangent_replay:replay,
  measured_fixed_sections:rows,final_checkpoint:{path:root+m.checkpoint_file,sha256:m.checkpoint_sha256,x_sha256:m.x_sha256,last_indices:endIndices},
  raw_force_range_N:[Math.min(...rows.map(r=>r.force_N)),Math.max(...rows.map(r=>r.force_N))],
  measured_schur_range_N_per_mm:[Math.min(...rows.map(r=>r.schur_N_per_mm)),Math.max(...rows.map(r=>r.schur_N_per_mm))],
  sections_within_curvature_tolerance:rows.filter(r=>r.schur_N_per_mm<m.solver_tolerances.curvature).length,
  dk_dC_sign_change_interval_C_mm:[last.C_mm,rows.at(-2).C_mm],first_C_mm:first.C_mm,last_C_mm:last.C_mm,
  G5_started:false,reaction_minimum_bracketed:false,well_saddle_pair:false,critical_wall_mm:null,stop:stop,
  scope:'The force and its relaxed slope are positive at the thirteen sampled G3 sections. The derivative of that slope changes sign in the final interval. No force extremum or two-root bracket has been located. The two flanks and G5 were not evaluated.'};
writeFileSync(output,JSON.stringify(result,null,2)+'\n');
