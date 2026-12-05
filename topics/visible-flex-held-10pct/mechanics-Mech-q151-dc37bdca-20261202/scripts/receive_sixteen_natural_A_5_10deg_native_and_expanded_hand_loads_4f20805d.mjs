import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { resolve } from 'node:path';

function checkedText(root, path, expected) {
  const bytes = readFileSync(resolve(root, path));
  const hash = createHash('sha256').update(bytes).digest('hex');
  if (bytes.length !== expected.bytes || hash !== expected.sha256) {
    throw new Error('Source changed: ' + path);
  }
  return bytes.toString('utf8');
}

function csvRows(text) {
  const [header, ...lines] = text.trim().split(/\r?\n/);
  const names = header.split(',');
  return lines.map(line => {
    const cells = line.split(',');
    if (cells.length !== names.length) throw new Error('Unexpected native CSV layout');
    return Object.fromEntries(names.map((name, i) => [name, cells[i]]));
  }).filter(row => !row.group || row.group === 'loaded');
}

function nativeState(entry, rows, index) {
  const key = entry.schema === 'fixed_pair' ? 'source_or_control_index' : 'index';
  const row = rows[index];
  if (rows.length !== 145 || Number(row[key]) !== index ||
      Math.abs(Number(row.theta_deg) - 5 * index) > 1e-8 ||
      (row.direction || row.sweep || row.control) !== 'increasing') {
    throw new Error('Native initial path mismatch for ' + entry.fixture);
  }
  const suffix = entry.schema === 'compliant_pair' ? '_' + entry.fixture.split('-')[2] : '';
  const opening = entry.schema === 'curve' ? 'plus_force_N' : 'plus_outward_center_force_N';
  return {
    opening_N: Number(row[opening + suffix]),
    total_driving_torque_Nm: Number(row['drive_torque_Nm' + suffix]),
    total_potential_J: Number(row['total_potential_J' + suffix])
  };
}

function expandedState(entry, documents, index) {
  let node;
  if (entry.node_paths) {
    node = documents[entry.node_paths[index - 1]];
  } else {
    const source = documents[entry.path];
    const points = entry.case_key ? source.cases[entry.case_key].nodes : source.accepted;
    const selected = points.filter(point => point.index === index);
    if (selected.length !== 1) throw new Error('Expected one expanded initial node in ' + entry.path);
    node = selected[0];
  }
  if (node.index !== index || Math.abs(node.theta_deg - 5 * index) > 1e-8) {
    throw new Error('Expanded control does not match the original angle');
  }
  const quantities = node.actual ?? node.observed ?? node;
  return {
    opening_N: (quantities.finger_N ?? quantities.open_N)[0],
    total_driving_torque_Nm: quantities.drive_torque_Nm ?? quantities.drive_Nm,
    total_potential_J: quantities.total_potential_J
  };
}

export function compare(plan, nativeIndex, tables, documents) {
  const names = ['opening_N', 'total_driving_torque_Nm', 'total_potential_J'];
  const records = [];
  const coverage = {};
  for (const index of [1, 2]) {
    const counts = Object.fromEntries(names.map(name => [name, 0]));
    const allThree = [];
    for (const entry of nativeIndex.cases) {
      const coarse = nativeState(entry, tables[entry.path], index);
      const fine = expandedState(plan.cases[entry.fixture], documents, index);
      const percent = {};
      for (const name of names) {
        if (!Number.isFinite(coarse[name]) || !Number.isFinite(fine[name]) ||
            coarse[name] <= 0 || fine[name] <= 0) {
          throw new Error('Expected a measured positive starting load for ' + entry.fixture + ', ' + name);
        }
        percent[name] = 100 * (coarse[name] - fine[name]) / Math.abs(fine[name]);
        if (Math.abs(percent[name]) <= 2) counts[name] += 1;
      }
      if (names.every(name => Math.abs(percent[name]) <= 2)) allThree.push(entry.fixture);
      records.push({fixture: entry.fixture, angle_deg: 5 * index, native: coarse, expanded: fine,
        native_minus_expanded_percent_of_expanded: percent});
    }
    coverage[5 * index] = {case_count: nativeIndex.cases.length, within_two_percent: counts,
      cases_with_all_three_within_two_percent: allThree};
  }
  if (new Set(nativeIndex.cases.map(entry => entry.fixture)).size !== 16 ||
      nativeIndex.cases.length !== 16 || Object.keys(plan.cases).length !== 16) {
    throw new Error('Expected four grips at each of four wall thicknesses');
  }
  return {comparison: plan.comparison, scope: plan.limits, paired_fields: records.length,
    scalar_comparisons: records.length * names.length, coverage, records};
}

const [taskRoot, parameterFile, outputFile] = process.argv.slice(2);
const plan = JSON.parse(readFileSync(parameterFile, 'utf8'));
const nativeIndex = JSON.parse(checkedText(taskRoot, plan.native_index.path, plan.native_index));
const tables = {};
for (const [path, hash] of Object.entries(nativeIndex.files)) {
  tables[path] = csvRows(checkedText(taskRoot, path, hash));
}
const documents = {};
for (const [path, hash] of Object.entries(plan.expanded_inputs)) {
  documents[path] = JSON.parse(checkedText(taskRoot, path, hash));
}
writeFileSync(outputFile, JSON.stringify(compare(plan, nativeIndex, tables, documents), null, 2) + '\n');
