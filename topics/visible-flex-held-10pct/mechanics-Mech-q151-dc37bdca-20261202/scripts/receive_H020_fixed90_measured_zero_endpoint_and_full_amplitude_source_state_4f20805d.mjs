export function receive(plan, read) {
  const check = (ok, why) => { if (!ok) throw Error(why); };
  const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
  const {manifest,index,summary,csv,selected,curve,connection,half} =
    Object.fromEntries(Object.entries(plan.sources).map(([key, src]) => [key,read(src)]));
  check(Number(manifest.run_id)===plan.reader.run_id && manifest.source_sha===plan.reader.source_commit &&
    manifest.solver_step==='success' && manifest.source_recovery==='success' &&
    manifest.script_sha256===plan.reader.script_sha256,'Different archive reader');
  for (const s of Object.values(plan.sources)) {
    if (s.member) check(manifest.outputs[s.member]?.bytes===s.bytes &&
      manifest.outputs[s.member].sha256===s.sha256,'Different short member '+s.member);
  }
  for (const doc of [selected,curve,summary])
    check(doc.body===plan.body && doc.h_mm===plan.h_mm && doc.degree===plan.degree,'Different geometry');
  check(same(index.archive,plan.physical_archive) && same(index.selected_controls,[0,24]) &&
    same(selected.selected_controls,index.selected_controls) && same(selected.original_curve_plan,plan.sources.curve) &&
    same(index.producer_plan,[plan.sources.selected.path,plan.sources.selected.sha256]) &&
    summary.contract===index.contract && same(summary.pending,[0]) &&
    same(summary.new_controls,[0,24]) && same(index.remaining_controls,[0]) &&
    same(index.recovered_stationary_controls,[24]),'Different original jobs, source plan or selected controls');
  const zero=index.controls['24'], full=index.controls['0'], result=summary.results['24'];
  check(zero.qualified && same(zero.response,result) && result.stationary && !result.reused &&
    result.C_mm===0 && result.iterations===6 && same(result.spaces,[2985,3045]) &&
    result.x===zero.current.x && result.iterations===zero.current.iteration &&
    result.file.sha256===zero.original_response.sha256 && result.file.path===zero.original_response.member,
    'Different zero endpoint');
  check(connection.degree===plan.degree && connection.dual_source_stationarity &&
    connection.actual_corrected_state.x_sha256===zero.original_x &&
    connection.original_i23.x_sha256===zero.original_predecessor_x &&
    zero.actual_original_source.sha256===plan.sources.connection.sha256,'Different original predecessor');
  const keep=summary.results['12'];
  check(keep.reused && keep.stationary && !summary.accepted_midpoint_recomputed &&
    same(keep.file,plan.sources.half) && same(keep,index.reused_midpoint_result) &&
    half.source_stationarity && half.actual_field.x_sha256===keep.x && curve.midpoint_3045_x===keep.x,
    'Different previously accepted midpoint');
  check(!full.qualified && full.original_response===null && !Object.keys(full.sources).length &&
    full.current.source==='G3' && full.current.iteration===80 && full.current.member.member.includes(full.current.x) &&
    same(summary.stopped,index.summary_stops),'Different saved full-amplitude control');
  for (const [tag,count] of [['G3',328],['G5',556]]) {
    const bank=index.sources[tag], src=zero.sources[tag];
    check(bank.completed===count && bank.total===count && same(Object.keys(bank.fields),['0','24']) &&
      bank.fields['0'].original_x===full.original_x && bank.fields['24'].original_x===zero.original_x &&
      src.qualified && src.completed_blocks===count && src.x===zero.current.x &&
      src.source_member.endsWith('-'+src.x+'.npz') && src.projected_inf<=2e-5,'Different original or terminal '+tag);
  }
  const rows=csv.trim().split(/\r?\n/).map(line=>line.split(','));
  const [header,...data]=rows;
  check(data.length===2 && same(data.map(row=>Number(row[0])),[12,24]),'Different measured CSV controls');
  for (const row of data) {
    const doc=summary.results[row[0]], r=Object.fromEntries(header.map((k,i)=>[k,row[i]]));
    check(r.field_sha256===doc.x && r.stationary==='True','Different stored CSV field');
    for (const key of Object.keys(doc.G5)) {
      check(Number(r[key])===doc.G5[key] && (r[key+'_source_2pct']==='True')===doc.quadrature[key][2] &&
        (r[key+'_spatial_2pct']==='True')===doc.spatial_G5[key][2],'Different original CSV quantity '+key);
    }
  }
  const main=['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
  const axes={};
  for (const [name,values] of [['G3_to_G5',result.quadrature],['G5_2985_to_3045',result.spatial_G5]]) {
    const valid=Object.keys(values).filter(key=>values[key][2]===true);
    axes[name]={main_pass:main.filter(key=>valid.includes(key)).length,main_count:main.length,
      all_pass:valid.length,all_count:Object.keys(values).length,
      failed:Object.fromEntries(Object.entries(values).filter(([,tuple])=>!tuple[2]))};
  }
  return {body:plan.body,h_mm:plan.h_mm,degree:plan.degree,physical_archive:plan.physical_archive,
    short_archive:plan.reader,natural_reference:index.natural_reference,source_contract:index.contract,
    midpoint_transform:index.midpoint_transform,selected_controls:index.selected_controls,
    main_quantities:main,axes,zero_endpoint:zero,legacy_zero_connection:{
      predecessor:connection.original_i23,corrected_zero:connection.actual_corrected_state},
    full_amplitude:{qualified:full.qualified,original_x:full.original_x,current:full.current,
      original_initial_projections:index.initial_projections['0'],stop:index.summary_stops['0']},
    midpoint:keep,original_sources:index.sources,original_documents:plan.sources,new_equilibria:0,new_source_integrations:0};
}

import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,process.argv[2]||'parameters/H020_fixed90_measured_zero_endpoint_and_full_amplitude_source_state_4f20805d.json'),'utf8'));
  const read=s=>{
    if(!/^[0-9a-f]{40}$/.test(s.ref)||s.path.startsWith('/')||s.path.split('/').includes('..'))throw Error('Invalid source');
    let raw;const local=path.join(root,s.path);
    if(fs.existsSync(local)){const b=fs.readFileSync(local);if(b.length===s.bytes&&createHash('sha256').update(b).digest('hex')===s.sha256)raw=b;}
    if(!raw)raw=execFileSync('git',['show',s.ref+':./'+s.path],{cwd:root,maxBuffer:100000});
    if(raw.length!==s.bytes||createHash('sha256').update(raw).digest('hex')!==s.sha256)throw Error('Changed original source '+s.path);
    return s.path.endsWith('.csv')?raw.toString('utf8'):JSON.parse(raw);
  };
  process.stdout.write(JSON.stringify(receive(plan,read),null,2)+'\n');
}
