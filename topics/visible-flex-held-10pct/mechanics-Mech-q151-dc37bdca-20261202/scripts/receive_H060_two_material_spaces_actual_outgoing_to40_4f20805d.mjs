import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { createHash } from 'node:crypto';

function compile(plan, readText, digest, byteLength) {
  function requireValue(test, message) {
    if (!test) throw new Error(message);
  }
  function checked(path, expected) {
    const value = readText(path);
    requireValue(byteLength(value) === expected.bytes &&
      digest(value) === expected.sha256, `Incorrect source bytes at ${path}`);
    return value;
  }
  function member(name) {
    return checked(plan.canonical_output + name, manifest.outputs[name]);
  }
  function csvRows(value) {
    const [header, ...lines] = value.trimEnd().split(/\r?\n/);
    const names = header.split(',');
    return lines.map(line => {
      const fields = line.split(',');
      requireValue(fields.length === names.length, 'Unexpected source CSV columns');
      return Object.fromEntries(names.map((name, i) => [name, fields[i]]));
    });
  }
  const manifest = JSON.parse(checked(plan.canonical_manifest.path, plan.canonical_manifest));
  requireValue(manifest.source_sha === plan.canonical_source, 'Unexpected canonical producer');
  const f5rows = csvRows(member(plan.canonical_csv));
  const f5summary = JSON.parse(member(plan.canonical_summary));
  const figures = JSON.parse(member(plan.canonical_figures));
  const f15rows = csvRows(checked(plan.legacy_csv.path, plan.legacy_csv))
    .filter(row => row.direction === 'outgoing');
  const joins = JSON.parse(checked(plan.legacy_joins.path, plan.legacy_joins));
  const matched = joins.three_actual_outgoing_G5_shape_joins;
  requireValue(joins.actual_74point_table_sha256 === plan.legacy_csv.sha256 &&
    figures.csv_sha256 === manifest.outputs[plan.canonical_csv].sha256 &&
    figures.summary_sha256 === manifest.outputs[plan.canonical_summary].sha256, 'Broken path table source');
  const outputFigures = Object.entries(figures.figures).map(([name, file]) => {
    const output = manifest.outputs[name];
    requireValue(output.bytes === file.bytes && output.sha256 === file.sha256, 'Figure record mismatch');
    return { path: plan.canonical_output + name, ...file };
  });
  const columns = {
    C_mm: 'C_mm', total_J: 'total_J', membrane_J: 'membrane_J', bending_J: 'bending_J', torque_Nm: 'torque_Nm',
    quadrature_mid_abs: 'membrane_peak_abs', quadrature_exterior_abs: 'exterior_peak_abs',
    quadrature_interior_abs: 'interior_peak_abs', maximum_surface_abs: 'maximum_surface_abs'
  };
  const data = ['degree,quantity,F15_G5,F5_G5,F5_minus_F15,absolute_difference,relative_to_abs_F5,within_2pct'];
  requireValue(f5rows.length === 9 && f5summary.actual_rows.length === 9 &&
    plan.legacy_points.length === 8 && Number(f15rows[0].degree) === 0, 'Unexpected span');
  const rows = [];
  for (let i = 1; i < f5rows.length; i++) {
    const degree = 5 * i;
    const a = f5rows[i], b = f15rows[i], row = f5summary.actual_rows[i];
    const f15 = JSON.parse(checked(plan.legacy_points[i-1].path, plan.legacy_points[i-1]));
    const f5 = JSON.parse(member(row.document));
    requireValue(row.degree === degree && Number(a.degree) === degree && Number(b.degree) === degree &&
      a.leg === 'out' && f15.degree === degree && f5.degree === degree &&
      f5.control.degree === degree && f5.control.target_mm === null && f15.target_mm === null &&
      f15.h_mm === 0.6 && f5.h_mm === f15.h_mm && f15.L2_dimension === 2985 && f5.n_coeff === 3009 &&
      JSON.stringify(f5.material_ring_q) === JSON.stringify(f15.material_ring_q), `Different controls at ${degree}`);
    requireValue(row.document_sha256 === manifest.outputs[row.document].sha256 &&
      a.document_sha256 === row.document_sha256 && row.node_contract === f5.node_contract &&
      row.field.x_sha256 === f5.field.x_sha256 && row.field.npz_sha256 === f5.field.npz_sha256 &&
      b.x_sha256 === f15.field.x_sha256, `Field identity mismatch at ${degree}`);
    const previousF15 = degree === 35 ? matched['30'].from_low_x : f15rows[i-1].x_sha256;
    requireValue(f15.actual_previous_parent.x_sha256 === previousF15 &&
      (!matched[degree] || matched[degree].from_A_x === b.x_sha256), `Unexpected F15 parent at ${degree}`);
    if (i === 1) {
      requireValue(f5.actual_previous_parent.actual_natural_A_ancestry_preserved === true &&
        f15.actual_previous_parent.record.exact_model_identity === 'X=A', 'Missing natural start');
    } else {
      const previous = f5summary.actual_rows[i-1];
      requireValue(f5.actual_previous_parent.field.x_sha256 === previous.field.x_sha256 &&
        f5.actual_previous_parent.document_sha256 === previous.document_sha256 &&
        f5.actual_previous_parent.node_contract === previous.node_contract, `Unexpected F5 parent at ${degree}`);
    }
    requireValue(f5.source_stationarity_both && f15.L2_source_qualified, `Unqualified source at ${degree}`);
    for (const point of [f15, f5]) {
      for (const rule of [point.G3, point.G5]) {
        requireValue(rule.stationarity_pass === true && rule.constraint_pose_pass === true &&
          rule.projected_inf <= rule.stationarity_gate && rule.stationarity_gate === 2e-5 &&
          rule.active_C_nonnegative === false && rule.C_mm > 0 && rule.C_reaction_N === null,
          `Source stationarity or control failed at ${degree}`);
      }
      const measures = Object.values(point.source_quadrature.all_observables);
      requireValue(measures.length === 10 && measures.every(m => m.passes_fine_2pct),
        `Source quadrature mismatch at ${degree}`);
    }
    const over = {};
    let largest = 0;
    for (const [name, key] of Object.entries(columns)) {
      const oldValue = f15.G5[name], newValue = f5.G5[name];
      requireValue(Number.isFinite(oldValue) && Number.isFinite(newValue) &&
        oldValue === Number(b[name]) && newValue === Number(a[key]) && newValue === row[key],
        `Different G5 ${name} at ${degree}`);
      const delta = newValue - oldValue;
      const relative = newValue === 0 ? null : Math.abs(delta) / Math.abs(newValue);
      if (relative === null || relative > 0.02) over[name] = relative;
      if (relative !== null) largest = Math.max(largest, relative);
      data.push([degree,name,oldValue,newValue,delta,Math.abs(delta),relative ?? '',relative === null ? '' : Number(relative <= 0.02)].join(','));
    }
    rows.push({degree, F15_field: f15.field.x_sha256, F5_field: f5.field.x_sha256,
      F15_parent: previousF15, F15_g3_inf: f15.G3.projected_inf, F15_g5_inf: f15.G5.projected_inf,
      F5_g3_inf: f5.G3.projected_inf, F5_g5_inf: f5.G5.projected_inf,
      surpassing_2pct_or_undefined: over, maximum_relative_difference: largest});
  }
  const stopRecord = f5summary.stop;
  const stop = JSON.parse(member(stopRecord.document));
  requireValue(stopRecord.document_sha256 === manifest.outputs[stopRecord.document].sha256 &&
    stop.degree === 45 && stop.G3_status === 'G3_line_search_stalled' && !stopRecord.G3_valid && !stopRecord.G5_valid &&
    stop.actual_previous_parent.field.x_sha256 === rows.at(-1).F5_field, 'Unresolved continuation differs');
  const csv = data.join('\n') + '\n';
  return {csv, summary: {run: manifest.run_id, producer: manifest.source_sha, size: 'H150', h_mm: 0.6,
    control: 'Positive free C, S=0 at each outgoing orientation; six pose constraints.', coefficient_counts: {F15:2985,F5:3009},
    relative_denominator: 'absolute F5 G5 value', comparisons: data.length-1,
    physical_F15_G5_joins_mm: matched, F15_35_parent: 'Independently relaxed 30-degree well matched to the natural branch in registered shape.',
    rows, unresolved_F5: {degree:45,status:stop.G3_status,field:stop.field.x_sha256,G3:stop.G3.projected_inf,
      G5:stop.G5.projected_inf,C_mm:stop.G5.C_mm,gate:stop.G5.stationarity_gate}, canonical_figures: outputFigures,
    canonical_complete: false, common_space_convergence_demonstrated: false, complete_deformed_stability_classification: false,
    binary_fields_reopened: false, csv_sha256: digest(csv)}};
}

const [project, planPath, outputStem] = process.argv.slice(2);
if (!project || !planPath || !outputStem) {
  throw new Error('Usage: node receive.mjs PROJECT PLAN OUTPUT_STEM');
}
const readText = path => readFileSync(resolve(project, path), 'utf8');
const digest = value => createHash('sha256').update(value).digest('hex');
const plan = JSON.parse(readText(planPath));
const { csv, summary } = compile(plan, readText, digest, value => Buffer.byteLength(value));
writeFileSync(outputStem + '.csv', csv);
writeFileSync(outputStem + '.json', JSON.stringify(summary, null, 2) + '\n');
