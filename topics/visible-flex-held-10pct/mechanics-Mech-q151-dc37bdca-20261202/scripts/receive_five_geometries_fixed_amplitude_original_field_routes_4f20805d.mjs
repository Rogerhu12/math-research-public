import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

function check(ok, message) {
  if (!ok) throw new Error(message);
}

function originalRows(text) {
  const [head, ...lines] = text.trimEnd().split(/\r?\n/);
  const columns = head.split(',');
  return lines.map(line => {
    const fields = line.split(',');
    check(fields.length === columns.length, 'Signed CSV has an unexpected column count');
    return Object.fromEntries(columns.map((name, index) => [name, fields[index]]));
  });
}

function pickSource(plan, body, angle, i) {
  const natural = angle === 0 && i === 0;
  const matches = plan.archives.filter(({selection}) =>
    selection.bodies.includes(body) && selection.angles.includes(angle) &&
    selection.index_range[0] <= i && i <= selection.index_range[1]);
  check(matches.length === (natural ? 0 : 1), 'Expected exactly one original route for ' + [body, angle, i]);
  return natural ? null : matches[0];
}

export function inventory(plan, inputs, sha256, byteLength) {
  const signed = (path, bytes, sha) => {
    const text = inputs[path];
    check(typeof text === 'string' && byteLength(text) === bytes && sha256(text) === sha,
      'Original input changed: ' + path);
    return text;
  };
  check(plan.curves.length === 5 && plan.archives.length === 23, 'Wrong source register');
  const positive = new Set(plan.archives.map(v => v.artifact));
  check(positive.size === 23, 'Duplicate official artifact identifier');
  const rows = [];
  const curves = [];
  for (const item of plan.curves) {
    const measurement = JSON.parse(signed(item.summary, item.summary_bytes, item.summary_sha256));
    check(measurement.body === item.case_size && measurement.h_mm === item.h_mm &&
      measurement.C0_mm === item.C0_mm && measurement.csv_sha256 === item.sha256,
      'CSV does not match its own shell or thickness');
    const sourceRows = originalRows(signed(item.csv, item.bytes, item.sha256));
    check(sourceRows.length === 125, 'Expected 125 original controls for ' + item.body);
    for (const angle of plan.controls.angles_deg) {
      const points = sourceRows.filter(r => Number(r.degree) === angle);
      check(points.length === 25, 'Expected 25 controls at ' + [item.body, angle]);
      const terminal = measurement.by_angle[String(angle)];
      check(terminal.terminal_connected_to_reference_zero === true &&
        terminal.actual_i24_x_sha256 === points[24].x_sha256, 'Terminal field differs from its own measured endpoint');
      if (terminal.actual_i23_x_sha256) {
        check(terminal.actual_i23_x_sha256 === points[23].x_sha256, 'Preterminal field differs from the measured source');
      }
      for (const [i, r] of points.entries()) {
        check(Number(r.i) === i && Number(r.C_over_C0) === 1 - i / 24, 'Changed prescribed control');
        check(r.previous_field_link === (i === 0 ? 'false' : 'true'), 'Incorrect predecessor flag');
        const ownX = r.x_sha256;
        const sourceDocument = r.point_sha256 ?? r.source_document_sha256;
        const previousX = i ? points[i - 1].x_sha256 : null;
        check(/^[a-f0-9]{64}$/.test(ownX) && /^[a-f0-9]{64}$/.test(sourceDocument), 'Missing field or document identity');
        if ('incoming_x_sha256' in r) {
          check((r.incoming_x_sha256 || null) === previousX, 'Original CSV predecessor differs');
        }
        const route = pickSource(plan, item.body, angle, i);
        rows.push({body: item.body, degree: angle, i, prescribed_C_over_C0: Number(r.C_over_C0),
          C_mm: Number(r.C_mm), x_sha256: ownX, source_document_sha256: sourceDocument,
          preceding_csv_x_sha256: previousX, incoming_x_in_csv: 'incoming_x_sha256' in r,
          artifact_id: route?.artifact ?? null, run_id: route?.run ?? null, case: route?.case ?? null});
      }
      curves.push({body: item.body, h_mm: item.h_mm, degree: angle,
        original_controls: 25, nonterminal_nonhalf_interior: 22, first_x_sha256: points[0].x_sha256,
        midpoint_x_sha256: points[12].x_sha256, terminal_x_sha256: points[24].x_sha256});
    }
  }
  const byArtifact = new Map();
  for (const row of rows) if (row.artifact_id !== null) {
    byArtifact.set(row.artifact_id, (byArtifact.get(row.artifact_id) || 0) + 1);
  }
  const totals = {
    controls: rows.length, analytic_natural_A: rows.filter(r => r.artifact_id === null).length,
    signed_archive_routes: rows.filter(r => r.artifact_id !== null).length, unique_archives: byArtifact.size,
    distinct_archive_bytes: plan.archives.reduce((sum, v) => sum + v.bytes, 0),
    interior_excluding_half: rows.filter(r => r.i > 0 && r.i < 24 && r.i !== 12).length,
    half: rows.filter(r => r.i === 12).length, full: rows.filter(r => r.i === 0).length,
    zero: rows.filter(r => r.i === 24).length,
    csv_parent_x_links_checked: rows.filter(r => r.i && r.incoming_x_in_csv).length,
    csv_parent_flags_with_point_parent_to_open: rows.filter(r => r.i && !r.incoming_x_in_csv).length
  };
  check(totals.controls === 625 && totals.analytic_natural_A === 5 && totals.signed_archive_routes === 620 &&
    totals.unique_archives === 23 && totals.interior_excluding_half === 550, 'Incomplete source coverage');
  return {rows, summary: {source_commit: plan.source_commit, totals, curves,
    archive_use: plan.archives.map(v => ({artifact_id: v.artifact, run_id: v.run, case: v.case,
      controls: byArtifact.get(v.artifact), bytes: v.bytes, sha256: v.sha256, expires_at: v.expires_at})),
    binary_members_extracted_by_this_reader: 0, new_equilibria: 0, new_spatial_certifications: 0}};
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const base = dirname(dirname(fileURLToPath(import.meta.url)));
  const plan = JSON.parse(readFileSync(resolve(base, 'parameters/five_geometries_fixed_amplitude_original_field_routes_4f20805d.json'), 'utf8'));
  const inputs = {};
  for (const item of plan.curves) for (const path of [item.csv, item.summary]) {
    inputs[path] = readFileSync(resolve(base, path), 'utf8');
  }
  const {summary, rows} = inventory(plan, inputs,
    value => createHash('sha256').update(value).digest('hex'), value => Buffer.byteLength(value));
  const [body, degree] = process.argv.slice(2);
  if (body !== undefined) {
    check(plan.curves.some(v => v.body === body) && plan.controls.angles_deg.includes(Number(degree)) &&
      degree !== undefined, 'Use BODY and DEGREE together to print one 25-control route');
  }
  console.log(JSON.stringify(body === undefined ? summary : rows.filter(v => v.body === body && v.degree === Number(degree)), null, 2));
}
