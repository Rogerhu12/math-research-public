import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';

export function build(templateText,runText,wrapperText,artifact,relativeReceipt) {
  const hash=s=>createHash('sha256').update(s).digest('hex');
  const base=JSON.parse(templateText),run=JSON.parse(runText),wrapper=JSON.parse(wrapperText);
  const id=run.case;
  const match=/^contact-h(040|080)-(fixed|compliant)-(free|sync)-L2$/.exec(id);
  assert.ok(match,'Expected an original H150 h=0.4 or 0.8 mm fixed/compliant loaded case');
  assert.equal(run.run_id,base.run_id);assert.equal(run.attempt,base.attempt);
  assert.equal(run.source_sha,base.source_commit);assert.equal(run.solver_step,'failure');
  assert.equal(run.source_recovery,'success');
  assert.deepEqual(run.source_fields_sha256,base.source_fields_sha256);
  assert.equal(run.outputs['contact_run.json'].sha256,hash(wrapperText));
  assert.equal(run.outputs['contact_run.json'].bytes,Buffer.byteLength(wrapperText));
  assert.equal(run.job.script,'contact_run_4f20805d.py');
  assert.equal(wrapper.status,'time budget exhausted');assert.equal(wrapper.stage,'cycle');
  const like=id.replace('h'+match[1],'h020'),older=base.parents[like];
  assert.ok(older);
  const recipe={...older.original_job,name:id,args:[...older.original_job.args]};
  const h=Number(match[1])/100,ix=recipe.args.indexOf('--h')+1;assert.ok(ix>0);
  recipe.args[ix]=String(h);assert.deepEqual(recipe,run.job);
  const originalRequest=structuredClone(older.wrapper_request);
  originalRequest.cycle_args[originalRequest.cycle_args.indexOf('--h')+1]=String(h);
  assert.deepEqual(wrapper.request,originalRequest);
  assert.equal(artifact.name,'q151-extension-'+run.run_id+'-'+run.attempt+'-'+id);
  assert.match(artifact.digest,/^sha256:[0-9a-f]{64}$/);
  const n=wrapper.loaded_count,m=wrapper.releases_saved;
  assert.ok(Number.isInteger(n) && n>0 && n<=145 && Number.isInteger(m) && m>=0 && (m===0 || n===145));
  if(wrapper.releases_without_saved_coefficients!==undefined)assert.equal(wrapper.releases_without_saved_coefficients,0);
  assert.equal(wrapper.state_archive_sha256,run.outputs['states.npz'].sha256);
  assert.equal(wrapper.cycle_sha256,run.outputs['cycle.json'].sha256);
  for(const k of ['states.npz','cycle.json','trace.csv'])assert.ok(run.outputs[k].bytes>0 && run.outputs[k].sha256.length===64);
  const last=n-1,stageAngle=i=>i<=72?5*i:360-5*(i-72);
  const parent={artifact_id:artifact.id,zip_sha256:artifact.digest.slice(7),artifact_bytes:artifact.size_in_bytes,
    run_receipt_path:relativeReceipt,run_receipt_sha256:hash(runText),outputs:run.outputs,
    cycle_args:originalRequest.cycle_args,original_job:run.job,wrapper_request:originalRequest,
    parameters:{...older.parameters,h},n_shell_dofs:older.n_shell_dofs,planned_loaded_count:145,
    loaded_count:n,last_index:last,last_theta_deg:stageAngle(last),next_index:n<145?n:null,
    next_theta_deg:n<145?stageAngle(n):null,remaining_loaded_count:145-n,releases_saved:m,
    individual_large_members_verified_here:false,
    raw_x_payload_sha256_from_original_manifest:run.outputs['states.npz'].npy_raw_payload_sha256['x.npy'],
    next_control_source:'Derived from the signed five-degree 0–360–0 load schedule; the resume checks the original vector, diagnostics and every prefix bit on the worker.'};
  if (artifact.job_id!==undefined) { assert.ok(Number.isSafeInteger(artifact.job_id) && artifact.job_id>0); parent.source_job_id=artifact.job_id; }
  return {schema:'q151-original-held-prefix-resume-v1',run_id:base.run_id,attempt:base.attempt,
    source_commit:base.source_commit,source_files_sha256:base.source_files_sha256,
    source_fields_sha256:base.source_fields_sha256,parents:{[id]:parent},verification:[...(parent.source_job_id ? ["The case and job ID were verified with the workflow jobs endpoint: "+id+", "+parent.source_job_id+"."] : []),"The original run receipt and its small contact_run.json wrapper were read. The wrapper byte count and SHA-256 match the official member entry. Its saved count, release count, original solver parameters, and timeout stage agree with this case.","The original trace.csv, cycle.json, and states.npz were identified by their signed member sizes and hashes. Their contents were not read for this registration. Before continuation the runner verifies the ZIP, all original member hashes and raw NPY payload hashes, and checks every retained coefficient and field against the declared trajectory."],
    prefix_preservation:base.prefix_preservation};
}

if(process.argv[1] && import.meta.url===new URL('file://'+path.resolve(process.argv[1])).href){
  const [template,run,wrapper,artifact,relative,out]=process.argv.slice(2);
  if(!out)throw Error('Pass the registered h020 model manifest, original run receipt, small wrapper, artifact metadata, receipt relative path and output');
  const read=f=>fs.readFileSync(f,'utf8');
  const result=build(read(template),read(run),read(wrapper),JSON.parse(read(artifact)),relative);
  fs.writeFileSync(out,JSON.stringify(result,null,2)+'\n');
}
