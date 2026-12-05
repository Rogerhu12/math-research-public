/** Usage: node B/scripts/contact_H060_soft_sync_return90_fine_and_free270_comparison_4f20805d.mjs B/parameters/contact_H060_soft_sync_return90_fine_and_free270_comparison_4f20805d.json <original case directory> B/results/contact_H060_soft_sync_return90_fine_and_free270_comparison_4f20805d.json */
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
function receive(q, m, term, completeSpectrum, summary, progress, frame) {
  function check(value, message) { if (!value) throw new Error(message); }
  const final = summary.final;
  const spec = completeSpectrum.spectrum;
  const v = spec.sorted_eigenvalues;
  check(String(m.run_id) === String(q.run) && m.source_sha === q.source_sha && m.case === q.case &&
        JSON.stringify(m.job) === JSON.stringify(q.job), 'Different actual producer');
  check(summary.stage === 'complete' && summary.terminal_sha256 === m.outputs['field/terminal.json'].sha256 &&
        summary.registration === q.job.args[3] && progress.x_sha256 === final.x_sha256 &&
        progress.d_sha256 === final.d_sha256 && term.final.x_sha256 === final.x_sha256 &&
        term.final.d_sha256 === final.d_sha256 && term.final.operator_identity === final.operator_identity &&
        term.endpoint_sha256 === summary.endpoint && term.spectrum_sha256 === m.outputs['field/spectrum.json'].sha256 &&
        completeSpectrum.owner.includes(final.x_sha256) && completeSpectrum.owner.includes(final.d_sha256) &&
        completeSpectrum.owner.includes(final.operator_identity), 'Different terminal owner or state');
  check(Array.isArray(v) && v.length === 634 && spec.dimension === 634 &&
        v.every((z,i) => Number.isFinite(z) && (!i || z >= v[i-1])) &&
        v[0] === spec.active_side_lowest && Number.isFinite(final.projected_inf) &&
        term.full_allowed === 634, 'Different actual tangent or projected gradient');
  const sourceCandidate = summary.fine_free;
  const comparison = summary.final_vs_fine_free;
  check(comparison.source_x === sourceCandidate.x_sha256 && comparison.target_x === final.x_sha256 &&
        comparison.source_d === sourceCandidate.d_sha256 && comparison.target_d === final.d_sha256 &&
        frame.native_capture === summary.free_native_capture, 'Different two source charts');
  return {
    scope: 'H060 compliant synchronous return at 90 degrees and compliant free outgoing 270 degrees. The comparison is local to these two measured fields.',
    producer: {run:q.run, source_sha:q.source_sha, case:q.case, archive:q.archive, manifest:q.manifest,
               registration:summary.registration, source_files:m.source_fields_sha256, members:q.members},
    registrations: {synchronous:summary.sync_parent, free_fine:summary.free_fine_parent, free_coarse:summary.free_coarse_parent},
    chart: {synchronous_capture:summary.sync_native_capture, free_capture:summary.free_native_capture,
            frame_sha256:summary.frame_sha256, distinct_native_arrays:summary.different_native_arrays,
            shared_native_coordinates:summary.corresponding_native_nodes,
            synchronous_rows:summary.seven_control_rows_raw, free_rows:summary.six_control_rows_raw},
    pad: {coarse:summary.coarse_grid, fine:summary.fine_grid},
    true_synchronous_path: {initial:summary.initial, free_fine_candidate_on_sync:summary.mapped_free_at_sync,
          affine_row_residual:summary.affine_increment_row_residual, steps:summary.candidate_path,
          material_evaluations_before_correction:summary.shell_traversals_before_correction, terminal:final},
    geometry: {coarse_comparison:summary.original_material_field_comparison,
          cross_chart_same_coefficients:summary.cross_chart_at_equal_coefficients,
          fine_halfturn_contacts:summary.cross_chart_contact_at_equal_coefficients,
          final_two_fields:comparison},
    world_forces:summary.world_vectors, hand:term.hand, fine_shell_source:summary.source_axes,
    full_spectrum:{owner:completeSpectrum.owner, dimension:spec.dimension, min:v[0], max:v.at(-1),
          classification:spec.classification, tolerance:spec.tolerance, projected_inf:spec.projected_inf,
          artifact_member:q.members['field/spectrum.json']},
    face:summary.face, common_grid_old_new:summary.adjacent_faces, separate_pad_comparisons:summary.adjacent,
    terminal:{x:final.x_sha256,d:final.d_sha256,operator:final.operator_identity,endpoint:summary.endpoint,
             shell_gradient:summary.shell_gradient,gradient_arrays:term.gradient_arrays}
  };
}

function read(dir, name, expected) {
  const bytes=fs.readFileSync(path.join(dir,name));
  if(bytes.length!==expected.bytes || createHash('sha256').update(bytes).digest('hex')!==expected.sha256)
    throw new Error('Different bytes for '+name);
  return JSON.parse(bytes);
}
const [registration, dir, output] = process.argv.slice(2);
const q=JSON.parse(fs.readFileSync(registration));
const manifest=read(dir,'run.json',q.manifest);
const memberNames=['field/terminal.json','field/spectrum.json','sync_fine_pad_summary.json','field/progress.json','free_native_replay.json'];
const docs=memberNames.map(name => {
  const expected=q.members[name], entry=manifest.outputs[name];
  if(expected.sha256 !== entry.sha256 || expected.bytes !== entry.bytes) throw new Error('Different producer member '+name);
  return read(path.join(dir,'output'),name,expected);
});
fs.writeFileSync(output,JSON.stringify(receive(q,manifest,...docs),null,2)+'\n');
