import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {pathToFileURL} from 'node:url';

export function build(plan,read,digest,utfBytes) {
  function check(ok, detail) { if (!ok) throw new Error(detail); }
  function signed(spec) {
    const text = read(spec.path);
    check(utfBytes(text) === spec.bytes && digest(text) === spec.sha256, 'Changed input ' + spec.path);
    return text;
  }
  const csv = signed(plan.positive_csv);
  const positive = JSON.parse(signed(plan.positive_summary));
  const source = JSON.parse(signed(plan.terminal_manifest));
  const control = JSON.parse(signed(plan.terminal_plan));
  const ends = JSON.parse(signed(plan.terminal_index));
  const degrees = [0,30,45,60,90];
  check(positive.body === 'H150' && positive.h_mm === plan.h_mm && positive.full_counts === 120 &&
        positive.terminal_controls_measured === 0 && positive.csv_sha256 === plan.positive_csv.sha256,
        'The positive data have a different body, thickness or origin');
  check(source.source_sha === plan.terminal_producer.source_sha && String(source.run_id) === String(plan.terminal_producer.run) &&
        source.case === plan.terminal_producer.case && source.solver_step === 'success' &&
        source.job.args[source.job.args.indexOf('--plan-sha')+1] === plan.terminal_plan.sha256 &&
        source.outputs['terminal_connections.json'].sha256 === plan.terminal_index.sha256 &&
        ends.h_mm === positive.h_mm && ends.size === positive.body && control.case_label === plan.case_label &&
        JSON.stringify(ends.degrees) === JSON.stringify(degrees) && JSON.stringify(control.degrees) === JSON.stringify(degrees),
        'The five zero-end connections do not belong to this path');
  const lines = csv.trimEnd().split(/\r?\n/);
  const header = lines.shift().split(',');
  const positiveRows = lines.map(line => {
    const values = line.split(',');
    check(values.length === header.length, 'Unexpected positive CSV format');
    return {line, row:Object.fromEntries(header.map((k,i)=>[k,values[i]]))};
  });
  check(positiveRows.length === 120 && new Set(header).size === header.length, 'Incomplete positive control table');
  const output = [header.join(',')];
  const byAngle = {};
  for (const degree of degrees) {
    const group = positiveRows.filter(p=>Number(p.row.degree) === degree);
    const terminal = ends.cases[String(degree)];
    check(group.length === 24 && group.every((p,i)=>Number(p.row.i) === i &&
          Number(p.row.C_over_C0) > 0 && (i === 0 || (p.row.previous_field_link === 'true' &&
          p.row.incoming_x_sha256 === group[i-1].row.x_sha256))), 'Broken positive branch at ' + degree);
    const registered = source.outputs[terminal.file];
    const spec = {path:plan.terminal_index.path.replace(/terminal_connections\.json$/,'')+terminal.file,
                  sha256:terminal.sha256,bytes:registered.bytes};
    check(registered.sha256 === spec.sha256 && terminal.dual_source_stationarity && terminal.sampled_meeting &&
          terminal.G5_physical_observables_match_common && terminal.source_energy_reaction_within_2pct, 'Unaccepted zero end');
    const field = JSON.parse(signed(spec));
    const incoming = control.incoming[plan.case_label+'-a'+degree+'-i23'];
    const previous = group[23].row;
    const x = field.actual_corrected_state;
    const member = source.outputs[x.member];
    check(field.degree === degree && previous.point_sha256 === incoming.document_sha256 &&
          previous.x_sha256 === incoming.field.x_sha256 && previous.x_sha256 === field.original_i23.x_sha256 &&
          incoming.field.npz_sha256 === field.original_i23.npz_sha256 &&
          field.accepted_common.x_sha256 === positive.separate_reference_zero_x_sha256 &&
          field.state_storage_contract === terminal.state_storage_contract &&
          member.sha256 === x.npz_sha256 && member.npy_raw_payload_sha256['x.npy'] === x.x_sha256,
          'The measured incoming or accepted state changed at '+degree);
    const lo = field.source_G3, hi = field.source_G5, rules = field.source_G3_G5;
    const faces = rules.each_physical_face_2pct;
    check(field.dual_source_stationarity && field.sampled_meeting_at_reported_engineering_resolution &&
          field.field_and_observables_meet_common_at_sampled_resolution && field.source_observables_pass_2pct &&
          rules.energy_force_amplitude_2pct && rules.membrane_and_cross_surface_peak_2pct &&
          faces.quadrature_exterior_abs && faces.quadrature_interior_abs &&
          [lo,hi].every(v => v.stationarity_pass && v.constraint_pose_pass && v.projected_inf <= v.stationarity_gate &&
          Number.isFinite(v.C_mm) && Number.isFinite(v.S_mm)), 'A terminal source or face comparison failed');
    const end = {
      degree,i:24,C_over_C0:0,previous_field_link:'true',C_mm:hi.C_mm,S_mm:hi.S_mm,U_J:hi.total_J,
      Um_J:hi.membrane_J,Ub_J:hi.bending_J,radial_force_N:hi.C_reaction_N,torque_Nm:hi.torque_Nm,
      mid_abs:hi.quadrature_mid_abs,exterior_abs:hi.quadrature_exterior_abs,interior_abs:hi.quadrature_interior_abs,
      surface_max_abs:hi.maximum_surface_abs,B_registered_rms_mm:'',G3_projected_inf:lo.projected_inf,
      G5_projected_inf:hi.projected_inf,energy_force_2pct:'True',mid_and_each_face_2pct:'True',
      x_sha256:x.x_sha256,incoming_x_sha256:previous.x_sha256,point_sha256:spec.sha256
    };
    check(header.length === Object.keys(end).length && header.every(k=>Object.hasOwn(end,k)), 'Unexpected output columns');
    output.push(...group.map(p=>p.line),header.map(k=>end[k]).join(','));
    const rows = [...group.map(p=>p.row),end], energy = rows.map(p=>Number(p.U_J));
    check(energy.every(Number.isFinite), 'Nonfinite energy');
    const lowest = Math.min(...energy), highest = Math.max(...energy);
    const force = rows.map(p=>Number(p.radial_force_N));
    check(force.every(Number.isFinite), 'Nonfinite reaction');
    const brackets = [], turns = [];
    for (let i=1;i<rows.length;i++) {
      if (force[i-1]*force[i]<0) brackets.push({indices:[i-1,i],C_over_C0:[Number(rows[i-1].C_over_C0),Number(rows[i].C_over_C0)],
        signed_radial_forces_N:[force[i-1],force[i]]});
      if (i+1<rows.length && (energy[i]-energy[i-1])*(energy[i+1]-energy[i])<0) {
        turns.push({i, C_over_C0:Number(rows[i].C_over_C0),U_J:energy[i],kind:energy[i]<energy[i-1]?'sampled_minimum':'sampled_maximum'});
      }
    }
    byAngle[degree] = {...positive.by_angle[degree],sampled_reaction_sign_brackets:brackets,internal_sampled_turns:turns,
      represented_controls:25,highest_sample_index:energy.indexOf(highest),
      highest_sampled_energy_J:highest,maximum_sampled_increase_above_full_J:highest-energy[0],
      lowest_sample_index:energy.indexOf(lowest),lowest_sampled_energy_J:lowest,terminal_connected_to_reference_zero:true,
      corrected_zero_G5_J:hi.total_J,corrected_zero_minus_sampled_minimum_J:hi.total_J-lowest,
      terminal_to_reference_registered_RMS_mm:terminal.registered_RMS_mm,
      retained_G3_inf:lo.old_L1_reference_projected_inf,retained_G5_inf:hi.old_L1_reference_projected_inf,
      actual_i24_x_sha256:x.x_sha256,source_document:spec};
  }
  const table=output.join('\n')+'\n';
  const summary={...positive,full_counts:125,terminal_controls_measured:5,csv_sha256:digest(table),by_angle:byAngle,
    source_plan_sha256:plan.terminal_plan.sha256,positive_source_plan_sha256:positive.source_plan_sha256,
    sources:{positive_csv:plan.positive_csv,positive_summary:plan.positive_summary,
      terminal_index:plan.terminal_index,terminal_manifest:plan.terminal_manifest,terminal_producer:plan.terminal_producer},
    prescribed_zero_amplitude_with_measured_C_S:true,terminal_rms_compares_to_own_zero_reference:true,
    terminal_B_registered_rms_measured:false};
  return {table,summary};
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [base, planFile, folder] = process.argv.slice(2);
  if (!base || !planFile || !folder) throw new Error('Provide project directory, plan and output directory');
  const plan=JSON.parse(fs.readFileSync(planFile,'utf8'));
  const digest=t=>crypto.createHash('sha256').update(t).digest('hex');
  const {table,summary}=build(plan,k=>fs.readFileSync(path.join(base,k),'utf8'),digest,t=>Buffer.byteLength(t,'utf8'));
  fs.mkdirSync(folder,{recursive:true});
  fs.writeFileSync(path.join(folder,plan.output_stem+'.csv'),table);
  fs.writeFileSync(path.join(folder,plan.output_stem+'.json'),JSON.stringify(summary,null,2)+'\n');
}
