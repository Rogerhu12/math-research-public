import {readFileSync, writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {resolve} from 'node:path';

function collect(p, read) {
  function check(ok, label) {
    if (!ok) throw Error('History mismatch: ' + label);
  }
  const csv = read('phase_history.csv').trimEnd().split(/\r?\n/);
  const keys = csv.shift().split(',');
  const rows = csv.map(l => Object.fromEntries(l.split(',').map((v, i) => [keys[i], v])));
  const identity = read('history_identity.json');
  const driver = read('cache_driver.json');
  const last = read('points/cycle_031/point_result.json');
  const attempt = read('points/cycle_032/point_result.json');
  const progress = read('points/cycle_032/progress.json');
  const numeric = read('points/cycle_032/corrector_resume_cache.json');
  check(identity.h_mm === .1 && rows.length === 32 && rows.every((r, i) =>
        +r.index === i && +r.degree === identity.expected_degrees[i] && r.leg === 'out' &&
        r.source_stationarity_both === 'True'), 'chronological measured prefix');
  check(rows.at(-1).document_sha256 === p.meta['points/cycle_031/point_result.json'][1] &&
        last.source_stationarity_both && last.field.x_sha256 === progress.actual_previous_parent.field.x_sha256 &&
        attempt.actual_previous_parent.document_sha256 === rows.at(-1).document_sha256, '155 degree parent');
  check(attempt.degree === 160 && !attempt.source_stationarity_both && attempt.G3_status === 'G3_iteration_budget' &&
        attempt.field.x_sha256 === progress.field.x_sha256 && progress.field.x_sha256 === numeric.owner.physical_state_sha256 &&
        progress.contract === numeric.owner.node_contract && progress.field.iteration === numeric.iteration &&
        numeric.has_BFGS_inverse && attempt.G3_force.g_payload_sha256 === numeric.array.gradient_sha256, '160 degree state');
  check(driver.execution_entry_sha256 === p.execution_entry_sha256 &&
        driver.execution_parameter_sha256 === p.execution_plan_sha256 &&
        numeric.execution.execution_parameter_sha256 === p.execution_plan_sha256, 'original numerical state');
  const unpack = r => Object.fromEntries(Object.entries(r).map(([k,v]) =>
    [k, ['leg','document','document_sha256'].includes(k) ? v : k === 'source_stationarity_both' ? v === 'True' : Number(v)]));
  return {
    producer: p.producer, job_id: p.job, source_commit: p.source_commit, archive_bytes: p.archive_bytes,
    manifest_bytes: p.manifest[0], manifest_git_blob: p.manifest[1], documents: p.meta,
    wall_mm: .1, source_qualified_points: rows.length, schedule_points: identity.expected_degrees.length,
    full_cycle_complete: false, return_points: 0,
    platform_boundary_and_later: rows.filter(r => +r.degree >= 135).map(unpack),
    last_source_residuals: [last.G3.projected_inf,last.G5.projected_inf],
    unfinished: {
      index: attempt.index, degree: attempt.degree, iteration: attempt.field.iteration,
      reason: attempt.G3_status, field: attempt.field, parent: attempt.actual_previous_parent,
      G3_projected_inf: attempt.G3.projected_inf, G5_projected_inf: attempt.G5.projected_inf,
      C_mm: attempt.G5.C_mm, energy_J: attempt.G5.total_J, stationarity_gate: attempt.G5.stationarity_gate,
      G3_source: attempt.G3_force, G5_source: attempt.G5_force,
      correction_cache: numeric.array, source_layout: numeric.owner.source_layout
    }
  };
}

const base = fileURLToPath(new URL('../', import.meta.url));
const p = JSON.parse(readFileSync(resolve(base, 'parameters/receive_H010_outgoing160_iteration65_4f20805d.json')));
const result = collect(p, n => {
  const raw = readFileSync(resolve(base, p.r, 'output', n));
  const [size, checksum] = p.meta[n];
  if (raw.length !== size || createHash('sha256').update(raw).digest('hex') !== checksum)
    throw Error('Changed registered source ' + n);
  return n.endsWith('.csv') ? raw.toString('utf8') : JSON.parse(raw);
});
writeFileSync(resolve(base, p.output), JSON.stringify(result, null, 2) + '\n');
