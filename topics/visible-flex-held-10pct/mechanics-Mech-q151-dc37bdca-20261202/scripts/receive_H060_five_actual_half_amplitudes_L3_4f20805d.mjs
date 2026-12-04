import { strict as assert } from 'node:assert';
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const base = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const root = 'results/runs/47271945242/extension-1-H060-five-original-half-amplitude-fields-L2-to-L3-actual-source';
function read(name, checksum) {
  const data = readFileSync(resolve(base, root, name));
  assert.equal(createHash('sha256').update(data).digest('hex'), checksum);
  return JSON.parse(data);
}

function reduce(run, summary, points) {
  assert.equal(Number(run.run_id), 47271945242);
  assert.equal(run.source_sha, '6afb67a24e8f19fd202a72376b7f98de8402c2ca');
  assert.equal(run.solver_step, 'success');
  assert.equal(summary.parent_states, 5);
  assert.equal(summary.original_L2_equilibria_recomputed, 0);
  assert.equal(summary.complete_source_assessments, 5);
  assert.equal(summary.fresh_natural_matrix_assemblies, 0);
  const rows = points.map(p => {
    const old = p.original_fixed_L2_G5;
    const q = p.actual_L3_G5;
    const g = p.corrected_L3_G3;
    const src = summary.observations[old.name];
    assert.equal(p.contract, summary.contract);
    assert.equal(old.identity, p.actual_parent.field.x_sha256);
    assert.ok(Math.abs(old.C_over_C0-0.5)<1e-12);
    assert.deepEqual(src.state, p.new_field);
    assert.equal(run.outputs[p.new_field.member].sha256, p.new_field.npz_sha256);
    assert.ok(q.stationarity_pass && g.stationarity_pass && p.source_stationarity_both);
    assert.ok(Math.max(...p.embedding.six_jet_relative)<1e-9);
    assert.ok(p.new_physical_correction_steps>0);
    const contrasts = {};
    for (const [name, change] of Object.entries(p.L2_to_L3_same_control)) {
      assert.equal(change.coarse, old[name]);
      assert.equal(change.fine, q[name]);
      assert.equal(change.passes_2pct, src.passed_L2_to_L3[name]);
      assert.ok(p.G3_to_G5[name].passes_2pct && src.passed_G3_to_G5[name]);
      contrasts[name] = {L3_G5:change.fine, absolute_difference:change.absolute_difference,
        relative_to_abs_fine:change.relative_to_abs_fine, passes_2pct:change.passes_2pct};
    }
    return {degree:old.degree, target_mm:old.target_mm, h_mm:old.h_mm,
      parent:p.actual_parent.field, parent_producer:p.actual_parent.producer,
      parent_document_sha256:p.actual_parent.document_sha256, result_sha256:src.sha256, state:p.new_field,
      embedded_G3_gradient_inf:p.embedded_L3_G3.observables.projected_inf,
      G3_steps:p.new_physical_correction_steps, G3_gradient_inf:g.projected_inf, G5_gradient_inf:q.projected_inf,
      G3_G5_source_stationary:true, all_listed_G3_G5_observables_pass_2pct:true,
      B_registered_rms_mm:q.B_registered_rms_mm, L2_to_L3:contrasts,
      failed_L2_to_L3:Object.keys(contrasts).filter(name=>!contrasts[name].passes_2pct)};
  }).sort((a,b)=>a.degree-b.degree);
  assert.deepEqual(rows.map(v=>v.degree),[0,30,45,60,90]);
  return {schema:'q151-signed-H060-five-fixed-half-amplitudes-radial-L3-v1',
    production:{run_id:Number(run.run_id), case:run.case, source:run.source_sha, job:144836432570,
      artifact:15810869814, archive_sha256:'561a7f72a03a55679c1dcbe818f030cc72b49b8cc1e8f5ca320960bde7f25fd7',
      archive_bytes:500247, summary_sha256:run.outputs['run_summary.json'].sha256},
    physical_contract:summary.contract, geometry:'H150 original 48-ring material controls, M5/F15',
    original_natural_reference_G3_HVP_relative:summary.original_metric_HVP_relative,
    space:{L2:2985,L3:3447}, fixed_amplitude_fraction:0.5,
    both_source_rules_use_angular_N:128, G5_angular_256_measured:points.every(p=>p.angular_source_256_checked),
    deformed_spectra_measured:points.every(p=>p.deformed_spectrum_measured), rows};
}

const run = read('run.json','941e21190a5993690db6a67b13af2762132421e472b29a48360e47cc688aef14');
const summary = read('output/run_summary.json','1e8afa8be7d80e36e4ec7a9cd0708f283074c3a8662080d9b40ada61df617329');
const points = Object.values(summary.observations).map(v=>read('output/'+v.file, v.sha256));
writeFileSync(process.argv[2] || resolve(base,'results/H060_five_actual_half_amplitudes_L2_L3_4f20805d.json'),
  JSON.stringify(reduce(run, summary, points),null,2)+'\n');
