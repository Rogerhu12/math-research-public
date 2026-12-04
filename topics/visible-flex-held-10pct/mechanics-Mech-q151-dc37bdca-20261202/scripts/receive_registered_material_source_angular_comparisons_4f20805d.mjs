#!/usr/bin/env node
import {readFileSync, writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';

function receive(p, docs) {
  const {request, summary, source, exceptions} = docs;
  if (source.request_sha256 !== p.files.request.sha256 || source.contract !== summary.contract ||
      JSON.stringify(source.parent) !== JSON.stringify(request.parent) ||
      JSON.stringify(source.even_rule.axes) !== JSON.stringify(source.odd_rule.axes) ||
      source.original_even_source_blocks_reintegrated !== 0 || !source.first_variation_at_same_field ||
      source.odd_rule.uniform_256_subset !== 'odd' || summary.new_equilibria !== 0 ||
      summary.new_deformed_hessians !== 0 || exceptions.points !== summary.points ||
      exceptions.original_measurement_rows_sha256 !== summary.fields_csv_sha256 ||
      summary.passing_combined_stationarity + exceptions.unresolved_stationarity.length !== summary.points ||
      summary.points !== request.expected_measured_fields || exceptions.earlier_even_integrations !== 0)
    throw Error('Different physical measurement or producer inventory');
  const measures = {};
  for (const [name, value] of Object.entries(summary.numerical_comparisons)) {
    const fail = exceptions.observables[name];
    if (value.fine_nonzero !== value.passed_2pct + fail.over_2pct.length ||
        value.fine_nonzero + fail.zero_denominator_absolute.length !== summary.points ||
        JSON.stringify(value.zero_denominator_absolute_differences) !== JSON.stringify(fail.zero_denominator_absolute) ||
        fail.over_2pct.some(([label, gap]) => !label || !(gap > .02)) ||
        (fail.over_2pct.length && Math.max(...fail.over_2pct.map(x=>x[1])) !== value.maximum_relative_to_abs_256))
      throw Error('Inconsistent material-angle comparison '+name);
    measures[name] = {passing_2pct: value.passed_2pct, max_relative_to_256: value.maximum_relative_to_abs_256,
      unresolved: fail.over_2pct, zero_denominator_absolute: fail.zero_denominator_absolute};
  }
  return {run_id:p.run_id, job_id:p.job_id, producer:p.producer, artifact:p.artifact, inputs:p.files,
    original_manifest_bytes_and_git_blob:p.original_manifest_git, fields_table_bytes_and_git_blob:p.source_table_git,
    fields_table_sha256:summary.fields_csv_sha256, true_fixed_amplitude_fields:summary.points,
    combined_source_stationary:summary.passing_combined_stationarity, original_even_reintegrations:0,
    seed_histories: source.parent, unresolved_stationarity:exceptions.unresolved_stationarity, measurements:measures,
    new_equilibria:0, new_deformed_hessians:0,
    scope:'Same physical x in the original 48-ring H150 L2/M5/F15 space, G5 source meridians, 128 to 256 material azimuths.'};
}

const [project, planPath, output] = process.argv.slice(2);
if (!output) throw Error('Usage: node receiver.mjs PROJECT PLAN OUTPUT');
const p = JSON.parse(readFileSync(planPath));
const docs = {};
for (const [key,spec] of Object.entries(p.files)) {
  const data=readFileSync(resolve(project,spec.path));
  if (data.length !== spec.bytes || createHash('sha256').update(data).digest('hex') !== spec.sha256)
    throw Error('Changed source '+spec.path);
  docs[key]=JSON.parse(data);
}
writeFileSync(output,JSON.stringify(receive(p,docs),null,2)+'\n');
