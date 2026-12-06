export function receive(plan, read) {
  function require(ok, message) { if (!ok) throw Error(message); }
  function same(a,b) { return JSON.stringify(a) === JSON.stringify(b); }
  function measured(first, second, original) {
    const abs = Math.abs(first-second), relative = second === 0 ? null : abs / Math.abs(second);
    require(Number.isFinite(first) && Number.isFinite(second) &&
      original.first === first && original.second === second && original.abs_difference === abs &&
      original.relative_to_second === relative && original.zero_denominator === (relative === null) &&
      original.passes_2pct === (relative === null ? null : relative <= 0.02), 'Two-level comparison');
    return original;
  }
  const d = Object.fromEntries(Object.entries(plan.sources).map(([k,s])=>[k,read(s)]));
  const {manifest, identity, registered, fine_receipt:prior, physicalIdentity:physical, summary} = d;
  const args = manifest.job.args;
  require(Number(manifest.run_id) === plan.archive.run_id && manifest.source_sha === plan.archive.source_commit &&
    manifest.solver_step === 'success' && manifest.source_recovery === 'success' &&
    args[args.indexOf('--plan-sha')+1] === plan.sources.registered.sha256 &&
    registered.operators['scripts/'+manifest.job.script] === manifest.script_sha256 &&
    identity.request === plan.sources.registered.sha256, 'Original run and material operators');
  for (const s of Object.values(plan.sources)) if (s.member) {
    const file = manifest.outputs[s.member];
    require(file && file.bytes === s.bytes && file.sha256 === s.sha256, 'Original manifest '+s.member);
  }
  require(identity.body === plan.body && prior.body === plan.body && identity.h_mm === plan.h_mm &&
    prior.h_mm === plan.h_mm && identity.scale === plan.manufacturing_scale &&
    prior.manufacturing_scale === identity.scale && identity.fixed_C_S === 3001 &&
    same(identity.dimensions,[2985,3009,3045]) && same(registered.controls,plan.degrees) &&
    same(Object.keys(summary),plan.degrees.map(String)) && same(Object.keys(identity.controls),Object.keys(summary)) &&
    registered.physical_identity[1] === plan.sources.physicalIdentity.sha256 &&
    physical.reference.original.old_matrix_sha256 === identity.natural_H0 &&
    prior.original_archives.some(a=>a.id === registered.archive.archive_id &&
      a.sha256 === registered.archive.archive_sha256 && a.bytes === registered.archive.archive_bytes),
    'D150 original body, natural matrix and fixed-amplitude frame');
  const primary = ['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
  const metrics = [...primary,'C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm','maximum_surface_abs'];
  const counts = {};
  function count(axis, key, value) {
    const c = counts[axis] ??= {primary:{pass:0,total:0,maximum_relative:0}, all:{pass:0,total:0,zero_reference:0}};
    c.all.total++;
    if (value.passes_2pct === true) c.all.pass++;
    if (value.zero_denominator) c.all.zero_reference++;
    if (primary.includes(key)) {
      c.primary.total++;
      if (value.passes_2pct === true) c.primary.pass++;
      c.primary.maximum_relative = Math.max(c.primary.maximum_relative,value.relative_to_second);
    }
  }
  const controls = [];
  for (const degree of plan.degrees) {
    const row = summary[degree], id = identity.controls[degree], mid = d['mid'+degree], fine = d['fine'+degree];
    const start = d['start'+degree], old = prior.rows.find(r=>r.degree===degree && r.index===0);
    const prefix = 'fields/a'+degree+'_i00/', file = manifest.outputs[prefix+mid.actual_field.member];
    require(old && row.stationary && row.stop === null && row.degree === degree && mid.degree === degree &&
      fine.degree === degree && mid.h_mm === plan.h_mm && fine.h_mm === plan.h_mm &&
      row.target_C_mm === mid.target_C_mm && row.target_C_mm === fine.target_C_mm &&
      row.target_C_mm === old.target_C_mm && start.contract === row.contract && mid.contract === row.contract &&
      same(row.actual_field,mid.actual_field) && same(row.current,mid.actual_field) &&
      same(old.new_field,fine.actual_field) && fine.actual_field.x_sha256 === id.fine &&
      registered.fine_responses[degree][1] === plan.sources['fine'+degree].sha256 &&
      fine.original_2985_parent.x_sha256 === id.original_x && old.old_field.x_sha256 === id.original_x &&
      file.sha256 === mid.actual_field.sha256 && file.npy_raw_payload_sha256['x.npy'] === mid.actual_field.x_sha256 &&
      file.npy_raw_payload_sha256['g.npy'] === mid.actual_field.g_sha256 &&
      mid.full_3001_source_stationarity && fine.full_3037_source_stationarity &&
      mid.physical_coefficients === 3009 && mid.measured_fixed_directions === 3001 &&
      fine.physical_coefficients === 3045 && fine.measured_fixed_directions === 3037, 'Two stationary endpoints '+degree);
    const source = {}, levels = {}, forces = {};
    for (const key of metrics) {
      source[key] = measured(mid.measured_sources.G3[key],mid.measured_sources.G5[key],row.G3_to_G5[key]);
      require(same(source[key],mid.between_two_integrations[key]),'Intermediate same-field responses');
      count('G3_G5_at_3009',key,source[key]);
    }
    for (const [tag,blocks] of [['G3',328],['G5',556]]) {
      const vm = mid.measured_sources[tag], vf = fine.measured_sources[tag];
      const fm = vm.current_force_provenance, ff = vf.current_force_provenance, expected = old.source_fields[tag];
      const member = manifest.outputs[prefix+fm.member], embedded = start.source[tag];
      require(vm.qualified && vm.projected_inf <= 2e-5 && vf.qualified && vf.projected_inf <= 2e-5 &&
        fm.member.includes(mid.actual_field.x_sha256) && fm.sha256 === member.sha256 &&
        member.npy_raw_payload_sha256['gradient.npy'] === fm.gradient_sha256 &&
        fm.coverage.blocks === blocks && ff.coverage.blocks === blocks && ff.member === expected.member &&
        ff.sha256 === expected.member_sha256 && ff.gradient_sha256 === expected.gradient_sha256 &&
        embedded.original.original_field === id.original_x && embedded.embedded_3009_x === id.embedded &&
        embedded.retained_gradient_sha256 === id.source[tag] && embedded.original.completed_blocks === blocks &&
        embedded.original.original_source_document.sha256 === old.old_point_document.sha256,
        'Original parent and actual material forces '+tag);
      forces[tag] = {intermediate:{member:fm.member,sha256:fm.sha256,gradient_sha256:fm.gradient_sha256,
        blocks,projected_inf:vm.projected_inf,projected_l2:vm.projected_l2}, fine:expected};
      const coarse_to_middle = {}, middle_to_fine = {};
      for (const key of metrics) {
        const baseline = embedded.original.measured_same_field_energies_J[key] ?? fine.original_2985_to_3045[tag][key].first;
        if (primary.includes(key)) require(baseline === start.observed[tag][key], 'Embedded source '+key);
        coarse_to_middle[key] = measured(baseline,vm[key],row.original_2985_to_3009[tag][key]);
        require(same(coarse_to_middle[key],mid.held_and_midpoint_comparison[tag][key]),'Original-to-intermediate response');
        middle_to_fine[key] = measured(vm[key],vf[key],row.actual_3009_to_actual_3045[tag][key]);
        count(tag+'_2985_to_3009',key,coarse_to_middle[key]);
        count(tag+'_3009_to_3045',key,middle_to_fine[key]);
      }
      levels[tag] = {coarse_to_middle,middle_to_fine};
    }
    controls.push({degree,index:0,target_C_mm:mid.target_C_mm,old_field:id.original_x,
      intermediate_field:mid.actual_field,fine_field:fine.actual_field,forces,source,levels});
  }
  return {body:identity.body,h_mm:identity.h_mm,manufacturing_scale:identity.scale,
    physical_dimensions:identity.dimensions,natural_H0:identity.natural_H0,fixed_C_S_directions:[3001,3037],
    primary,counts,controls,intermediate_archive:plan.archive,fine_archive:registered.archive,
    formal_fine_source:plan.sources.fine_receipt,original_sources:plan.sources,new_equilibria:0,new_source_integrations:0};
}

import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,process.argv[2]||'parameters/D150_full_amplitude_at_30_and_60_degrees_in_three_measured_material_spaces_4f20805d.json'),'utf8'));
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
