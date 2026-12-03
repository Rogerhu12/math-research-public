import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';

function group(items, keys) {
  const measured={};
  for (const k of keys) {
    const q=items[k];
    assert.ok(q && Number.isFinite(q.coarse) && Number.isFinite(q.fine), 'Missing global physical item '+k);
    const distance=Math.abs(q.fine-q.coarse);
    const relative=q.fine!==0 ? distance/Math.abs(q.fine) : null;
    if (relative===null) assert.equal(q.relative_to_fine,null);
    else assert.ok(Math.abs(relative-q.relative_to_fine)<=1e-13*Math.max(1,relative),'Different fine denominator '+k);
    measured[k]={coarse:q.coarse,fine:q.fine,absolute:distance,relative_to_fine:relative};
  }
  const failed=keys.filter(k=>measured[k].relative_to_fine!==null && measured[k].relative_to_fine>.02);
  const undefined_fine=keys.filter(k=>measured[k].relative_to_fine===null);
  return {pass:failed.length===0 && undefined_fine.length===0,failed,undefined_fine,items:measured};
}

export function receive(officialText,summaryText,artifact) {
  const H=s=>createHash('sha256').update(s).digest('hex');
  const run=JSON.parse(officialText),s=JSON.parse(summaryText);
  const root=run.outputs['summary.json'],field=run.outputs[s.endpoint];
  assert.equal(run.run_id,'47060890303');
  assert.equal(run.source_sha,'c729c8886082277624a4379eca7c1b49a2d6f5cc');
  assert.equal(run.script_sha256,'9a90f58efca6a252d7a2dca1b9b44407252e817d352d6df274bad6f9d91b1cfa');
  assert.equal(s.producer_sha256,run.script_sha256);
  assert.equal(H(summaryText),root.sha256);
  assert.equal(Buffer.byteLength(summaryText),root.bytes);
  assert.equal(s.result_sha256,run.outputs['result.json'].sha256);
  assert.equal(s.param_sha256,'1fdca0a84ec9bc627132e6ebc9ff25c8ac3bfe994228e7af9d54d9f4584523c1');
  assert.equal(s.stage,'complete');
  assert.ok(field && field.npy_raw_payload_sha256['x.npy']===s.final.x_sha256);
  assert.ok(s.nesting.fine_allowed===825 && s.nesting.old_allowed===621 && s.nesting.added===204);
  assert.ok(s.nesting.old_columns_retained_exact);
  assert.equal(artifact.name,'q151-extension-'+run.run_id+'-1-'+run.case);
  const faceKeys=['membrane_J','bending_J','shell_J','middle_max_abs_strain','exterior_max_abs_strain',
    'interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain'];
  const vm=['exterior_von_mises_MPa','interior_von_mises_MPa','surface_von_mises_MPa'];
  const hand=['drive_torque_Nm','finger_N_0','finger_N_1','membrane_J','bending_J','shell_J','contact_J',
    'total_potential_J','C_over_C0','amplitude_ratio'];
  const primarySpace=group(s.physical_adjacent,hand);
  const faces=group(s.global_face_envelopes.K12_K16.items,faceKeys);
  const supplement=group(s.global_face_envelopes.K12_K16.items,vm);
  const sampling={},source={};
  for(const [model,axes] of Object.entries(s.global_face_envelopes.sampling)){
    sampling[model]={};
    for(const [axis,table] of Object.entries(axes)){
      const p=group(table.items,faceKeys),v=group(table.items,vm);
      sampling[model][axis]={physical_pass:p.pass,physical_failed:p.failed,physical_zero:p.undefined_fine,
                             von_mises_pass:v.pass,von_mises_failed:v.failed};
    }
  }
  for (const [axis,record] of Object.entries(s.independent_source)){
    const a=group(record.versus_G5t512,faceKeys);
    source[axis]={projected_inf:record.observed.projected_inf,proper:record.observed.proper_pose,
                  stationed:record.stationary,physical_values_pass:a.pass,failed:a.failed,undefined_fine:a.undefined_fine};
  }
  const primary=primarySpace.pass && faces.pass && s.final.proper_pose && s.final.projected_inf<=2e-5 &&
    Object.values(sampling).every(g=>Object.values(g).every(a=>a.physical_pass)) &&
    Object.values(source).every(a=>a.stationed && a.physical_values_pass) &&
    s.spectrum_head.classification==='resolved_positive';
  return {schema:'q151-held-30-K16-returned-physical-scope-v1',run:run.run_id,case:run.case,
    job:artifact.job_id,source_sha:run.source_sha,official_sha256:H(officialText),summary_sha256:root.sha256,
    result_sha256:s.result_sha256,artifact_id:artifact.id,zip_sha256:artifact.digest.replace('sha256:',''),
    zip_bytes:artifact.size_in_bytes,endpoint:s.endpoint,endpoint_sha256:field.sha256,endpoint_x_sha256:s.final.x_sha256,
    source_K12_x:s.signed_parent.x_sha256,nesting:s.nesting,initial_all825_residual:s.embedded_initial.projected_inf,
    initial_retained621_residual:s.embedded_initial.retained_621_inf,initial_appended204_residual:s.embedded_initial.appended_204_inf,
    new_equilibrium_attempts:s.new_equilibrium_attempts,final:s.final,spectrum:s.spectrum_head,
    hand_and_energy:primarySpace,independent_face_envelopes:faces,extra_von_mises:supplement,
    same_field_source_axes:source,same_field_sampling_axes:sampling,
    original_signed_region_diagnostic:s.same_readback_K12_to_K16.original_pass,
    all_primary_checks_at_this_point:primary,producer_all_listed_checks:s.finite_point_gates.all_listed_finite_point_checks,
    scope:'This single signed held branch and load angle. Whole-cycle peak, contact penalty, contact-grid and angular-step convergence remain separate.'};
}

if (process.argv[1] && import.meta.url===new URL('file://'+path.resolve(process.argv[1])).href) {
  const [dir,artifactPath,out]=process.argv.slice(2);
  if (!out) throw Error('Pass the signed producer directory, artifact metadata JSON and output JSON');
  const read=name=>fs.readFileSync(name,'utf8');
  const result=receive(read(path.join(dir,'run.json')),read(path.join(dir,'output','summary.json')),JSON.parse(read(artifactPath)));
  fs.writeFileSync(out,JSON.stringify(result,null,2)+'\n');
}
