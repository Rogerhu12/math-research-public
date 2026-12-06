export function receive(plan, read) {
  function require(value, message) { if (!value) throw Error(message); }
  function same(a,b) { return JSON.stringify(a) === JSON.stringify(b); }
  const {original,manifest,reader_registration:reg,curve,connection} =
    Object.fromEntries(Object.entries(plan.sources).map(([key,s])=>[key,read(s)]));
  const [reader,archive]=plan.archives, source=plan.sources.original;
  const entry=manifest.outputs[source.path.split('/').at(-1)];
  require(entry.bytes===source.bytes && entry.sha256===source.sha256 && manifest.solver_step==='success' &&
    manifest.source_recovery==='success' && manifest.script_sha256===reg.reader_source.sha256 &&
    manifest.job.args.at(-1)===plan.sources.reader_registration.sha256 &&
    Number(manifest.run_id)===reader.run_id && manifest.source_sha===reader.source_commit,'Reader identity');
  require(same(reg.archive,original.archive) && archive.id===reg.archive.archive_id &&
    archive.name===reg.archive.archive_name && archive.bytes===reg.archive.archive_bytes &&
    archive.sha256===reg.archive.archive_sha256 && archive.source_commit===reg.archive.source_commit &&
    archive.run_id===reg.archive.run_id,'Original numerical ZIP');
  require(curve.body==='H020' && curve.degree===60 && curve.h_mm===0.2 &&
    original.curve_plan.sha256===plan.sources.curve.sha256 && same(original.selected_controls,[0,24]) &&
    same(original.recovered_stationary_controls,[24]) && same(original.remaining_controls,[0]) &&
    original.new_source_integrations===0 && original.new_equilibria===0,'Selected controls or model');
  const p=original.controls['24'], r=p.response, full=original.controls['0'];
  require(connection.degree===curve.degree && connection.dual_source_stationarity &&
    p.actual_original_source.sha256===plan.sources.connection.sha256 &&
    connection.actual_corrected_state.x_sha256===p.original_x &&
    connection.original_i23.x_sha256===p.original_predecessor_x && p.qualified &&
    r.stationary && !r.reused && r.C_mm===0 && r.iterations===p.current.iteration && r.x===p.current.x &&
    r.file.path===p.original_response.member && r.file.sha256===p.original_response.sha256 &&
    same(r.spaces,[2985,3045]),'Zero control and predecessor');
  for (const [rule,blocks] of [['G3',328],['G5',556]]) {
    const old=original.sources[rule], now=p.sources[rule];
    require(old.completed===blocks && old.total===blocks && old.fields['24'].original_x===p.original_x &&
      old.fields['24'].original_source_document.sha256===plan.sources.connection.sha256 &&
      now.completed_blocks===blocks && now.x===r.x && now.source_member.endsWith(now.x+'.npz') &&
      /^[a-f0-9]{64}$/.test(now.g) && now.qualified && now.projected_inf<=2e-5,'Fixed source: '+rule);
  }
  require(full.qualified===false && !full.original_response && full.current.source==='G3' &&
    Number.isInteger(full.current.iteration) && full.current.member.member.endsWith(full.current.x+'.npz'),
    'Unresolved full-amplitude state');
  const main=['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
  const comparisons={};
  for (const q of Object.keys(r.G5)) {
    const fine=r.G5[q], coarse=connection.source_G5[q], sp=r.spatial_G5[q], qu=r.quadrature[q];
    require(Number.isFinite(fine) && Number.isFinite(coarse) && sp[0]===Math.abs(fine-coarse),
      'Coarse original versus measured new state: '+q);
    for (const axis of [sp,qu]) {
      if (fine===0) {
        require(axis[0]===0 && axis[1]===null && axis[2]===null && axis[3]===true,'Zero reference '+q);
      } else {
        const ratio=axis[0]/Math.abs(fine);
        require(Math.abs(ratio-axis[1])<=1e-14 && axis[2]===(ratio<=0.02) && !axis[3],'Relative error '+q);
      }
    }
    comparisons[q]={G5_2985:coarse,G5_3045:fine,spatial_G5:sp,G3_G5:qu};
  }
  function count(axis) {
    return {passed:main.filter(q=>comparisons[q][axis][2]).length,assessed:main.length,
      maximum_relative_difference:Math.max(...main.map(q=>comparisons[q][axis][1]))};
  }
  return {session:plan.session,body:curve.body,h_mm:curve.h_mm,angle_deg:curve.degree,
    selected_controls:original.selected_controls,accepted_index:24,original_parent_x:p.original_predecessor_x,
    original_x:p.original_x,actual_corrected_x:r.x,correction_steps:r.iterations,
    physical_dimensions:r.spaces,fixed_control_and_pose_rows:8,allowed_fine_directions:r.spaces[1]-8,
    original_connection:plan.sources.connection,original_response:p.original_response,material_contract:original.contract,
    natural_reference:original.natural_reference,midpoint_transform:original.midpoint_transform,
    by_rule:p.sources,comparisons,main_observables:main,main_axes:{source:count('G3_G5'),spatial:count('spatial_G5')},
    reused_midpoint:original.reused_midpoint_result.file,full_amplitude:{qualified:false,iteration:full.current.iteration,
      source:full.current.source,saved_x:full.current.x,saved_g:full.current.g,member:full.current.member,
      progress:full.current.progress},remaining_controls:original.remaining_controls,
    new_equilibria:0,new_source_integrations:0,original_sources:plan.sources,archives:plan.archives};
}
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,process.argv[2]||'parameters/H020_fixed60_measured_zero_endpoint_and_full_amplitude_source_state_4f20805d.json'),'utf8'));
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
