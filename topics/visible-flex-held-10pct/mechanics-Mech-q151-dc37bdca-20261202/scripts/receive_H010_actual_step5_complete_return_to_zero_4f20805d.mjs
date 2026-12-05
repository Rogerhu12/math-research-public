import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

function receive(plan, read, sha256, byteLength) {
  function check(test, message) {
    if (!test) throw new Error(message);
  }
  function verified(key) {
    const source = plan.sources[key];
    const content = read(source.path);
    check(byteLength(content) === source.bytes && sha256(content) === source.sha256, source.path);
    return content;
  }
  function csv(content) {
    const [header, ...lines] = content.trimEnd().split(/\r?\n/);
    const keys = header.split(',');
    return lines.map(line => {
      const values = line.split(',');
      check(values.length === keys.length, 'Unexpected CSV columns');
      return Object.fromEntries(keys.map((key,i) => [key,values[i]]));
    });
  }
  const manifest = JSON.parse(verified('readback_manifest'));
  const registration = JSON.parse(verified('producer_registration'));
  const prior = JSON.parse(verified('prior_receipt'));
  const priorCSV = verified('prior_history');
  const status = JSON.parse(verified('status'));
  const rawCSV = verified('history');
  const pairs = csv(verified('comparisons'));
  const fields = JSON.parse(verified('new_sources'));
  for (const key of ['status','history','comparisons','new_sources']) {
    const source = plan.sources[key];
    const name = source.path.split('/').pop();
    check(manifest.outputs[name].sha256 === source.sha256 && manifest.outputs[name].bytes === source.bytes, name);
  }
  check(Number(manifest.run_id) === plan.readback_run &&
    manifest.job.args.includes(plan.sources.producer_registration.sha256), 'Readback provenance');
  check(registration.run_id === plan.original_producer_run && registration.archive_id === plan.original_archive_id &&
    registration.archive_sha256 === plan.original_archive_sha256 && status.producer === registration.archive_sha256,
    'Original archive provenance');
  check(sha256(priorCSV) === registration.incoming_history[1] && rawCSV.startsWith(priorCSV) &&
    csv(priorCSV).length === prior.accepted_prefix && prior.accepted_prefix === 33, 'Stored incoming rows');
  const rows = csv(rawCSV);
  const observables = ['C_mm','total_J','membrane_J','bending_J','torque_Nm','membrane_peak_abs','exterior_peak_abs','interior_peak_abs','maximum_surface_abs'];
  const atEnd = rows[72];
  check(rows.length === 73 && status.accepted_rows === 73 && status.planned_rows === 73 &&
    status.cycle_complete && status.next_control === null && status.source_csv.sha256 === sha256(rawCSV), 'Incomplete history');
  for (const [i,row] of rows.entries()) {
    check(Number(row.index) === i && Number(row.degree) === 5 * Math.min(i,72-i) &&
      row.leg === (i <= 36 ? 'out' : 'return') && row.source_stationarity_both === 'True' &&
      observables.every(q => Number.isFinite(Number(row[q]))), 'Control ' + i);
  }
  const previous = JSON.parse(verified('prior_registration'));
  const accepted = previous.files['points/cycle_032/point_result.json'];
  const stopped = previous.files['points/cycle_033/point_result.json'];
  check(fields.length === 40 && prior.h_mm === 0.1 && previous.producer === prior.producer &&
    previous.files['history_identity.json'] === registration.history_identity_sha256 &&
    status.source_identity.sha256 === registration.history_identity_sha256 &&
    registration.incoming_result[1] === plan.sources.prior_receipt.sha256 &&
    registration.incoming_registration[1] === plan.sources.prior_registration.sha256 &&
    accepted === registration.last_original_sha256 && accepted === rows[32].document_sha256 &&
    stopped === registration.original_stopped_sha256 && stopped === fields[0].original_165_iteration65 &&
    fields[0].field.iteration === fields[0].source_iteration_now && fields[0].field.iteration >= 65,
    'Incoming 160 degree field and unfinished 165 degree iteration');
  for (const [offset,field] of fields.entries()) {
    const i = offset + 33;
    check(field.index === i && field.degree === Number(rows[i].degree) &&
      field.parent === rows[i-1].document_sha256 && field.source.sha256 === rows[i].document_sha256 &&
      field.source.member === rows[i].document && field.field.member.endsWith('/'+field.field.x_sha256+'.npz') &&
      field.verified_field_bytes > 0, 'Stored field and predecessor ' + i);
    for (const rule of ['G3','G5']) {
      const residual = field[rule+'_inf'];
      const force = field.forces[rule];
      check(Number.isFinite(residual) && residual >= 0 && residual <= status.source_stationarity_gate &&
        force.member.includes('/'+field.field.x_sha256+'/') && force.bytes > 0 &&
        /^[a-f0-9]{64}$/.test(force.sha256) && /^[a-f0-9]{64}$/.test(force.payload), 'Original force ' + rule + ', ' + i);
    }
  }
  const pairStats = Object.fromEntries(observables.map(q => [q,{compared:0,passed:0,max_absolute_difference:0,failed_absolute_maximum:0,failed_degrees:[]}]));
  let maximumPassingRelative = 0;
  let passCount = 0;
  check(pairs.length === 36 * observables.length, 'Comparison length');
  for (const [k,pair] of pairs.entries()) {
    const i = 37 + Math.floor(k/observables.length);
    const q = observables[k%observables.length];
    const out = Number(rows[72-i][q]), back = Number(rows[i][q]);
    const absolute = Math.abs(back-out), relative = out === 0 ? null : absolute/Math.abs(out);
    const pass = relative === null ? absolute === 0 : relative <= 0.02;
    check(Number(pair.index) === i && Number(pair.degree) === Number(rows[i].degree) &&
      pair.quantity === q && Number(pair.outgoing) === out && Number(pair.returning) === back &&
      Number(pair.absolute_difference) === absolute &&
      (relative === null ? pair.relative_to_abs_outgoing === '' : Number(pair.relative_to_abs_outgoing) === relative) &&
      (pair.within_2pct === 'True') === pass, 'Incoming comparison ' + k);
    const stats = pairStats[q];
    stats.compared++;
    stats.max_absolute_difference = Math.max(stats.max_absolute_difference,absolute);
    if (pass) {
      stats.passed++;
      passCount++;
      maximumPassingRelative = Math.max(maximumPassingRelative,relative || 0);
    } else {
      stats.failed_degrees.push(Number(rows[i].degree));
      stats.failed_absolute_maximum = Math.max(stats.failed_absolute_maximum,absolute);
    }
  }
  check(passCount === status.within_2pct && pairs.length === status.compared_out_return, 'Source totals');
  const work = [0,0];
  for (let i=1; i<rows.length; i++) {
    const first=rows[i-1], second=rows[i];
    const radians=(Number(second.degree)-Number(first.degree))*Math.PI/180;
    work[i<=36?0:1] += 0.5*(Number(first.torque_Nm)+Number(second.torque_Nm))*radians;
  }
  check(Math.abs(work[0]-status.outgoing_work_J)<1e-15 &&
    Math.abs(work[1]-status.actual_return_work_J)<1e-15 &&
    Math.abs(work[0]+work[1]-status.cycle_work_J)<1e-15,'Trapezoidal work');
  const peaks=Object.fromEntries(observables.map(q=>[q,Math.max(...rows.map(r=>Math.abs(Number(r[q]))))]));
  check(observables.every(q=>peaks[q]===status.measured_maximum_absolute[q]),'Nine peaks');
  check(fields.at(-1).field.x_sha256===status.actual_last_control.field.x_sha256,'Terminal field identity');
  return {
    model:'H150',wall_mm:0.1,control:'orientation sweep with free nonnegative lobe amplitude',
    angular_step_deg:5,material_phase_spacing_deg:5,original_archive:{
      run_id:registration.run_id,job_id:registration.job_id,artifact_id:registration.archive_id,
      bytes:registration.archive_bytes,sha256:registration.archive_sha256},
    readback:{run:plan.readback_run,job:plan.readback_job,archive:plan.readback_archive},source_publication:plan.publication,source_files:plan.sources,history_contract:registration.history_contract,
    accepted_nodes:rows.length,original_prefix_nodes:prior.accepted_prefix,
    additional_verified_nodes:fields.length,new_fields_largest_projected_residual:{
      G3:Math.max(...fields.map(x=>x.G3_inf)),G5:Math.max(...fields.map(x=>x.G5_inf))},
    terminal:{degree:0,C_mm:Number(atEnd.C_mm),C_over_C0:Number(atEnd.C_over_C0),total_J:Number(atEnd.total_J),
      torque_Nm:Number(atEnd.torque_Nm),maximum_surface_abs:Number(atEnd.maximum_surface_abs),
      G3_projected_residual:fields.at(-1).G3_inf,G5_projected_residual:fields.at(-1).G5_inf,
      field:fields.at(-1).field},
    measured_peak_absolute:peaks,work_J:{outgoing:status.outgoing_work_J,returning:status.actual_return_work_J,cycle:status.cycle_work_J},
    absolute_cycle_work_over_peak_total_energy:Math.abs(status.cycle_work_J)/peaks.total_J,
    comparison:{pairs:36,quantities:observables.length,passed:passCount,compared:pairs.length,
      maximum_passing_relative:maximumPassingRelative,by_quantity:pairStats},
    original_source_quadrature_exceptions:status.exceptions_on_new_sources,
    scope:'All 73 fields satisfy both source stationarity checks in the recorded F5 space. Return pairs compare the same imposed angle. Absolute differences are retained for near-zero and zero denominators. The recorded terminal comparisons use amplitude, energy, torque and surface strains.'
  };
}

const root = dirname(dirname(fileURLToPath(import.meta.url)));
const read = path => readFileSync(join(root,path),'utf8');
const hash = raw => createHash('sha256').update(raw).digest('hex');
const plan = JSON.parse(read('parameters/H010_actual_step5_complete_return_to_zero_4f20805d.json'));
const result = receive(plan,read,hash,raw => Buffer.byteLength(raw,'utf8'));
writeFileSync(join(root,'results/source_receipts/H010_actual_step5_complete_return_to_zero_4f20805d.json'), JSON.stringify(result,null,2)+'\n');
