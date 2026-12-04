import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const digest = value => createHash('sha256').update(value).digest('hex');
function receive(q, r, s) {
  const check = (ok, label) => { if (!ok) throw new Error(label); };
  const entries = r.outputs;
  check(String(r.run_id) === q.run && r.source_sha === q.source_sha && r.case === q.case &&
        r.solver_step === 'success' && s.stage === 'complete', 'Different run or incomplete solve');
  check(s.plan_sha256 === q.producer_plan_sha256 && r.script_sha256 === s.producer_sha256 &&
        r.job.args[r.job.args.indexOf('--plan-sha256') + 1] === s.plan_sha256, 'Different physics inputs');
  check(entries[q.member].sha256 === q.summary_sha256 &&
        entries[q.detail_member].sha256 === s.detailed_sha256 &&
        entries[q.spectrum_member].sha256 === s.spectrum_sha256,
        'Different official calculation members');
  const state = entries[s.endpoint];
  check(state.sha256 === s.last_field.state_sha256 &&
        state.npy_raw_payload_sha256['x.npy'] === s.final.x_sha256 &&
        state.npy_raw_payload_sha256['d.npy'] === s.final.d_sha256 &&
        s.final.proper_pose && s.final.projected_inf <= 2e-5, 'Wrong terminal state');
  check(s.spectrum_head.dimension === q.allowed && s.final.source_rule === 'g5t512',
        'Different admissible space or source');
  const axes = Object.fromEntries(Object.entries(s.source_axes).map(([key,x]) =>
    [key, { projected_inf: x.projected_inf, stationary: x.stationary }]));
  const sampling = Object.fromEntries(Object.entries(s.face_sampling).map(([key,x]) =>
    [key, { passes: x.passes, failed: x.failed }]));
  return {
    schema: 'q151-actual-fixed-hand-axis-results-v1', registration: q,
    producer: { script: r.job.script, script_sha256: r.script_sha256, model_fields: r.source_fields_sha256 },
    prior: s.parent, endpoint: {path:s.endpoint, sha256:state.sha256,
      x_sha256:s.final.x_sha256, d_sha256:s.final.d_sha256},
    comparison: q.axis, finger_center_travel_mm:s.final.finger_travel_mm,
    measured:s.final, quantities_adjacent:s.quantities_adjacent,
    hand_adjacent:s.hand_adjacent, face_adjacent:s.face_adjacent,
    finger_measurements:(s.hand ?? s.current_hand).fingers,
    matched_peak_grid:s.face_comparison_grid, source_stationarity:axes, final_face_sampling:sampling,
    spectrum_head:s.spectrum_head, spectrum_sha256:s.spectrum_sha256,
    spectrum_member:q.spectrum_member, spectrum_member_bytes:entries[q.spectrum_member].bytes,
    source_scope:'The original producer reports the complete admissible spectrum. This small-file reception checks its original member digest and summary head.',
    quantities_scope:'Each adjacent difference belongs to the stated branch, grid and varied parameter. Per-finger opening force, integrated normal pressure, profile offset, active area and penalty overlap retain their individual definitions.'
  };
}

const planFile = process.argv[2];
const key = process.argv[3];
if (!planFile || !key) throw new Error('Usage: node script.mjs plan.json case-key [result.json]');
const q = JSON.parse(readFileSync(planFile)).cases[key];
if (!q) throw new Error('Unregistered case');
const base = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const path = join(base, q.receipt_path);
const run = readFileSync(path);
const summary = readFileSync(join(dirname(path), 'output', q.member));
if (digest(run) !== q.receipt_sha256 || digest(summary) !== q.summary_sha256)
  throw new Error('Original run or summary digest mismatch');
const result = JSON.stringify(receive(q, JSON.parse(run), JSON.parse(summary)), null, 2) + '\n';
if (process.argv[4]) writeFileSync(process.argv[4], result);
else process.stdout.write(result);
