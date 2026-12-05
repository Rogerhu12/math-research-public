import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { createHash } from 'node:crypto';

function loadCsv(taskRoot, name, expected) {
  const bytes = readFileSync(join(taskRoot, name));
  const digest = createHash('sha256').update(bytes).digest('hex');
  if (bytes.length !== expected.bytes || digest !== expected.sha256) throw Error('Changed table ' + name);
  const [first, ...lines] = bytes.toString('utf8').trim().split(/\r?\n/);
  const columns = first.split(',');
  return lines.map(line => {
    const values = line.split(',');
    if (values.length !== columns.length) throw Error('Changed CSV row in ' + name);
    return Object.fromEntries(columns.map((key, i) => [key, values[i]]));
  }).filter(row => !row.group || row.group === 'loaded');
}

function readState(row, entry, index) {
  const number = key => {
    if (row[key] === '' || !Number.isFinite(Number(row[key]))) throw Error(entry.fixture + ' missing ' + key);
    return Number(row[key]);
  };
  const curve = entry.schema === 'curve';
  const parallel = entry.schema === 'compliant_pair';
  const end = entry.fixture.split('-')[2];
  const physical = key => number(parallel ? key + '_' + end : key);
  const expectedAngle = 5 * (index <= 72 ? index : 144 - index);
  if (index !== number(entry.schema === 'fixed_pair' ? 'source_or_control_index' : 'index') ||
      Math.abs(expectedAngle - number('theta_deg')) > 1.e-8) throw Error('Changed chronological control');
  return {
    index,
    x: curve ? row.x_sha256 : parallel ? null : row.independent_x_sha256,
    membrane: physical('membrane_J'),
    bending: physical('bending_J'),
    potential: physical('total_potential_J'),
    contact: parallel ? null : number('contact_J'),
    opening: [physical(curve ? 'plus_force_N' : 'plus_outward_center_force_N'),
              physical(curve ? 'minus_force_N' : 'minus_outward_center_force_N')],
    travel: curve ? [number('plus_travel_mm'), number('minus_travel_mm')] : parallel ? [null, null] : [0, 0],
    top: physical('upper_drive_torque_Nm'),
    bottom: physical('lower_drive_torque_Nm'),
    torque: physical('drive_torque_Nm'),
    strain: physical('surface_abs'),
  };
}

function compareSweep(states, from, through) {
  const peaks = {};
  for (let i = from; i <= through; i++) {
    const a = states[i], b = states[i + 36];
    const differences = {
      swapped_opening_N: Math.max(Math.abs(a.opening[0] - b.opening[1]), Math.abs(a.opening[1] - b.opening[0])),
      torque_top_Nm: Math.abs(a.top - b.top),
      torque_bottom_Nm: Math.abs(a.bottom - b.bottom),
      torque_total_Nm: Math.abs(a.torque - b.torque),
      Pi_J: Math.abs(a.potential - b.potential),
      surface_abs: Math.abs(a.strain - b.strain),
    };
    for (const [key, difference] of Object.entries(differences)) {
      if (!peaks[key] || difference > peaks[key][0]) peaks[key] = [difference, i, i + 36];
    }
  }
  return peaks;
}

export function summarize(spec, tables) {
  const header = ['fixture', 'initial_angle_deg', 'actual_outgoing_index', 'actual_increasing_control_deg',
    'co_rotating_x36_sha256', 'x36_same_bytes_as_A', 'Um36_J', 'Ub36_J', 'Pi36_J', 'contact36_J',
    'opening36_plus_N', 'opening36_minus_N', 'travel36_plus_mm', 'travel36_minus_mm', 'top36_Nm', 'bottom36_Nm',
    'abs_surface_strain36', 'Pi108_J', 'opening108_plus_N', 'opening108_minus_N'];
  const measures = ['swapped_opening_N', 'torque_top_Nm', 'torque_bottom_Nm', 'torque_total_Nm', 'Pi_J', 'surface_abs'];
  for (const side of ['out37', 'return36']) {
    for (const key of measures) header.push(side + '_max_abs_' + key, side + '_' + key + '_i', side + '_' + key + '_j');
  }
  const lines = [header.join(',')];
  for (const entry of spec.cases) {
    const rows = tables[entry.path];
    if (rows.length !== 145) throw Error('Different node count ' + entry.fixture);
    const states = rows.map((row, i) => readState(row, entry, i));
    const start = states[0], p = states[36], q = states[108];
    if (start.potential !== 0 || start.opening.some(x => x !== 0) ||
        (start.x !== null && start.x !== entry.zero_x)) throw Error('Changed initial field');
    const cells = [entry.fixture, 0, 36, 180, p.x, p.x === null ? null : p.x === entry.zero_x, p.membrane,
      p.bending, p.potential, p.contact, ...p.opening, ...p.travel, p.top, p.bottom, p.strain, q.potential, ...q.opening];
    for (const [first, last] of [[0, 36], [73, 108]]) {
      const peaks = compareSweep(states, first, last);
      for (const key of measures) cells.push(...peaks[key]);
    }
    lines.push(cells.join(','));
  }
  return lines.join('\n') + '\n';
}

const [taskRoot, parameterFile, outputFile] = process.argv.slice(2);
const plan = JSON.parse(readFileSync(parameterFile));
const tables = Object.fromEntries(Object.entries(plan.files).map(([name, expected]) =>
  [name, loadCsv(taskRoot, name, expected)]));
writeFileSync(outputFile, summarize(plan, tables));
