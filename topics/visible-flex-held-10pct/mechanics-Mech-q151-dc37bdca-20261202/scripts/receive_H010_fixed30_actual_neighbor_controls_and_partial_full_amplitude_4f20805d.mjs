export function receive(plan, raw, hash) {
  const check = (ok, text) => { if (!ok) throw Error(text); };
  const data = {};
  for (const [key, spec] of Object.entries(plan.sources)) {
    const text = raw[key];
    check(typeof text === 'string' && unescape(encodeURIComponent(text)).length === spec.bytes && hash(text) === spec.sha256,
          'Different original bytes: ' + key);
    data[key] = JSON.parse(text);
  }
  const {manifest, summary, identity} = data;
  check(+manifest.run_id === plan.run_id && manifest.source_sha === plan.source_commit &&
        manifest.script_sha256 === plan.script_sha256 && manifest.job.args.includes(plan.parameter_sha256) &&
        manifest.solver_step === 'success', 'Different original numerical producer');
  check(summary.contract === identity.contract && identity.inputs.plan === plan.parameter_sha256 &&
        summary.body === plan.body && summary.h_mm === plan.h_mm && summary.degree === plan.degree &&
        identity.inputs.fine_coefficients === 3045 && identity.inputs.fine_fixed_directions === 3037,
        'Different shell or fixed-amplitude material space');
  for (const key of ['summary', 'identity', ...plan.controls.map(i => 'i' + i)]) {
    const spec = plan.sources[key], item = manifest.outputs[spec.member];
    check(item && item.bytes === spec.bytes && item.sha256 === spec.sha256, 'Different original numerical member: ' + key);
  }
  check(plan.body === 'H010' && plan.h_mm === .1 && plan.degree === 30 &&
        JSON.stringify(plan.controls) === '[11,13]' && summary.original_control_count === 25 &&
        JSON.stringify(summary.new_controls) === JSON.stringify(plan.original_new_controls) &&
        JSON.stringify(summary.pending) === JSON.stringify(plan.pending_controls) &&
        JSON.stringify(Object.keys(summary.results).sort()) === '["11","12","13"]' &&
        !summary.accepted_midpoint_recomputed && summary.results['12'].reused &&
        summary.results['12'].file.sha256 === identity.existing_midpoint.sha256,
        'Different actual completed controls, pending controls or accepted midpoint');
  const progress = data.pending_i0, stop = data.stop, pendingField = progress.field;
  const pendingMember = manifest.outputs['fields/i00/'+pendingField.member];
  const pendingSource = manifest.outputs['fields/i00/sources/G3-128-'+pendingField.x_sha256+'.npz'];
  for(const key of ['pending_i0','stop']) {
    const expected=plan.sources[key], entry=manifest.outputs[expected.member];
    check(entry && entry.bytes===expected.bytes && entry.sha256===expected.sha256, 'Different actual partial source');
  }
  check(progress.source==='G3' && pendingField.iteration===19 && progress.history.length===19 &&
        pendingMember && pendingMember.sha256===pendingField.sha256 &&
        pendingMember.npy_raw_payload_sha256['x.npy']===pendingField.x_sha256 &&
        pendingMember.npy_raw_payload_sha256['g.npy']===pendingField.g_sha256 &&
        pendingSource && pendingSource.npy_raw_payload_sha256['gradient.npy']===pendingField.g_sha256 &&
        stop.kind==='TimeoutError' && stop.plan_sha256===plan.parameter_sha256 &&
        stop.reason==='Kept the current accepted source field before an incomplete Hessian action',
        'Different real full-amplitude source iterate or stopping point');
  const engineering = ['total_J', 'membrane_J', 'bending_J', 'C_reaction_N',
    'quadrature_mid_abs', 'quadrature_exterior_abs', 'quadrature_interior_abs', 'maximum_surface_abs'];
  function comparison(a, b) {
    const difference = Math.abs(a-b), relative = b === 0 ? null : difference/Math.abs(b);
    return {coarse:a, fine:b, absolute_difference:difference, relative_to_fine:relative,
            passes_2pct:relative === null ? null : relative <= .02};
  }
  const rows = plan.controls.map(i => {
    const point = data['i'+i], accepted = summary.results[i], field = point.actual_field;
    check(point.source_stationarity && point.full_3037_source_stationarity &&
          point.degree === plan.degree && point.h_mm === plan.h_mm &&
          point.physical_coefficients === 3045 && point.measured_fixed_directions === 3037 &&
          JSON.stringify(point.displacement_spaces) === '[2985,3045]' &&
          field.x_sha256 === accepted.x && point.correction_iterations === accepted.iterations &&
          identity.inputs.original_fields[i] === point.original_2985_parent.x_sha256,
          'Different actual accepted state at control ' + i);
    const prefix = 'fields/i' + i + '/', archived = manifest.outputs[prefix+field.member];
    check(archived && archived.sha256 === field.sha256 && archived.npy_raw_payload_sha256['x.npy'] === field.x_sha256,
          'Different actual field archive at control ' + i);
    const stationarity = {};
    for (const [tag, expectedBlocks] of [['G3',328],['G5',556]]) {
      const source = point.measured_sources[tag], proof = source.current_force_provenance;
      const item = manifest.outputs[prefix+proof.member];
      check(source.stationarity_pass && source.projected_inf <= 2e-5 &&
            proof.coverage.blocks === expectedBlocks && item && item.sha256 === proof.sha256 &&
            item.npy_raw_payload_sha256['gradient.npy'] === proof.gradient_sha256,
            'Different or incomplete source at control ' + i + '/' + tag);
      stationarity[tag] = {projected_inf:source.projected_inf, blocks:expectedBlocks,
                          gradient_sha256:proof.gradient_sha256, member_sha256:proof.sha256};
    }
    const observed = {}, spatial = {}, integration = {};
    for (const key of engineering) {
      const value = point.measured_sources.G5[key], old = point.original_2985_to_3045.G5[key];
      check(value === accepted.G5[key] && value === old.second, 'Different received value ' + i + '/' + key);
      observed[key] = value;
      spatial[key] = comparison(old.first,value);
      integration[key] = comparison(point.measured_sources.G3[key],value);
      check(spatial[key].passes_2pct === old.passes_2pct &&
            integration[key].passes_2pct === point.between_two_integrations[key].passes_2pct,
            'Different original relative-error calculation ' + i + '/' + key);
    }
    return {index:i,target_C_mm:point.target_C_mm,actual_C_mm:point.measured_sources.G5.C_mm,
      field_sha256:field.x_sha256,field_member_sha256:field.sha256,iterations:point.correction_iterations,
      original_parent:point.original_2985_parent,observed,stationarity,spatial,integration,
      near_zero_control_and_phase_readings:Object.fromEntries(['C_mm','S_mm','S_constraint_reaction_N','torque_Nm'].map(key =>
        [key,point.original_2985_to_3045.G5[key]]))};
  });
  const count = axis => rows.reduce((n,row)=>n+Object.values(row[axis]).filter(v=>v.passes_2pct===true).length,0);
  return {schema:'q151.actual.partial.fixed.amplitude.material.response.v1',
    body:plan.body,h_mm:plan.h_mm,degree:plan.degree,run_id:plan.run_id,source_commit:plan.source_commit,
    official_archive:plan.official_archive,controls:plan.controls,original_controls:summary.original_control_count,
    reused_accepted_controls:[12],new_physical_calculations_in_this_receiver:0,
    material_spaces:[2985,3045],allowed_fine_fixed_directions:3037,
    engineering_columns:engineering,spatial_passes:count('spatial'),source_passes:count('integration'),
    comparison_count:rows.length*engineering.length,rows,
    remaining_original_controls:summary.pending,
    partial_full_amplitude_source:{index:0,source:progress.source,field:pendingField,full_dual_source_stationarity_received:false,stop:stop.reason},
    reused_midpoint:summary.results['12'].file,
    refined_full_curve_established:false,near_zero_scope:'Original absolute and relative readings are preserved. Near-zero C, S and phase reactions are not converted to new relative-convergence passes.',
    sources:plan.sources};
}

export function toCSV(result) {
  const keys=['total_J','membrane_J','bending_J','C_reaction_N','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  const head=['index','target_C_mm','actual_C_mm',...keys,'largest_spatial_relative_difference','largest_source_relative_difference','x_sha256'];
  const rows=result.rows.map(row=>[row.index,row.target_C_mm,row.actual_C_mm,...keys.map(k=>row.observed[k]),
    Math.max(...Object.values(row.spatial).map(v=>v.relative_to_fine)),
    Math.max(...Object.values(row.integration).map(v=>v.relative_to_fine)),row.field_sha256]);
  return [head,...rows].map(row=>row.join(',')).join('\n')+'\n';
}

import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
  const planPath = process.argv.slice(2).find(a=>!a.startsWith('--')) || 'parameters/H010_fixed30_actual_neighbor_controls_and_partial_full_amplitude_4f20805d.json';
  const plan = JSON.parse(readFileSync(resolve(root,planPath),'utf8'));
  const hash = text => createHash('sha256').update(text).digest('hex'), raw = {};
  for (const [key,spec] of Object.entries(plan.sources)) {
    let text;
    try { text = readFileSync(resolve(root,spec.path),'utf8'); } catch(e) { if(e.code !== 'ENOENT') throw e; }
    if (typeof text !== 'string' || unescape(encodeURIComponent(text)).length !== spec.bytes || hash(text) !== spec.sha256)
      text = execFileSync('git',['show',spec.ref+':./'+spec.path],{cwd:root,encoding:'utf8',maxBuffer:100000});
    raw[key] = text;
  }
  const result = receive(plan,raw,hash);
  process.stdout.write(process.argv.includes('--csv') ? toCSV(result) : JSON.stringify(result,null,2)+'\n');
}
