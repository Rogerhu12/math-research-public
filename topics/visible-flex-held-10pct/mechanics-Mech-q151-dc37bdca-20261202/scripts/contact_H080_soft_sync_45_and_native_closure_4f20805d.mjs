import {readFileSync, writeFileSync, mkdirSync} from 'node:fs';
import {join, dirname} from 'node:path';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';

function receive(plan, readSigned) {
  const all = plan.files;
  const pull = key => readSigned(all[key].path, all[key].sha256);
  const run = pull('run');
  if (String(run.run_id) !== String(plan.source_run) || run.source_sha !== plan.source_sha || run.case !== plan.case) throw Error('Different source run');
  const primary = pull('primary');
  const held = pull('held');
  const closure = pull('closure');
  const status = pull('closure_status');
  if (primary.stage !== 'complete' || primary.branches.release45.summary_sha256 !== all.held.sha256 ||
      status.exit_status !== 0 || status.partial_or_final_summary_sha256 !== all.closure.sha256 ||
      closure.new_equilibria !== 0 || Object.keys(closure.cases).length !== 16) throw Error('Incomplete source or endpoint closure reception');
  const select = (v, keys) => Object.fromEntries(keys.map(k => { if (!(k in v)) throw Error(k); return [k, v[k]]; }));
  const releases = {};
  for (const hand of ['waist','polar']) {
    const v = primary.releases[hand];
    if (!v.complete || v.stage !== 'complete' || v.held_spectrum.dimension !== held.spectrum_head.dimension) throw Error('Incomplete release ' + hand);
    releases[hand] = select(v, ['source','observed','shape','full_spectrum_dimension','spectrum','minimum_eigenvalue','exact_pose_orbit_check','faces','face_grid','source_axes','final_array','progress_file','progress_sha256']);
  }
  const native = {};
  for (const [name, record] of Object.entries(closure.cases)) {
    const original = readSigned(plan.native_directory + '/' + record.file, record.sha256);
    if (original.source.zip_sha256 !== record.signed_zip) throw Error('Different signed cycle ' + name);
    const pair = original.pairs['0-144'], raw = index => original.indices[String(index)];
    const field = ['x_sha256','travel_sha256','theta_deg','travel_mm','force_N','active_counts','projected_C_mm','projected_S_mm','amplitude_ratio','native_projected_inf','stationary','proper_pose','potential_J','torque_Nm'];
    if (pair.indices.join() !== '0,144' || pair.contact.exact_symmetric_difference !== record.terminal_active_difference ||
        pair.same_control_body_shape.aligned_rms_residual_mm !== record.terminal_aligned_rms_mm) throw Error('Incorrect endpoint record ' + name);
    native[name] = {source:original.source, source_text_sha256:record.sha256, states:Object.fromEntries([0,72,144].map(i=>[i,select(raw(i),field)])),
      raw_RMS_mm:pair.six_jet_material_weighted_rms[0], raw_max_mm:pair.six_jet_max_euclidean_norm[0],
      aligned_RMS_mm:pair.same_control_body_shape.aligned_rms_residual_mm, same_x_bytes:pair.same_x_raw, same_travel_bytes:pair.same_travel_raw,
      terminal_minus_start_travel_mm:pair.finger_travel_difference_mm, active_symmetric_difference:pair.contact.exact_symmetric_difference,
      upper_mean_patch_pose:pair.patch_poses.upper_control_patch, lower_patch_pose:pair.patch_poses.lower_patch,
      actual_i144_release_hands:record.actual_terminal_release_hands};
  }
  const retained = primary.original_polar_release_on_source;
  const compactOriginal = row => select(row,['source_rule','x_sha256','extra_sha256','amplitude_ratio','projected_inf','total_potential_J','finger_N','finger_travel_mm']);
  return {
    source:select(plan,['source_run','source_sha','case','artifact_id','zip_sha256','zip_bytes']),
    files:plan.files, held_45:select(held,['origin','stage','final','hand','spectrum_head','spectrum_sha256','independent_source','surface','face_sampling']),
    releases, original_polar_release:{origin:retained.origin, native:compactOriginal(retained.native), on_G5_same_x:compactOriginal(retained.same_field_G5), scope:retained.scope},
    native_endpoint_scope:closure.scope, native, note:'K12/F15 source release observations and the native 16-case endpoint geometry are separate. Both releases start at the corrected held 45-degree field. Return to a resolved shape on the first native cycle and repeated-cycle stability are different measurements.'};
}

function parts(result) {
  const {native, native_endpoint_scope, ...source} = result;
  return {contact_H080_soft_sync_45_source_and_releases_received_4f20805d:source,
          contact_16_native_endpoint_closure_received_4f20805d:{source:result.source, closure:result.files.closure, scope:native_endpoint_scope, cases:native}};
}
const project = process.argv[2] || dirname(dirname(fileURLToPath(import.meta.url)));
const descriptor = process.argv[3] || join(project, 'parameters', 'contact_H080_soft_sync_45_and_native_closure_4f20805d.json');
const output = process.argv[4] || join(project, 'results');
const plan = JSON.parse(readFileSync(descriptor, 'utf8'));
const result = receive(plan, (path, expected) => {
  const bytes = readFileSync(join(project, path));
  if (createHash('sha256').update(bytes).digest('hex') !== expected) throw Error('Source SHA256 differs for ' + path);
  return JSON.parse(bytes);
});
mkdirSync(output, {recursive:true});
for (const [key, row] of Object.entries(parts(result))) writeFileSync(join(output, key + '.json'), JSON.stringify(row, null, 2) + '\n');
