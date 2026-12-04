import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { strict as assert } from 'node:assert';

const base = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const producer = {
  run_id: 47271945242, job_id: 144836432588, attempt: 1,
  case: 'fold-a60-actual-K65-M9-G3-one-true-phase-direction',
  source: '6afb67a24e8f19fd202a72376b7f98de8402c2ca',
  artifact: 15811782806, artifact_bytes: 3021,
  artifact_zip_sha256: '2a2ee3ac20a0cb3802b64212b51a3418a5dd53d4eee070f572ca1bfb12e72f17',
  run_sha256: '534095e3868d4ecb614fdf5e896268661e06df1807d082e984cf14bf713f5314',
  result_sha256: '5ea97e6ee65de5c35cd4f25e10174bc8289e6176aaa10470529f8245345481a5'
};

function signed(path, bytes, hash) {
  const raw = readFileSync(resolve(base, path));
  assert.equal(raw.length, bytes);
  assert.equal(createHash('sha256').update(raw).digest('hex'), hash);
  return JSON.parse(raw);
}

function result(run, q, producer) {
  assert.equal(Number(run.run_id), producer.run_id);
  assert.equal(Number(run.attempt), producer.attempt);
  assert.equal(run.case, producer.case);
  assert.equal(run.source_sha, producer.source);
  assert.equal(run.solver_step, 'success');
  assert.equal(run.outputs['one_phase_virtual_work.json'].sha256, producer.result_sha256);
  assert.equal(q.actual_center.x_sha256, '2faf9e141dda071e0f91e1d300adc85bfd1602f3459f1554d159356884b2e340');
  assert.deepEqual([q.actual_center.degree, q.actual_center.K, q.actual_center.M], [60, 65, 9]);
  assert.equal(q.source_blocks, 328);
  assert.equal(q.new_source_directions_measured, 1);
  assert.equal(q.engineering_stationarity_tolerance, 2e-5);
  assert.ok(q.original_stationarity.observed_inf <= q.original_stationarity.inner_tolerance);
  const work = q.natural_normalized_virtual_work;
  const error = q.observed_derivative_disagreement;
  const steps = q.actual_trial_steps;
  const delta = q.same_control_trial_energy_changes_J;
  assert.deepEqual(steps, [1e-4, -1e-4, 5e-5, -5e-5]);
  assert.ok(q.orthogonalization.new_coordinate_identified && q.single_new_coordinate_exceeds_engineering_margin);
  assert.ok(work + error < -q.engineering_stationarity_tolerance);
  assert.ok(delta.every((d, i) => d * steps[i] < 0));
  assert.ok(Math.min(...q.trial_min_area_ratio) > 0 && Math.min(...q.trial_registration_min_eigen_mm2) > 0);
  assert.ok(Math.max(...q.trial_gauge_inf) < 1e-8);
  assert.ok(q.actual_trial_C_S_mm.every(([c,s]) => Math.abs(c-q.actual_center.C_mm)<1e-8 && Math.abs(s)<1e-8));
  assert.equal(q.relaxed_new_center, false);
  assert.equal(q.contained_G5_read, false);
  return {
    schema: 'q151-actual-fold-one-phase-feasible-descent-reception-v1',
    producer, parent_source: q.actual_source, parent_source_receipt_sha256: q.source_receipt_sha256,
    plan_sha256: q.plan_sha256, direction_sha256: q.direction_sha256,
    fixed_material_ring: 'Original 48-node radial grid and its two physical material rings',
    nested_trial_space: 'Original F15 with one added material chord (F55+F65)/2-F60',
    assessed_state: q.actual_center, source: q.source_coverage, source_blocks: q.source_blocks,
    old_allowed_section_directions: 3712, old_stationarity: q.original_stationarity,
    reference_metric: 'Original native natural metric at h=0.028 mm', orthogonalization: q.orthogonalization,
    membrane_J: q.actual_membrane_J, bending_J: q.actual_bending_J,
    virtual_work: work, old_plus_new_coordinate_work: q.original_gradient_and_new_coordinate_work,
    engineering_stationarity_tolerance: q.engineering_stationarity_tolerance,
    conservative_derivative_to_engineering_tolerance:
      (Math.abs(work)-error)/q.engineering_stationarity_tolerance,
    observed_derivative_disagreement: error, centered_derivative: q.centered_feasible_energy_derivatives,
    trials: steps.map((step,i) => ({step, energy_change_J: delta[i], actual_C_S_mm: q.actual_trial_C_S_mm[i],
      gauge_inf: q.trial_gauge_inf[i], min_area_ratio: q.trial_min_area_ratio[i],
      registration_min_eigen_mm2: q.trial_registration_min_eigen_mm2[i]})),
    fixed_controls_feasible_descent_observed_G3: true, relaxed_new_center: q.relaxed_new_center,
    G5_assessed: q.contained_G5_read, augmented_fold_thickness_determined: false
  };
}

const dir = 'results/runs/47271945242/extension-1-fold-a60-actual-K65-M9-G3-one-true-phase-direction';
const run = signed(dir+'/run.json', 2190, producer.run_sha256);
const point = signed(dir+'/output/one_phase_virtual_work.json', 9299, producer.result_sha256);
const destination = process.argv[2] || resolve(base, 'results/fold_actual_a60_M9_single_phase_descent_4f20805d.json');
writeFileSync(destination, JSON.stringify(result(run, point, producer), null, 2)+'\n');
