import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

function assertMeasured(condition, message) {
  if (!condition) throw Error(message);
}

function observed(source) {
  const scalars = Object.fromEntries(Object.entries(source).filter(([,v]) =>
    typeof v === 'number' || typeof v === 'boolean'));
  const force = source.current_force_provenance;
  if (!force) return {...scalars, source: source.source};
  return {...scalars, source: {
    member: force.member, sha256: force.sha256, gradient_sha256: force.gradient_sha256,
    contract: force.coverage.contract, blocks: force.coverage.blocks, restored: force.coverage.restored
  }};
}

function spatialSamples(row) {
  assertMeasured(row.stationary, 'Unaccepted intermediate field');
  const values = {};
  for (const tag of ['G3','G5']) {
    const old = row.original_2985_to_3009[tag];
    const fine = row.actual_3009_to_actual_3045[tag];
    values[tag] = Object.fromEntries(Object.keys(old).map(k => {
      assertMeasured(old[k].second === fine[k].first, 'Different shared intermediate value');
      return [k, [old[k].first, old[k].second, fine[k].second]];
    }));
  }
  return values;
}

export function collect(plan, read) {
  const free = [], fixed = [], spaces = [];
  for (const item of plan.inputs) {
    const data = read(item.source);
    const at = {body:item.body, index:item.index, degree:item.degree};
    if (item.kind === 'free') {
      assertMeasured(data.body === item.body && data.degree === item.degree &&
        data.achieved_source_stationarity && data.qualified_adjacent_responses,
        'Different torque maximum or unresolved field');
      const rules = {};
      for (const tag of ['G3','G5']) {
        const current = data[tag], cmp = data.old_to_new[tag];
        assertMeasured(current.qualified, 'Unqualified force source');
        rules[tag] = {observed: observed(current),
          adjacent_values: Object.fromEntries(Object.entries(cmp).map(([k,c]) => {
            assertMeasured(current[k] === c.current, 'Changed measured peak');
            return [k,[c.previous,c.current]];
          }))};
      }
      free.push({...at, h_mm:data.h_mm, scale:data.scale, field:data.field, contract:data.contract,
        field_witness:data.field_witness, previous_control:data.actual_original_predecessor, by_rule:rules});
      continue;
    }
    if (item.kind === 'H010_summary' || item.kind === 'D150_summary') {
      for (const [key, row] of Object.entries(data)) {
        spaces.push({body:item.body, index:item.index ?? Number(key), degree:item.degree ?? Number(key),
          target_C_mm:row.target_C_mm, field:row.actual_field, by_rule:spatialSamples(row)});
      }
      continue;
    }
    const three = item.kind === 'three_levels';
    assertMeasured(data.degree === item.degree && (three ? data.stationary : data.source_stationarity),
      'Different fixed-angle field');
    const rules = {};
    for (const tag of ['G3','G5']) {
      assertMeasured(data.measured_sources[tag].qualified, 'Unqualified fixed-control force');
      rules[tag] = observed(data.measured_sources[tag]);
    }
    fixed.push({...at, target_C_mm:data.target_C_mm, field:data.current ?? data.actual_field,
      contract:data.contract ?? data.identity?.contract, by_rule:rules});
    if (three) spaces.push({...at, target_C_mm:data.target_C_mm,
      field:data.current, by_rule:spatialSamples(data)});
  }
  return {scope:'Stationary fixed-amplitude controls and torque maxima on their measured phase histories',
    units:{energy:'J', force:'N', torque:'N*m', displacement:'mm', quadrature_strain:'fraction'},
    fixed_space_columns:[2985,3009,3045], free_adjacent_columns:['previous','current'],
    accepted_scientific_receipts:plan.formals, original_source_plan:plan.path,
    free_torque_peaks:free, fixed_amplitude_fields:fixed, fixed_space_comparisons:spaces};
}

if (process.argv[1] && pathToFileURL(resolve(process.argv[1])).href === import.meta.url) {
  const plan = JSON.parse(readFileSync('parameters/closed_fixed_amplitude_and_free_phase_peak_measurements_by_source_rule_4f20805d.json','utf8'));
  const read = entry => {
    const bytes = execFileSync('git',['show', entry.ref + ':./' + entry.path],{maxBuffer:100000});
    if(bytes.length !== entry.bytes || createHash('sha256').update(bytes).digest('hex') !== entry.sha256)
      throw Error('Different original signed material field ' + entry.path);
    return JSON.parse(bytes);
  };
  writeFileSync('results/source_receipts/closed_fixed_amplitude_and_free_phase_peak_measurements_by_source_rule_4f20805d.json', JSON.stringify(collect(plan, read)) + '\n');
}
