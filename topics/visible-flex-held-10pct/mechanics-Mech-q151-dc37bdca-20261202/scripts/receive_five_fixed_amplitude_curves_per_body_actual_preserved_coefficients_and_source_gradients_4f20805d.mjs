import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';

function requireRecord(condition, description) {
  if (!condition) throw Error(description);
}

function build(plan, docs) {
  const original = docs[plan.producer];
  const actual = docs[plan.summary];
  const wanted = new Map(original.producers.map(x => [x.archive_id, x]));
  const bodies = ['H010', 'H020', 'H040', 'H080', 'D060'];
  const angles = [0, 30, 45, 60, 90];
  const cases = Object.fromEntries(bodies.map(body => [body, Object.fromEntries(angles.map(angle =>
    [angle, {coefficients: 0, analytic_natural_A: 0, original_ZIP_fields: 0, same_x_G3: 0, same_x_G5: 0}]))]));
  const groups = new Set();
  const archiveIds = new Set();
  const indices = new Set();
  const shards = [];
  let numericalBytes = 0;
  const sha = s => typeof s === 'string' && /^[a-f0-9]{64}$/.test(s);

  function addShard(s, owner) {
    requireRecord(s && !groups.has(s.numerical) && s.numerical === 'numerical/' + (owner ? 'original_' + owner.archive : 'natural_A') + '.npz' &&
      sha(s.sha256) && Number.isInteger(s.bytes) && s.bytes > 0, 'Different numerical shard');
    groups.add(s.numerical);
    numericalBytes += s.bytes;
    const counts = s.stored_complete_gradients;
    const g3 = counts.G3 || 0, g5 = counts.G5 || 0;
    requireRecord([0, s.fields].includes(g3) && [0, s.fields].includes(g5),
      'Mixed gradient coverage requires individual field registration');
    let n = 0;
    for (const item of s.source_indices) {
      requireRecord(cases[item.body] && angles.includes(item.degree) && Number.isInteger(item.fields) && item.fields > 0 &&
        !indices.has(item.path) && item.path === s.numerical.slice(0, -4) + '_' + item.body + '_a' + item.degree + '.json' &&
        sha(item.sha256) && Number.isInteger(item.bytes) && item.bytes > 0, 'Different constructor/angle field index');
      indices.add(item.path);
      const row = cases[item.body][item.degree];
      row.coefficients += item.fields;
      if (owner) row.original_ZIP_fields += item.fields;
      else {
        requireRecord(item.degree === 0 && item.fields === 1, 'Analytic origin shape');
        row.analytic_natural_A += item.fields;
      }
      if (g3) row.same_x_G3 += item.fields;
      if (g5) row.same_x_G5 += item.fields;
      n += item.fields;
    }
    requireRecord(n === s.fields, 'Field count differs from original shard indices');
    shards.push({source_archive_id: owner ? owner.archive : null, member: s.numerical, bytes: s.bytes, sha256: s.sha256,
      numerical_fields: n, same_x_G3: g3, same_x_G5: g5});
  }

  requireRecord(wanted.size === 23 && actual.original_routes === 625 && actual.new_integrations === 0 &&
    actual.new_equilibria === 0 && actual.complete === false, 'Different source-only execution');
  addShard(actual.analytic, null);
  for (const owner of actual.archives) {
    const spec = wanted.get(owner.archive);
    requireRecord(spec && !archiveIds.has(owner.archive) && spec.run_id === owner.run &&
      spec.archive_sha256 === owner.original_zip_sha256 && sha(owner.original_manifest_sha256) && sha(owner.source_sha256) &&
      spec.archive_name.endsWith('-' + owner.case) && owner.shard.fields === owner.expected_fields,
      'Different original ZIP, manifest or case');
    archiveIds.add(owner.archive);
    addShard(owner.shard, owner);
  }
  const missing = actual.issues.map(v => v.field);
  const expectedMissing = ['H150_h080', 'D150_h060'].flatMap(body => angles.map(a => body + '-a' + a + '-i24'));
  requireRecord(actual.issues.every(v => v.source === 'G5' && v.reason === 'Complete same-field original G5 block was not located') &&
    missing.length === 10 && new Set(missing).size === 10 && expectedMissing.every(x => missing.includes(x)),
    'Different missing-source fields');
  const totals = Object.fromEntries(['coefficients', 'analytic_natural_A', 'original_ZIP_fields', 'same_x_G3', 'same_x_G5']
    .map(k => [k, Object.values(cases).flatMap(v => Object.values(v)).reduce((n, row) => n + row[k], 0)]));
  for (const b of bodies) for (const a of angles) requireRecord(cases[b][a].coefficients === 25, 'Incomplete original control sequence');
  requireRecord(totals.coefficients === actual.actual_fields && totals.coefficients === 625 &&
    totals.analytic_natural_A === 5 && totals.original_ZIP_fields === 620 &&
    totals.same_x_G3 === 25 && totals.same_x_G5 === 610 && archiveIds.size === 23,
    'Different numerical array coverage');
  return {schema: 'q151-preserved-original-fixed-curve-fields-actual-v1', source_commit: plan.source_commit,
    original_execution_summary: plan.summary, source_archive_registration: plan.producer, stored_numerical_archive: plan.readback_job,
    complete_as_requested: actual.complete, original_archives_read: archiveIds.size, controls_per_curve: 25,
    numerical_arrays: totals, numerical_shards: shards.length, numerical_bytes_before_ZIP: numericalBytes,
    signed_field_index_files: indices.size, by_body_and_degree: cases,
    original_G5_not_located_at_this_read: missing, original_source_shards: shards,
    new_source_integrations: actual.new_integrations, new_equilibria: actual.new_equilibria,
    scope: 'Five geometries with five original fixed-direction curves each. All stored gradients are complete original 2985-component arrays bound to the same coefficient hash as the retained field. The five natural A rows record analytic coefficients. The ten terminal G5 gaps stay open; this read does not establish new displacement-space or quadrature convergence.'};
}

const [root, parameters, output] = process.argv.slice(2);
const plan = JSON.parse(readFileSync(parameters, 'utf8'));
const docs = {};
for (const [input, identity] of Object.entries(plan.inputs)) {
  const raw = readFileSync(resolve(root, input));
  if (raw.length !== identity.bytes || createHash('sha256').update(raw).digest('hex') !== identity.sha256) {
    throw Error('Different registered input ' + input);
  }
  docs[input] = JSON.parse(raw);
}
writeFileSync(output, JSON.stringify(build(plan, docs), null, 2) + '\n');
