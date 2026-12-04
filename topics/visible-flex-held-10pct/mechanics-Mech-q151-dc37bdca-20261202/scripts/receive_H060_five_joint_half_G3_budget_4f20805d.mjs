import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
const [baseArg, planArg, output] = process.argv.slice(2);
if (!baseArg || !planArg || !output) throw new Error('Expected project directory, continuation plan and output JSON');
const base = resolve(baseArg);
const plan = JSON.parse(readFileSync(resolve(base, planArg)));
const [run, attempt, name, artifactId, zipSha] = plan.first_producer.split('/');
const dir = join(base, 'results', 'runs', run, 'extension-' + attempt + '-' + name);
function checked(path, expected) {
  const raw = readFileSync(path);
  assert.equal(createHash('sha256').update(raw).digest('hex'), expected);
  return JSON.parse(raw);
}
const m = checked(join(dir, 'run.json'), plan.first_manifest_sha256);
assert.deepEqual([String(m.run_id), String(m.attempt), m.case, m.solver_step, m.job.script],
                 [run, attempt, name, 'success', plan.physical_entry]);
assert.equal(m.script_sha256, plan.operators['scripts/' + plan.physical_entry]);
assert.equal(m.job.args[m.job.args.indexOf('--plan-sha') + 1], plan.physical_plan_sha256);
for (const [path, sha] of Object.entries(plan.first_members)) assert.equal(m.outputs[path].sha256, sha);
const doc = path => checked(join(dir, 'output', path), m.outputs[path].sha256);
const result = doc('joint_results.json');
const metric = doc('joint_natural.json');
const identity = doc('joint_identity.json');
const cache = doc('geometry_cache.json');
const stopped = doc('incomplete.json');
assert.equal(identity.contract, result.contract);
assert.equal(stopped.kind, 'TimeoutError');
assert.equal(metric.new_joint_contract, result.contract);
assert.equal(cache.context.joint_sha256, result.contract);
assert.deepEqual(Object.keys(result.fields), []);
assert.deepEqual(result.pending.map(r => [r.degree,r.status]), [0,30,45,60,90].map(d => [d,'saved_numeric_budget']));
const points = result.pending.map(row => {
  const key = 'fields/a' + row.degree + '/progress.json';
  const progress = doc(key);
  const [start, last] = progress.history;
  assert.equal(progress.history.length, 2);
  assert.equal(progress.status, 'correcting');
  assert.equal(start.iteration, 0);
  assert.equal(last.iteration, progress.field.iteration);
  assert.equal(last.iteration, 1);
  assert.equal(progress.sample_witness.x_sha256, progress.field.x_sha256);
  assert.equal(m.outputs[progress.sample_witness.file].sha256, progress.sample_witness.sha256);
  assert.equal(m.outputs[progress.field.member].sha256, progress.field.npz_sha256);
  assert.equal(m.outputs[progress.field.member].npy_raw_payload_sha256['x.npy'], progress.field.x_sha256);
  return {degree:row.degree, progress:key, progress_sha256:m.outputs[key].sha256, parent:progress.actual_previous_parent,
    initial_G3_energy_J:start.U_J, initial_G3_gradient_inf:start.full_inf, accepted_step:start.accepted_step,
    saved_field:progress.field, six_jet_witness:progress.sample_witness, G3_energy_J:last.U_J,
    G3_gradient_inf:last.full_inf, retained_legacy_G3_gradient_inf:last.retained_L1_inf};
});
const receipt = {producer:plan.first_producer,source_commit:m.source_sha,entry:m.job.script,
  entry_sha256:m.script_sha256,request_sha256:plan.physical_plan_sha256, run_manifest_sha256:plan.first_manifest_sha256,
  artifact_id:artifactId,zip_sha256:zipSha,scope:'H150, 0.6 mm, five fixed half-amplitude sections in the joint material space.',
  numerical_stop:stopped.reason, all_five_assessed:result.all_five_assessed,
  all_five_stationary:result.all_five_stationary, fixed_section_stability_assessed:result.full_deformed_stability_established,
  new_final_G5_assessments:Object.keys(result.fields).length, points,
  natural:{physical_coefficients:metric.full_corrected_dimension,after_six_rigid_gauges:metric.allowed_after_six_gauges,
    material_indices:identity.inputs.selected, old_matrix_sha256:metric.original_matrix_sha256,
    restricted_matrix_sha256:metric.actual_restriction_sha256, new_cross_integrations:metric.new_cross_integrations,
    G3_original_material_jet_relative:metric.direct_reconstruction.G3.maximum,
    G5_original_material_jet_relative:metric.direct_reconstruction.G5.maximum,
    three_physical_restricted_HVP_errors:metric.retained_24_physical_HVP,
    whitening_infinity_error:metric.full_whitening_infinity_error, six_gauge_inf:metric.rigid_gauge_inf},
  geometry:{calls:cache.stats.calls, cache_hits:cache.stats.cache_hits,
    original_sample_calls:cache.stats.original_sample_calls, original_sample_seconds:cache.stats.original_sample_seconds,
    noncontiguous_layout_fallbacks:cache.stats.layout_fallbacks},joint_contract:result.contract};
writeFileSync(output, JSON.stringify(receipt, null, 2)+'\n');
