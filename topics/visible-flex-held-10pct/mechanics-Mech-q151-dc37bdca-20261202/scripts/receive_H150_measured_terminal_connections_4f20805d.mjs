import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {pathToFileURL} from 'node:url';

function need(condition, message) {
  if (!condition) throw new Error(message);
}

export function receive(plan, load, hash) {
  const manifest = load('run.json');
  const m = JSON.parse(manifest);
  need(hash(manifest) === plan.manifest_sha256 && Number(m.run_id) === plan.run_id &&
    m.attempt === '1' && m.case === plan.case && m.source_sha === plan.source_sha &&
    m.script_sha256 === plan.entry_sha256 && m.solver_step === 'success', 'Different measured run');
  const args = m.job.args;
  need(args[args.indexOf('--plan-sha') + 1] === plan.original_request_sha256, 'Different physics request');
  const read = name => {
    const raw = load('output/' + name);
    need(hash(raw) === m.outputs[name].sha256, 'Changed source ' + name);
    return JSON.parse(raw);
  };
  const summary = read('terminal_connections.json');
  const source = read('source.json');
  const restoration = read('restoration.json');
  need(plan.size === 'H150' && [0.1,0.2,0.4,0.8].includes(plan.h_mm) &&
    summary.contract === source.contract && summary.size === source.size && source.size === plan.size &&
    summary.h_mm === source.h_mm && source.h_mm === plan.h_mm && source.scale === 1 &&
    source.new_accepted_common_zero_equilibrium_solves === 0 && !summary.common_zero_resolved_again &&
    source.actual_common.complete_G5_source_blocks === 556,
    'Different H150 geometry, thickness or separately measured zero');
  need(args.includes('--resume') && args[args.indexOf('--resume') + 1] === plan.actual_previous_budget &&
    restoration.receipt_sha256 === plan.restored_original_manifest_sha256 && restoration.members > 0,
    'The signed continuation did not restore its own original terminal states');
  const prefix = 'H150_h'+String(Math.round(100*plan.h_mm)).padStart(3, '0');
  const fields = [];
  for (const degree of [0,30,45,60,90]) {
    const s = summary.cases[degree];
    const d = read(s.file);
    const parent = source.incoming[prefix+'-a'+degree+'-i23'];
    const state = d.actual_corrected_state;
    const output = m.outputs[state.member];
    need(d.degree === degree && m.outputs[s.file].sha256 === s.sha256 &&
      d.incoming_history_node && d.state_storage_contract === s.state_storage_contract &&
      d.original_i23.x_sha256 === parent.field.x_sha256 && d.original_i23.npz_sha256 === parent.field.npz_sha256 &&
      d.accepted_common.x_sha256 === source.actual_common.common_field.x_sha256 &&
      d.accepted_common.npz_sha256 === source.actual_common.common_field.npz_sha256 &&
      output.sha256 === state.npz_sha256 && output.npy_raw_payload_sha256['x.npy'] === state.x_sha256,
      'Changed field, incoming history or common zero at '+degree);
    const rules = {};
    for (const label of ['G3','G5']) {
      const v = d['source_'+label];
      need(v.stationarity_pass && v.projected_inf <= v.stationarity_gate && v.old_L1_reference_projected_inf <= v.stationarity_gate &&
        v.constraint_pose_pass && v.registration_min_eigen_mm2 > 0 && v.min_area_ratio > 0, 'Unresolved source '+label);
      rules[label] = {projected_inf:v.projected_inf, retained_projected_inf:v.old_L1_reference_projected_inf, C_mm:v.C_mm,
        S_mm:v.S_mm, membrane_J:v.membrane_J, bending_J:v.bending_J, total_J:v.total_J, C_reaction_N:v.C_reaction_N,
        S_reaction_N:v.S_constraint_reaction_N, torque_Nm:v.torque_Nm, mid_abs:v.quadrature_mid_abs,
        exterior_abs:v.quadrature_exterior_abs, interior_abs:v.quadrature_interior_abs};
    }
    need(d.dual_source_stationarity && s.dual_source_stationarity && d.sampled_meeting_at_reported_engineering_resolution &&
      s.sampled_meeting && d.field_and_observables_meet_common_at_sampled_resolution && s.G5_physical_observables_match_common &&
      d.source_observables_pass_2pct && s.source_energy_reaction_within_2pct &&
      s.registered_RMS_mm === d.G5_common_to_corrected.registered_RMS_mm &&
      s.ratio_to_incoming === d.registered_RMS_fraction_of_actual_incoming_step, 'Result contradiction at '+degree);
    fields.push({degree, source_file:s.file, source_sha256:s.sha256, parent,
      original_i23:d.original_i23, accepted_i24:state, state_storage_contract:d.state_storage_contract,
      method:d.method, source_G3_status:d.source_G3_status, source_G3_steps:d.source_G3_steps, rules,
      registered_RMS_mm:s.registered_RMS_mm, RMS_fraction_of_incoming:s.ratio_to_incoming,
      byte_identical_to_common:d.byte_identical_to_common,
      sampled_connection:true, source_energy_force_angle_pass:d.source_G3_G5.energy_force_amplitude_2pct,
      source_each_face_pass:d.source_G3_G5.each_physical_face_2pct});
  }
  return {producer:plan, controls:'H150, h='+plan.h_mm+' mm, original 48 material-ring samples, L2 M5 F15',
    prior_positive_samples:120, measured_terminal_connections:fields.length, resolved_sampled_control_records:125,
    independent_common:source.actual_common, common_zero_G5_J:read(summary.cases[0].file).accepted_common_G5.total_J,
    max_G3_or_G5_projected_inf:Math.max(...fields.flatMap(f=>Object.values(f.rules).map(r=>r.projected_inf))),
    max_shape_RMS_mm:Math.max(...fields.map(f=>f.registered_RMS_mm)),
    fields, common_zero_resolved_again:false, displacement_space_axis_closed:false, branch_uniqueness_proved:false,
    local_binary_NPZ_reopened_by_receiver:false};
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [base, planFile, output] = process.argv.slice(2);
  if (!base || !planFile || !output) throw new Error('Usage: node RECEIVE.mjs PROJECT_ROOT PLAN.json OUTPUT.json');
  const plan = JSON.parse(fs.readFileSync(planFile,'utf8'));
  const root = path.join(base,'results','runs',String(plan.run_id),'extension-1-'+plan.case);
  const result = receive(plan,n=>fs.readFileSync(path.join(root,n),'utf8'),
    s=>crypto.createHash('sha256').update(s).digest('hex'));
  fs.mkdirSync(path.dirname(output),{recursive:true});
  fs.writeFileSync(output,JSON.stringify(result,null,2)+'\n');
}
