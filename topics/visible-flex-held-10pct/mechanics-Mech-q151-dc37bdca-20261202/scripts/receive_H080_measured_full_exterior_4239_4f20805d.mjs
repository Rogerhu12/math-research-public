import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';

function receive(reg, read) {
  const key = 'H150_h080-a90-i00';
  const m = read(reg.directory + '/run.json', reg.manifest_sha256);
  const cfg = read(reg.plan, reg.plan_sha256);
  const prior = read(reg.parent_receipt, reg.parent_receipt_sha256);
  const old = prior.groups.flatMap(g => Object.entries(g.fields)).filter(([name]) => name === key);
  assert.equal(old.length, 1);
  const parent = old[0][1];
  assert.equal(String(m.run_id), String(reg.run_id));
  assert.equal(Number(m.attempt), 1);
  assert.equal(m.source_sha, reg.source_sha);
  assert.equal(m.solver_step, 'success');
  assert.equal(m.case, reg.case);
  assert.equal(m.script_sha256, reg.entry_sha256);
  assert.deepEqual([m.job.args[m.job.args.indexOf('--plan') + 1],
    m.job.args[m.job.args.indexOf('--plan-sha') + 1]], [reg.plan, reg.plan_sha256]);
  function output(member) {
    return read(reg.directory + '/output/' + member, m.outputs[member].sha256);
  }
  const summary = output('summary.json');
  const source = output('source.json');
  const metric = output('physical_metric.json');
  const location = output('applied_exterior_location.json');
  assert.deepEqual(location, read(reg.location_receipt, reg.location_receipt_sha256));
  assert.deepEqual(Object.keys(summary.final), [key]);
  assert.equal(summary.all_requested_returned, true);
  assert.equal(source.contract, summary.contract);
  assert.equal(source.fixed_phase_dictionary, 'original F15');
  const full = read(...reg.parent_full_reference);
  const restricted = read(...reg.parent_restricted_reference);
  assert.deepEqual(full.extended.component_sha256, cfg.components_sha256);
  assert.equal(restricted.complete_source_reference, cfg.metric_reference);
  assert.deepEqual(restricted.component_sha256, source.space.original_unit_principal_sha256);
  assert.equal(restricted.physical_indices_sha256, source.space.original_principal_indices_sha256);
  assert.equal(restricted.coordinates, 4107);
  assert.equal(metric.extended.old_dimension, restricted.coordinates);
  assert.deepEqual(metric.parent_metric_producer, cfg.metric_owner);
  assert.equal(metric.extended.source_blocks, 328);
  assert.equal(metric.extended.new_columns, 132);
  assert.equal(source.space.independent_six_jet_audit.passed, true);
  const row = summary.final[key];
  const p = output(row.result);
  const progress = output('points/' + key + '/progress.json');
  assert.equal(m.outputs[row.result].sha256, row.sha256);
  assert.equal(p.parent_point_sha256, parent.result_sha256);
  assert.deepEqual(p.parent, parent.actual_field);
  assert.deepEqual(p.control, parent.control);
  assert.deepEqual(p.control, location.control);
  assert.deepEqual([p.h_mm, p.retained_coordinate_count, p.actual_coordinate_count], [.8, 4107, 4239]);
  assert.deepEqual(row.field, progress.field);
  assert.deepEqual(row.field, p.actual_field);
  assert.equal(p.contract, progress.contract);
  assert.equal(progress.sample_witness.x_sha256, row.field.x_sha256);
  assert.equal(m.outputs[progress.sample_witness.file].sha256, progress.sample_witness.sha256);
  assert.equal(m.outputs[row.field.member].npy_raw_payload_sha256['x.npy'], row.field.x_sha256);
  assert.equal(m.outputs[row.field.member].sha256, row.field.npz_sha256);
  const accumulators = {};
  for (const [side, loc] of Object.entries(p.source_accumulators)) {
    const cur = output(loc + '/cursor.json');
    const member = loc + '/' + cur.file;
    assert.equal(cur.blocks, 556);
    assert.equal(cur.contract, loc.split('/').at(-1));
    assert.equal(cur.sha256, m.outputs[member].sha256);
    accumulators[side] = {source_blocks: cur.blocks, member, sha256: cur.sha256,
      cursor_sha256: m.outputs[loc + '/cursor.json'].sha256};
  }
  assert.deepEqual(Object.keys(accumulators).sort(), ['even','odd']);
  const force = {};
  for (const label of ['G3','G5_128','G5_256']) {
    const s = p['source_' + label];
    const norms = [s.projected_inf, s.retained_source_projected_inf];
    const pass = norms.every(g => Number.isFinite(g) && g <= 2e-5) && s.constraint_pose_pass &&
      s.min_area_ratio > 0 && s.registration_min_eigen_mm2 > 0;
    assert.equal(pass, p.complete_and_retained_stationarity[label]);
    force[label] = {fixed_full_inf:norms[0], fixed_retained_inf:norms[1], pass};
  }
  assert.equal(Object.values(force).every(v=>v.pass), row.source_stationarity);
  const adjacent = p.adjacent_space_same_field_controls_G5_256;
  for (const [label, value] of Object.entries(adjacent)) {
    const oldValue = parent.adjacent_space_G5_256[label].fine;
    assert.equal(value.coarse, oldValue);
    assert.equal(value.fine, p.G5_256_peaks_including_material_traces[label] ?? p.source_G5_256[label]);
    const delta = Math.abs(value.coarse - value.fine);
    assert.equal(value.absolute, delta);
    if (value.fine !== 0 && value.fine_relative !== null) {
      assert.equal(value.fine_relative, delta / Math.abs(value.fine));
      assert.equal(value.pass_2pct, value.fine_relative <= .02);
    }
  }
  assert.equal(parent.adjacent_space_G5_256.quadrature_exterior_abs.pass_2pct, false);
  for (const [label, value] of Object.entries(p.G5_256_peaks_including_material_traces))
    assert.equal(adjacent[label].fine, value);
  const sourceRuleFailed = Object.fromEntries(['G3_vs_G5_same_128','G5_128_vs_256'].map(r =>
    [r,Object.keys(p[r]).filter(k => p[r][k].pass_2pct === false)]));
  return {producer:reg, case:key, h_mm:p.h_mm, control:p.control, physical_dimensions:[4107,4239],
    fixed_phase_dictionary:source.fixed_phase_dictionary, actual_parent:p.parent, actual_field:row.field,
    result_sha256:row.sha256, original_exterior_change:parent.adjacent_space_G5_256.quadrature_exterior_abs,
    joint_and_retained_fixed_section_forces:force, source_rule_failed:sourceRuleFailed,
    source_accumulators:accumulators, applied_exterior_location_sha256:m.outputs['applied_exterior_location.json'].sha256,
    added_cubic_supports:source.space.bands, added_source_actions:metric.extended.complete_action_relative,
    adjacent_same_control_G5_256:adjacent, G5_256_peaks_including_material_traces:p.G5_256_peaks_including_material_traces,
    closes_exterior_meridian_measurement:adjacent.quadrature_exterior_abs.pass_2pct && row.source_stationarity,
    deformed_stability_assessed:p.deformed_stability_assessed};
}

const [project, registration, output] = process.argv.slice(2);
if (!output) throw new Error('Expected project directory, registration and output JSON');
const reg = JSON.parse(readFileSync(resolve(project, registration)));
function signed(name, expected) {
  const bytes = readFileSync(resolve(project, name));
  assert.equal(createHash('sha256').update(bytes).digest('hex'), expected);
  return JSON.parse(bytes);
}
writeFileSync(output, JSON.stringify(receive(reg, signed), null, 2) + '\n');
