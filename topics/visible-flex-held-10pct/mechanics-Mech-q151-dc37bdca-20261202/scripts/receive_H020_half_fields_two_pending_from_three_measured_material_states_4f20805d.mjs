import fs from 'node:fs';
import crypto from 'node:crypto';
import path from 'node:path';

const plan = JSON.parse(fs.readFileSync(process.argv[2]));
function read(file, expected) {
  const raw = fs.readFileSync(file);
  if (raw.length !== expected.bytes || crypto.createHash('sha256').update(raw).digest('hex') !== expected.sha256) throw Error('Changed input '+file);
  return JSON.parse(raw);
}
const manifest = read(plan.run_json.path, plan.run_json);
const directory = path.join(path.dirname(plan.run_json.path), 'output');
const documents = Object.fromEntries(Object.entries(plan.files).map(([name, item]) => [name, read(path.join(directory, name), item)]));

function receive(plan,docs,manifest){
  if(manifest.source_sha!==plan.source||manifest.script_sha256!==plan.entry_sha256||manifest.solver_step!=='success')throw Error('Different original execution');
  const result=docs['joint_results.json'],identity=docs['joint_identity.json'],mapped=docs['mapped_execution.json'];
  if(result.contract!==plan.contract||identity.contract!==result.contract||identity.h_mm!==.2||mapped.physical_plan_sha256!==plan.physical_plan_sha256||mapped.execution_plan_sha256!==plan.plan_sha256)throw Error('Invalid physical frame');
  const fields=plan.previously_assessed_degrees.map(degree=>{
    const key='H150_h020-a'+degree+'-i12',member='fields/a'+degree+'/result.json';
    const point=docs[member],row=result.assessed[key];
    if(!row.stationary_at_both_rules||row.document_sha256!==plan.files[member].sha256||row.x!==point.field.x_sha256||!point.source_stationarity_pass||point.controls.degree!==degree||point.field.npz_sha256!==manifest.outputs[point.field.member].sha256)throw Error('Changed field '+key);
    const sources={};
    for(const label of ['G3','G5']){
      const r=point.source[label];
      if(!r.all_three_stationarity_pass||!r.constraint_pose_pass||Math.max(r.projected_inf,r.legacy_L2_retained_projected_inf,r.canonical_fixed_projected_inf)>r.stationarity_gate)throw Error('Field stationarity mismatch '+key+' '+label);
      sources[label]={projected_inf:r.projected_inf,retained_projected_inf:r.legacy_L2_retained_projected_inf,canonical_projected_inf:r.canonical_fixed_projected_inf,C_mm:r.C_mm,S_mm:r.S_mm,pose_error:r.pose_error};
    }
    if(Object.keys(row.G3_to_G5).length!==12||!Object.values(row.G3_to_G5).every(q=>q.passes_2pct)||JSON.stringify(row.old_to_new_G5)!==JSON.stringify(point.old_to_new_at_G5))throw Error('Changed response comparison '+key);
    return {degree,x_sha256:row.x,target_mm:point.controls.target_mm,sources,source_pair:row.G3_to_G5,original_to_current_G5:row.old_to_new_G5,failed_material_responses:Object.entries(row.old_to_new_G5).filter(([,q])=>!q.passes_2pct).map(([k])=>k)};
  });
  const pending=plan.pending.map(s=>{
    const prefix='fields/a'+s.degree+'/',pr=docs[prefix+'progress.json'];
    if(pr.field.x_sha256!==s.x||pr.field.iteration!==s.iteration||pr.sample_witness.x_sha256!==s.x||manifest.outputs[pr.field.member].sha256!==pr.field.npz_sha256)throw Error('Changed continuation '+s.degree);
    if(s.degree===0&&(!pr.G3_valid||!result.pending.some(q=>q.reason.includes('block '+s.G5_cursor))))throw Error('Fine source cursor mismatch');
    if(s.degree===45){const c=docs[prefix+'corrector_resume_cache.json'];if(pr.G3_valid||c.iteration!==s.iteration||!c.has_BFGS_inverse||c.array.sha256!==manifest.outputs[s.gradient_inverse].sha256)throw Error('Current finite-gradient cache mismatch');}
    return {...s,G3_projected_inf:pr.G3.projected_inf,G3_status:pr.status};
  });
  return {producer:plan.producer,source:plan.source,job_id:plan.job_id,source_publication:plan.publication,physical_contract:result.contract,h_mm:identity.h_mm,physical_dimension:identity.physical_dimension,fixed_amplitude_directions:identity.fixed_amplitude_directions,fields,pending,full_deformed_stability_assessed:result.deformed_stability_assessed,all_five_stationary:result.all_five_stationary};
}

const output = JSON.stringify(receive(plan, documents, manifest), null, 2) + '\n';
if (process.argv[3]) fs.writeFileSync(process.argv[3], output);
else process.stdout.write(output);
