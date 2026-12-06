export function receive(plan, read) {
  function require(ok, message) {
    if (!ok) throw Error(message);
  }
  function same(a, b) { return JSON.stringify(a) === JSON.stringify(b); }
  const {manifest, summary, response, progress, identity, selected, curve, connection} =
    Object.fromEntries(Object.entries(plan.sources).map(([key, source]) => [key, read(source)]));
  const args = manifest.job.args;
  require(Number(manifest.run_id) === plan.run_id && manifest.source_sha === plan.source_commit &&
    manifest.solver_step === 'success' && manifest.source_recovery === 'success' &&
    manifest.job.script === plan.script && manifest.script_sha256 === plan.script_sha256 &&
    args[args.indexOf('--plan') + 1] === plan.sources.selected.path &&
    args[args.indexOf('--plan-sha') + 1] === plan.sources.selected.sha256, 'Original run and material plan');
  for (const s of Object.values(plan.sources)) {
    if (s.member) {
      const entry = manifest.outputs[s.member];
      require(entry && entry.bytes === s.bytes && entry.sha256 === s.sha256, 'Manifest member '+s.member);
    }
  }
  for (const doc of [selected, curve, summary]) {
    require(doc.body === plan.body && doc.h_mm === plan.h_mm && doc.degree === plan.degree, 'Control owner');
  }
  require(selected.original_curve_plan.sha256 === plan.sources.curve.sha256 &&
    same(selected.selected_controls,[0,24]) && same(summary.selection.selected_original_controls,[0,24]) &&
    same(summary.pending,[0]) && summary.contract === identity.contract, 'Selected controls and material identity');
  const row = summary.results['24'], half = summary.results['12'];
  require(row.stationary && !row.reused && row.iterations === response.correction_iterations &&
    row.file.sha256 === plan.sources.response.sha256 && row.x === response.actual_field.x_sha256 &&
    same(row.spaces,[2985,3045]) && response.measured_fixed_directions === 3037 &&
    response.physical_coefficients === 3045 && response.target_C_mm === 0 &&
    response.source_stationarity && response.full_3037_source_stationarity &&
    half.reused && half.x === curve.midpoint_3045_x && !identity.existing_midpoint_recomputed,
    'Qualified fixed-C/S endpoint and reused midpoint');
  const parent = response.original_2985_parent;
  require(connection.dual_source_stationarity && connection.degree === plan.degree &&
    parent.original_document.sha256 === plan.sources.connection.sha256 &&
    parent.x_sha256 === connection.actual_corrected_state.x_sha256 &&
    parent.state_member_sha256 === connection.actual_corrected_state.npz_sha256 &&
    parent.preceding_csv_x_sha256 === connection.original_i23.x_sha256, 'Original endpoint connection');

  function field(index, saved) {
    const member = 'fields/'+index+'/'+saved.member, file = manifest.outputs[member];
    require(file && file.sha256 === saved.sha256 && file.npy_raw_payload_sha256['x.npy'] === saved.x_sha256 &&
      file.npy_raw_payload_sha256['g.npy'] === saved.g_sha256, 'Saved field and material gradient '+member);
    return {member, ...saved, bytes:file.bytes};
  }
  const stationary = field('i24',response.actual_field), current = field('i00',progress.field);
  require(progress.source === 'G3' && current.iteration === progress.history.length &&
    summary.stopped['0'] && !summary.results['0'], 'Unfinished full-amplitude field');
  const sources = {};
  for (const [tag, blocks] of [['G3',328],['G5',556]]) {
    const value = response.measured_sources[tag], force = value.current_force_provenance;
    const member = 'fields/i24/'+force.member, entry = manifest.outputs[member];
    require(value.qualified && value.stationarity_pass && value.projected_inf <= 2e-5 &&
      entry && entry.sha256 === force.sha256 && entry.npy_raw_payload_sha256['gradient.npy'] === force.gradient_sha256 &&
      force.coverage.blocks === blocks && force.member.includes(row.x), 'Actual source '+tag);
    const {current_force_provenance, ...measurement} = value;
    sources[tag] = {measurement, member, bytes:entry.bytes, sha256:entry.sha256, gradient_sha256:force.gradient_sha256,
      source_contract:force.coverage.contract, blocks};
  }
  const comparisons = {};
  function compare(q, short) {
    const abs = Math.abs(q.first - q.second);
    const rel = q.second === 0 ? null : abs / Math.abs(q.second);
    require(abs === q.abs_difference && rel === q.relative_to_second &&
      q.zero_denominator === (rel===null) && q.passes_2pct === (rel===null ? null : rel<=0.02) &&
      same(short,[abs,rel,q.passes_2pct,q.zero_denominator]),'Response comparison');
    return q;
  }
  for (const key of Object.keys(row.quadrature)) {
    const source = response.between_two_integrations[key], spatial = response.original_2985_to_3045.G5[key];
    require(source.first === sources.G3.measurement[key] && source.second === sources.G5.measurement[key] &&
      spatial.second === row.G5[key] && spatial.second === source.second, 'Measured fine response '+key);
    comparisons[key] = {source:compare(source,row.quadrature[key]), spatial_G5:compare(spatial,row.spatial_G5[key])};
  }
  const main = ['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
  const main_axes = {};
  for (const axis of ['source','spatial_G5']) {
    const readings = main.map(k=>comparisons[k][axis]);
    main_axes[axis] = {assessed:main.length,passed:readings.filter(v=>v.passes_2pct===true).length,
      maximum_relative:Math.max(...readings.map(v=>v.relative_to_second))};
  }
  return {body:plan.body,h_mm:plan.h_mm,degree:plan.degree,selected_controls:[0,24],newly_assessed_control:24,
    x_sha256:row.x,corrections:row.iterations,physical_dimensions:row.spaces,allowed_fine_directions:3037,
    stationary_field:stationary,original_endpoint:connection.actual_corrected_state,original_predecessor:connection.original_i23,
    signed_sources:sources,main_observables:main,main_axes,comparisons,midpoint_previously_accepted:half.file,
    full_amplitude:{qualified:false,source:progress.source,current,last_search:progress.history.at(-1)},
    new_equilibria:0,new_source_integrations:0,original_archive:plan.archive,original_sources:plan.sources};
}

import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,process.argv[2]||'parameters/H020_fixed45_measured_zero_endpoint_and_full_amplitude_source_state_4f20805d.json'),'utf8'));
  const read=s=>{
    if(!/^[0-9a-f]{40}$/.test(s.ref)||s.path.startsWith('/')||s.path.split('/').includes('..'))throw Error('Invalid source');
    let raw;const local=path.join(root,s.path);
    if(fs.existsSync(local)){const b=fs.readFileSync(local);if(b.length===s.bytes&&createHash('sha256').update(b).digest('hex')===s.sha256)raw=b;}
    if(!raw)raw=execFileSync('git',['show',s.ref+':./'+s.path],{cwd:root,maxBuffer:100000});
    if(raw.length!==s.bytes||createHash('sha256').update(raw).digest('hex')!==s.sha256)throw Error('Changed original source '+s.path);
    return JSON.parse(raw);
  };
  process.stdout.write(JSON.stringify(receive(plan,read),null,2)+'\n');
}
