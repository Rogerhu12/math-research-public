import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {pathToFileURL} from 'node:url';

function requireValue(condition, message) {
  if (!condition) throw new Error(message);
}

export function compile(plan, read, digest, byteCount) {
  function checked(spec) {
    const text = read(spec.path);
    requireValue(byteCount(text) === spec.bytes && digest(text) === spec.sha256, 'Changed input ' + spec.path);
    return text;
  }
  const csv = checked(plan.positive_csv);
  const positive = JSON.parse(checked(plan.positive_summary));
  const ends = JSON.parse(checked(plan.terminal_receipt));
  checked(plan.original_svg_renderer);
  const degrees = [0, 30, 45, 60, 90];
  requireValue(plan.geometry === 'D150' && plan.h_mm === 0.6 &&
    JSON.stringify(plan.degrees) === JSON.stringify(degrees), 'Unexpected target');
  requireValue(positive.body === 'D150' && positive.h_mm === plan.h_mm &&
    positive.full_counts === 120 && positive.csv_sha256 === plan.positive_csv.sha256 &&
    positive.terminal_controls_measured === 0, 'Unexpected positive control table');
  requireValue(ends.producer.run_id === 47304670579 && ends.producer.artifact_id === 15831570694 &&
    ends.measured_terminal_connections === 5 && ends.resolved_sampled_control_records === 125 &&
    ends.common_zero_resolved_again === false && ends.independent_common.common_field.x_sha256 ===
    positive.zero_reference_x_sha256, 'Different measured terminal controls or zero field');
  const lines = csv.trimEnd().split(/\r?\n/);
  const header = lines.shift().split(',');
  requireValue(lines.length === 120 && new Set(header).size === header.length, 'Incomplete positive table');
  const parsed = lines.map(line => {
    const cells = line.split(',');
    requireValue(cells.length === header.length, 'Changed positive table format');
    return {line, row: Object.fromEntries(header.map((key,i) => [key, cells[i]]))};
  });
  const output = [header.join(',')];
  const byAngle = {};
  for (const degree of degrees) {
    const group = parsed.filter(p => Number(p.row.degree) === degree);
    const term = ends.fields.find(p => p.degree === degree);
    requireValue(group.length === 24 && group.every((p,i) => Number(p.row.i) === i &&
      Number(p.row.C_over_C0) > 0 && (i === 0 || p.row.previous_field_link === 'true')) &&
      term && term.sampled_connection && term.source_energy_force_angle_pass &&
      Object.values(term.source_each_face_pass).every(v => v === true), 'Incomplete path ' + degree);
    const last = group.at(-1).row;
    requireValue(last.x_sha256 === term.original_i23.x_sha256 &&
      last.source_document_sha256 === term.parent.document_sha256 &&
      term.original_i23.npz_sha256 === term.parent.field.npz_sha256 &&
      term.state_storage_contract.length === 64, 'Unmatched incoming measured state');
    const g = term.rules.G3, f = term.rules.G5;
    requireValue([g, f].every(q => Number.isFinite(q.projected_inf) && q.projected_inf <= 2e-5 &&
      q.retained_projected_inf <= 2e-5 && Number.isFinite(q.C_mm) && Number.isFinite(q.S_mm)),
      'The corrected state or its retained space did not reach the zero control');
    const end = {
      degree, i:24, C_over_C0:0, C_mm:f.C_mm, S_mm:f.S_mm, U_J:f.total_J,
      Um_J:f.membrane_J, Ub_J:f.bending_J, radial_force_N:f.C_reaction_N, torque_Nm:f.torque_Nm,
      mid_abs:f.mid_abs, exterior_abs:f.exterior_abs, interior_abs:f.interior_abs,
      surface_max_abs:Math.max(f.exterior_abs,f.interior_abs), B_registered_rms_mm:'',
      G3_full_inf:g.projected_inf, G5_full_inf:f.projected_inf,
      G3_retained_inf:g.retained_projected_inf, G5_retained_inf:f.retained_projected_inf,
      dual_source_stationary:true, energy_force_2pct:term.source_energy_force_angle_pass,
      mid_and_faces_2pct:true, previous_field_link:true, matches_common_zero:true,
      source_document_sha256:term.source_sha256, x_sha256:term.accepted_i24.x_sha256
    };
    requireValue(header.length === Object.keys(end).length && header.every(k => Object.hasOwn(end,k)),
      'Unexpected columns at the zero control');
    output.push(...group.map(p=>p.line), header.map(k=>end[k]).join(','));
    const rows = [...group.map(p=>p.row), end];
    const energies = rows.map(p=>Number(p.U_J)), forces=rows.map(p=>Number(p.radial_force_N));
    requireValue(energies.every(Number.isFinite) && forces.every(Number.isFinite), 'Nonfinite measured path');
    const lowest = Math.min(...energies), highest = Math.max(...energies);
    const brackets = [];
    for (let j=1;j<forces.length;j++) {
      if (forces[j-1]*forces[j] < 0) brackets.push({before:j-1,after:j,radial_forces_N:[forces[j-1],forces[j]]});
    }
    byAngle[degree] = {
      represented_controls:25, terminal_connected_to_reference_zero:true,
      actual_i23_x_sha256:last.x_sha256, actual_i24_x_sha256:end.x_sha256,
      corrected_zero_G5_J:end.U_J, registered_RMS_to_common_mm:term.registered_RMS_mm,
      highest_sample_index:energies.indexOf(highest), lowest_sample_index:energies.indexOf(lowest),
      lowest_sampled_energy_J:lowest, maximum_sampled_increase_above_full_J:highest-energies[0],
      corrected_zero_minus_lowest_sample_J:energies[24]-lowest,
      reaction_sign_brackets_between_measured_controls:brackets
    };
  }
  const table = output.join('\n') + '\n';
  return {table, summary:{
    body:'D150', h_mm:plan.h_mm, C0_mm:positive.C0_mm, original_control_rings:48,
    displacement_space:'L2 meridian, M5, F15', energy_source:'G5 / 128-angle',
    full_counts:125, positive_amplitude_controls:120, terminal_controls_measured:5,
    separate_reference_zero_J:positive.separate_reference_zero_J,
    separate_reference_zero_Um_J:positive.separate_reference_zero_Um_J,
    separate_reference_zero_Ub_J:positive.separate_reference_zero_Ub_J,
    independent_free_30_low_well_to_zero_J:positive.free_30_low_well_to_separate_signed_zero_rise_J,
    by_angle:byAngle, csv_sha256:digest(table), sources:{
      positive_csv:plan.positive_csv, positive_summary:plan.positive_summary,
      five_corrected_endpoints:plan.terminal_receipt, terminal_producer:ends.producer},
    endpoint_C_over_C0_is_prescribed:true, endpoint_C_mm_and_S_mm_are_measured:true,
    endpoint_B_registration_against_B_unmeasured:true, sampled_extrema_only:true,
    branch_uniqueness_proved:false, adjacent_displacement_spaces_verified:false, new_equilibria:0
  }};
}

export function markJoinedGraph(raw) {
  function replaceMeasuredText(s, original, replacement) {
    requireValue(s.split(original).length === 2, 'Unexpected original renderer layout');
    return s.replace(original, replacement);
  }
  let svg = replaceMeasuredText(raw,
    'An open marker at zero denotes a separate reference field.',
    'All five zero-amplitude fields were reached from the final positive control and independently checked against the common zero reference.');
  svg = replaceMeasuredText(svg,
    '<circle cx="746" cy="469" r="4" fill="white" stroke="#52626b" stroke-width="1.4"/>',
    '');
  svg = replaceMeasuredText(svg,
    '<text x="762" y="473" text-anchor="start" font-size="12" font-weight="400">C = 0 reference field</text>',
    '<text x="738" y="473" text-anchor="start" font-size="12" font-weight="400">25 measured controls per path</text>');
  svg = replaceMeasuredText(svg, 'A gap marks an unverified connection.',
    'Each zero endpoint passed both source checks.');
  requireValue((svg.match(/r="1.6" fill=/g) || []).length === 375, 'Expected five paths of 25 three-component readings');
  return svg;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [base, planFile, out] = process.argv.slice(2);
  requireValue(base && planFile && out, 'Usage: node BUILDER.mjs PROJECT_ROOT PLAN.json OUTPUT_DIRECTORY');
  const plan = JSON.parse(fs.readFileSync(planFile,'utf8'));
  const read = key => fs.readFileSync(path.join(base,key),'utf8');
  const digest = text => crypto.createHash('sha256').update(text).digest('hex');
  const {table,summary} = compile(plan,read,digest,text=>Buffer.byteLength(text,'utf8'));
  fs.mkdirSync(out,{recursive:true});
  const work=fs.mkdtempSync(path.join(out,'.joined-curves-'));
  try {
    const local=ext=>path.join(work,plan.output_stem+'.'+ext);
    fs.writeFileSync(local('csv'),table);
    fs.writeFileSync(local('json'),JSON.stringify(summary,null,2)+'\n');
    execFileSync(process.execPath,[path.join(base,plan.original_svg_renderer.path),
      local('csv'),local('json'),local('svg')],{stdio:'pipe'});
    fs.writeFileSync(local('svg'),markJoinedGraph(fs.readFileSync(local('svg'),'utf8')));
    for (const ext of ['csv','json','svg']) {
      fs.renameSync(local(ext),path.join(out,plan.output_stem+'.'+ext));
    }
  } finally {
    fs.rmSync(work,{recursive:true,force:true});
  }
}
