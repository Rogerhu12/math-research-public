import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';

const [project, registration, destination, source = project] = process.argv.slice(2);
if (!destination) throw new Error('Expected project directory, continuation registration, output and optional source directory');
const plan = JSON.parse(readFileSync(resolve(project, registration)));
const [run, attempt, name, artifact, zip] = plan.first_parent.split('/');
assert.match(artifact, /^\d+$/);
assert.match(zip, /^[0-9a-f]{64}$/);
const dir = resolve(source, 'results/runs', run, 'extension-' + attempt + '-' + name);
function checked(file, expected) {
  const bytes = readFileSync(file);
  assert.equal(createHash('sha256').update(bytes).digest('hex'), expected);
  return [JSON.parse(bytes),bytes.length];
}
const [m, length] = checked(resolve(dir, 'run.json'), plan.first_manifest_sha256);
assert.deepEqual([String(m.run_id),String(m.attempt),m.case,m.source_sha,m.script_sha256,m.solver_step],
  [run,attempt,name,plan.first_source_sha,plan.first_entry_sha256,'success']);
assert.equal(m.job.args[m.job.args.indexOf('--plan-sha') + 1], plan.first_request_sha256);
for (const [n,h] of Object.entries(plan.first_members)) assert.equal(m.outputs[n].sha256, h);
function body(n) { return checked(resolve(dir, 'output', n), m.outputs[n].sha256)[0]; }
const result = body('joint_results.json'), identity = body('joint_identity.json'), cache = body('geometry_cache.json');
const stop = body('incomplete.json');
assert.deepEqual(result.fields, {});
assert.equal(result.contract, identity.contract);
assert.equal(cache.context.joint_sha256, result.contract);
assert.equal(stop.kind, 'TimeoutError');
assert.equal(stop.plan_sha256,plan.physical_plan_sha256);
assert(!Object.keys(m.outputs).some(k => k.endsWith('/corrector_resume_cache.npz')));
const degrees = [0,30,45,60,90];
assert.deepEqual(result.pending.map(r=>r.degree), degrees);
const rows = degrees.map(degree=>{
  const n = 'fields/a' + degree + '/progress.json', p = body(n);
  assert.equal(m.outputs[p.field.member].npy_raw_payload_sha256['x.npy'], p.field.x_sha256);
  assert.equal(m.outputs[p.field.member].sha256, p.field.npz_sha256);
  assert.equal(m.outputs[p.sample_witness.file].sha256, p.sample_witness.sha256);
  assert.equal(p.field.x_sha256, p.sample_witness.x_sha256);
  assert.equal(p.field.iteration, p.history.at(-1).iteration);
  return {degree, source_parent_x_sha256:p.actual_previous_parent.x_sha256,
    progress_sha256:m.outputs[n].sha256, field:p.field, first_G3:p.history[0], last_G3:p.history.at(-1)};
});
const receipt={producer:plan.first_parent,job_id:145244651889,manifest_bytes:length,manifest_sha256:plan.first_manifest_sha256,
  entry_sha256:m.script_sha256,source_sha:m.source_sha,actual_fields:rows,source_stop:stop,completed_G5_fields:0,
  physical_gradients_and_BFGS_inverse_stored:false,transport:cache.stats,
  source_kind:'Actual iterates in the 3009-coordinate material space at five fixed half-amplitude controls.',
  physical_plan_sha256:plan.physical_plan_sha256,execution_plan_sha256:plan.first_request_sha256};
writeFileSync(destination, JSON.stringify(receipt,null,2)+'\n');
