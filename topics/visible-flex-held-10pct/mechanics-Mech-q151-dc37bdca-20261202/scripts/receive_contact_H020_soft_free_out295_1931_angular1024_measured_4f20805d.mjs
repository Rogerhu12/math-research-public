import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {pathToFileURL} from 'node:url';

export function receive(reg, run, originals) {
  function require(test, error) {
    if (!test) throw new Error(error);
  }
  const [summary, progress, terminal, certificate] = originals;
  const {final: field, source_axes: axes} = terminal;
  const high = axes.g5t2048;
  const mode = certificate.spectrum;
  const storedGradient = run.outputs['field/independent/g5t2048/' + high.shell_gradient.path];
  require(run.solver_step === 'success' && run.case === reg.case &&
          run.source_sha === reg.source_commit && run.run_id === reg.run_id, 'Changed numerical run');
  require(terminal.origin.index === 59 && terminal.origin.direction === 'increasing' &&
          terminal.origin.h_mm === 0.2 && terminal.origin.theta_deg === 295 &&
          terminal.full_allowed === 1931 && progress.model_contract.parent.physical === 1935 &&
          progress.model_contract.parent.allowed_shell === 1929 &&
          progress.model_contract.parent.spring_coordinates === 2 &&
          progress.model_contract.parent.patches.length === 4, 'Different sector or control');
  require(summary.stage === 'complete' && terminal.stage === 'complete' &&
          progress.rule === field.source_rule && field.source_rule === 'g5t1024' &&
          field.projected_inf <= 2e-5 && field.proper_pose && field.constraint_residual < 1e-7 &&
          progress.x_sha256 === field.x_sha256 && progress.d_sha256 === field.d_sha256 &&
          summary.endpoint_sha256 === progress.state_sha256 && progress.state_sha256 === terminal.endpoint_sha256 &&
          summary.terminal_sha256 === reg.members['field/terminal.json'].sha256 &&
          JSON.stringify(field) === JSON.stringify(summary.final), 'Different terminal field');
  require(mode.sorted_eigenvalues.length === mode.dimension && mode.dimension === 1931 &&
          mode.classification === summary.classification && mode.classification === 'resolved_positive' &&
          certificate.owner.join('/') === [field.x_sha256,field.d_sha256,terminal.operator].join('/') &&
          terminal.spectrum_sha256 === reg.members['field/spectrum.json'].sha256 &&
          mode.sorted_eigenvalues[0] === summary.spectrum_head.active_side_lowest, 'Different loaded spectrum');
  require(axes.g3t1024.stationary && !high.stationary && high.actual.projected_inf > 2e-5 &&
          Object.values(axes).every(v => v.actual.x_sha256 === field.x_sha256 &&
                                   v.actual.d_sha256 === field.d_sha256) &&
          high.shell_gradient.shape[0] === 1935 && high.shell_gradient.raw_sha256 === storedGradient.npy_raw_payload_sha256['values.npy'] &&
          high.shell_gradient.npz_sha256 === storedGradient.sha256, 'Different independent source or gradient');
  require(terminal.face.grid.join(',') === '48,512' && summary.matched_grid.join(',') === '48,512' &&
          terminal.finger_vectors.checked && terminal.finger_vectors.actual.x_sha256 === field.x_sha256 &&
          summary.material_locations.x_sha256 === field.x_sha256, 'Different face grid or force vectors');
  return {
    original: reg, source_rule: field.source_rule, coordinate_counts: [1935,1929,2],
    actual: field, parent_at_512: summary.parent_512, original_512_traversals: summary.original_512_traversals,
    state: terminal.endpoint, state_sha256: terminal.endpoint_sha256,
    displacement_sha256: field.x_sha256, two_travels_sha256: field.d_sha256,
    independent: Object.fromEntries(Object.entries(axes).map(([name,v]) => [name,{
      stationary: v.stationary, projected_inf: v.actual.projected_inf, projected_l2: v.actual.projected_l2,
      shell_gradient: v.shell_gradient, observed_changes: v.source_difference_at_final}])),
    whole_spectrum_sha256: terminal.spectrum_sha256, stability: terminal.spectrum_head,
    three_lowest: mode.sorted_eigenvalues.slice(0,3),
    adjacent_held_quantities: summary.held_changes_512_to_1024, matched_face_grid: summary.matched_grid,
    adjacent_face_quantities: summary.face_changes_512_to_1024, peak_face_grid: terminal.face,
    material_positions: summary.material_locations, actual_finger_forces: terminal.finger_vectors.actual,
    shape_fit: terminal.hand.fit
  };
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [registration, base, destination] = process.argv.slice(2);
  const reg = JSON.parse(readFileSync(registration));
  function read(name, bytes, sha) {
    const body = readFileSync(join(base, reg.directory, name));
    if (body.length !== bytes || createHash('sha256').update(body).digest('hex') !== sha)
      throw new Error('Different source ' + name);
    return JSON.parse(body);
  }
  const run = read('run.json', reg.manifest_bytes, reg.manifest_sha256);
  const names = ['angular_summary.json','field/progress.json','field/terminal.json','field/spectrum.json'];
  const docs = names.map(name => {
    const item = reg.members[name];
    if (item.sha256 !== run.outputs[name].sha256 || item.bytes !== run.outputs[name].bytes)
      throw new Error('Different manifest entry ' + name);
    return read('output/' + name, item.bytes, item.sha256);
  });
  writeFileSync(destination, JSON.stringify(receive(reg, run, docs),null,2) + '\n');
}
