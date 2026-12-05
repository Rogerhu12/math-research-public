import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { createHash } from 'node:crypto';

function receive(reg, inputs) {
  const {manifest, releases, waist, polar, old_plan, resume, held} = inputs;
  function check(value, what) { if (!value) throw Error(what); }
  function equivalent(a, b) {
    if (a === b) return true;
    if (!a || !b || typeof a !== 'object' || typeof b !== 'object') return false;
    const keys = Object.keys(a);
    return keys.length === Object.keys(b).length && keys.every(k => Object.hasOwn(b, k) && equivalent(a[k], b[k]));
  }
  check(String(manifest.run_id) === String(reg.release_run) && manifest.case === reg.release_case && manifest.solver_step === 'success', 'release run');
  check(held.endpoint_sha256 === old_plan.held.endpoint_sha256 && releases.parent === held.endpoint_sha256 && resume.parent_endpoint === releases.parent, 'held endpoint');
  check(held.stage === 'complete' && equivalent(held.spectrum_head, releases.held_spectrum), 'held tangent');
  const outputs = {};
  for (const [name, p] of Object.entries({waist, polar})) {
    const d = releases.releases[name], prefix = 'release_source/009-' + name + '/';
    const attempt = p.attempts[p.chosen], spec = attempt.spectrum, dim = name === 'waist' ? 632 : 641;
    check(d.stage === 'complete' && p.complete && p.stationary && d.stationary && d.allowed_dimension === dim, name + ' completion');
    check(d.progress_sha256 === manifest.outputs[prefix+'progress.json'].sha256 && d.progress_sha256 === reg.sources[name].sha256, name + ' progress');
    check(equivalent(p.observed,d.final) && attempt.x_sha256 === d.final.x_sha256 && attempt.extra_sha256 === d.final.extra_sha256, name + ' field');
    const ep = manifest.outputs[prefix+d.endpoint], mode = manifest.outputs[prefix+d.lowest_mode];
    check(ep.sha256+'.npz' === d.endpoint && mode.sha256+'.npz' === d.lowest_mode, name + ' archive members');
    check(ep.npy_raw_payload_sha256['x.npy'] === d.final.x_sha256 && ep.npy_raw_payload_sha256['extra.npy'] === d.final.extra_sha256, name + ' endpoint arrays');
    check(spec.dimension === dim && spec.complete_eigenvalues.length === dim && spec.complete_eigenvalues.every((v,i,a)=>Number.isFinite(v) && (!i || v >= a[i-1])), name + ' full spectrum');
    check(spec.complete_eigenvalues[0] === d.lowest && spec.classification === d.spectrum_classification, name + ' classification');
    if (name === 'waist') {
      check(['endpoint','lowest_mode','progress_sha256'].every(k=>d[k]===resume.completed_waist[k]), 'retained waist release');
    }
    outputs[name] = {
      retained_controls: name === 'waist' ? 'Synchronous polar control at 45 degrees. Both waist pads and springs released.' :
        'Six shell gauges, six free rigid pose coordinates and two compliant travels. Both waist pads retained, both polar fixtures released.',
      continuation: name === 'waist' ? 'Original completed release endpoint, progress and mode from the prior release run.' : resume.continue_polar,
      dimension:dim, operator:d.operator, shape_gauge_rows:d.shape_gauge_rows, endpoint:d.endpoint, mode:d.lowest_mode,
      progress_sha256:d.progress_sha256, final:d.final, family_and_material_orientation:d.shape,
      face_grid:d.grid, absolute_and_signed_peaks:d.face_peaks, independent_source_axes:d.source_axes,
      spectrum:{complete_count:spec.complete_eigenvalues.length,lowest:d.lowest,classification:d.spectrum_classification,
        tolerance:spec.tolerance,below_minus_tolerance:spec.complete_eigenvalues.filter(v=>v < -spec.tolerance).length,
        inside_tolerance:spec.complete_eigenvalues.filter(v=>Math.abs(v)<=spec.tolerance).length,
        lowest_eight:spec.complete_eigenvalues.slice(0,8)},
      ...(name==='polar'?{rotation_about_line_of_pad_centers:d.pose_orbit}:{})
    };
  }
  return {scope:'Two independent unloadings of the measured held H0.8 mm compliant/synchronous outgoing 45 degree field at i9. The natural-start first-return history has its own records.',
    measured_held:{run:old_plan.held.run,case:old_plan.held.case,endpoint:held.endpoint_sha256,origin:held.origin,
      allowed:held.full_allowed,operator:releases.held_operator,observables:held.final,spectrum:releases.held_spectrum},
    release_source:{run:reg.release_run,job:reg.release_job,case:reg.release_case,artifact_id:reg.artifact_id,archive_sha256:reg.archive_sha256,
      earlier_release_run:resume.run,earlier_waist_endpoint:resume.completed_waist.endpoint},outcomes:outputs};
}

const base = resolve(process.argv[2] || '.');
const reg = JSON.parse(readFileSync(resolve(base, 'parameters/contact_H080_soft_sync45_actual_634_waist_and_polar_release_received_4f20805d.json'), 'utf8'));
const inputs = {};
for (const [key, source] of Object.entries(reg.sources)) {
  const bytes = readFileSync(resolve(base, source.path));
  if (bytes.length !== source.bytes || createHash('sha256').update(bytes).digest('hex') !== source.sha256) throw Error(source.path);
  inputs[key] = JSON.parse(bytes);
}
process.stdout.write(JSON.stringify(receive(reg, inputs), null, 2) + '\n');
