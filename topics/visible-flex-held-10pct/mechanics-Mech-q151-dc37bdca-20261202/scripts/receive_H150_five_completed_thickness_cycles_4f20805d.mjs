import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

function receive(plan, read, digest, size) {
  function original(record) {
    const content = read(record.path);
    if (digest(content) !== record.sha256 || size(content) !== record.bytes) throw Error(record.path);
    return content;
  }
  const prior = JSON.parse(original(plan.four_completed));
  const thin = JSON.parse(original(plan.thin_completed));
  const csv = original(plan.thin_csv);
  if (thin.accepted_nodes !== 73 || thin.wall_mm !== 0.1 || thin.angular_step_deg !== 5 ||
      thin.source_files.history.sha256 !== plan.thin_csv.sha256 || prior.wall_mm.join(',') !== '0.2,0.4,0.6,0.8' ||
      prior.orientation_step_deg !== 5 || prior.material_phase_spacing_deg !== thin.material_phase_spacing_deg ||
      prior.measured_same_control_normalized_amplitudes.length !== 73) throw Error('Incompatible histories');
  const [header, ...lines] = csv.trimEnd().split(/\r?\n/);
  const columns = header.split(',');
  if (lines.length !== 73) throw Error('Incomplete history');
  const peaks = [{ h_mm: thin.wall_mm, absolute: thin.measured_peak_absolute },
    ...prior.measured_global_peak_absolute_and_location.map(({h_mm, peaks}) => ({
      h_mm, absolute: Object.fromEntries(Object.entries(peaks).map(([key, value]) => [key, value.absolute]))
    }))];
  const controls = lines.map((line, i) => {
    const values = line.split(',');
    const row = Object.fromEntries(columns.map((key, j) => [key, values[j]]));
    const other = prior.measured_same_control_normalized_amplitudes[i];
    if (values.length !== columns.length || Number(row.index) !== i || Number(row.degree) !== other.degree ||
        row.leg !== other.leg || row.source_stationarity_both !== 'True' ||
        !Number.isFinite(Number(row.C_over_C0))) throw Error('Different control at row ' + i);
    const amplitudes = [Number(row.C_over_C0), ...other.C_over_C0];
    return {index: i, degree: other.degree, leg: row.leg, C_over_C0: amplitudes,
      span_percentage_points: 100 * (Math.max(...amplitudes) - Math.min(...amplitudes))};
  });
  const scales = {};
  for (const quantity of ['total_J','torque_Nm']) {
    function compare(a,b) {
      const ratio = b.absolute[quantity] / a.absolute[quantity];
      return {h_from_mm:a.h_mm, h_to_mm:b.h_mm, peak_ratio:ratio,
        log_secant_slope: Math.log(ratio)/Math.log(b.h_mm/a.h_mm)};
    }
    scales[quantity] = {adjacent: peaks.slice(1).map((p,i) => compare(peaks[i],p)),
      endpoints: compare(peaks[0],peaks.at(-1))};
  }
  return {model:'H150', h_mm:peaks.map(p=>p.h_mm), material_phase_spacing_deg:5,
    orientation_step_deg:5, measured_controls_per_case:73, total_source_rows:365, sources:plan,
    peak_absolute_responses:peaks, thickness_scaling:scales,
    largest_amplitude_span: controls.reduce((a,b)=>a.span_percentage_points >= b.span_percentage_points ? a : b),
    paired_controls: controls,
    scope:'Each thickness follows its own accepted predecessors on both legs. All peaks are sampled. Thickness secants refer to this material space and control spacing. The separate D150 geometry is excluded.'};
}

const root=dirname(dirname(fileURLToPath(import.meta.url)));
const read=p=>readFileSync(join(root,p),'utf8');
const plan=JSON.parse(read('parameters/H150_five_completed_thickness_cycles_4f20805d.json'));
const result=receive(plan,read,s=>createHash('sha256').update(s).digest('hex'),s=>Buffer.byteLength(s,'utf8'));
writeFileSync(join(root,'results/source_receipts/H150_five_completed_thickness_cycles_4f20805d.json'),JSON.stringify(result,null,2)+'\n');
