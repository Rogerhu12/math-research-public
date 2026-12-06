export function receive(p,read){
function summarize(p,files,prior){
 const check=(test,message)=>{if(!test)throw Error(message)};
 const read=ref=>{const s=p.signed_members[ref.member];check(s&&s[1]===ref.sha256&&(!Object.hasOwn(ref,'bytes')||s[0]===ref.bytes),'Different original measured member');return files(ref.member)};
 const report='actual_30_K81_M13_fold_and_measured_source_progress.json';
 const r=files(report),frame=read(r.native_M13);
 check(r.degree===30&&r.K===81&&r.M===13&&r.reference_h_mm===.05&&r.physical===6600&&r.fixed_C_S===6592&&prior.degree===30&&r.old_fold_h_mm===prior.old_h_mm&&r.old_fold_C_mm===prior.old_C_mm,'Different M11/M13 fold');
 if(frame.complete)check(frame.matrix.dimension===6600&&[frame.D_sha256,frame.L_sha256,frame.matrix.sha256,frame.matrix.matrix_sha256,frame.coordinate_index_sha256,frame.coordinate_npz_sha256].every(q=>typeof q==='string'&&q.match(/^[a-f0-9]{64}$/)),'Missing measured natural reference');
 const groups={};for(const k of ['initial_sections','trials','measured_centers','source_cursors'])groups[k]=Object.fromEntries(Object.entries(r[k]).map(([n,ref])=>[n,read(ref)]));
 const cursors={};for(const [name,v] of Object.entries(groups.source_cursors)){const tag=name.split('/').at(-1),total=tag==='G3'?328:556;const fragments={};for(const [kind,entry]of Object.entries(v))if(kind!=='state'){if(kind==='full_section'||kind==='directional_derivatives')check(entry.completed>=0&&entry.completed<=entry.total&&entry.total===total,'Different original integration count');else check(kind==='physical_stop','Unexpected original section entry');fragments[kind]=entry}cursors[name]={state:v.state||null,blocks:fragments};}
 const centers={};for(const [tag,row] of Object.entries(groups.measured_centers)){const trial=Object.values(groups.trials).find(v=>v.npz_sha256===row.npz_sha256&&v.order===Number(tag[1]));check(trial&&trial.x_sha256===row.x_sha256&&trial.C_mm===row.C_mm&&trial.h_mm===row.h_mm&&row.physical_rank.fold_rank_resolved,'Unresolved source center');centers[tag]=row}
 const newest=centers.G5;let separation=null;
 if(Object.hasOwn(r,'local_fold_h_mm')){check(centers.G3&&newest&&r.local_fold_h_mm===newest.h_mm,'Incomplete local fold');separation={h_mm:{M11:prior.old_h_mm,M13:newest.h_mm,relative_to_M13:Math.abs(newest.h_mm-prior.old_h_mm)/Math.abs(newest.h_mm)},C_mm:{M11:prior.old_C_mm,M13:newest.C_mm,relative_to_M13:Math.abs(newest.C_mm-prior.old_C_mm)/Math.abs(newest.C_mm)},producer:r.adjacent_M11_M13};separation.h_mm.within_2pct=separation.h_mm.relative_to_M13<=.02;separation.C_mm.within_2pct=separation.C_mm.relative_to_M13<=.02;}
 return {degree:30,K:81,M:13,physical_coefficients:6600,fixed_C_S_dimensions:6592,natural_reference_h_mm:.05,status:r.status||null,measured_critical_thickness_mm:r.local_fold_h_mm??null,original_M11_centers:prior.old_centers,measured_M13_centers:centers,adjacent_fold:separation,source_h_relative:r.source_h_relative_difference??null,source_C_relative:r.source_C_relative_difference??null,local_source_linear_h_envelope_mm:r.local_source_linear_h_envelope_mm??null,initial_sections:groups.initial_sections,trials:groups.trials,observed_source_progress:cursors,original_stops:r.stops,native_M13:frame,physical_archive:r.producer,archive:p.original_short_archive,short_report_sha256:p.signed_members[report][1],prior:p.prior,new_physical_evaluations:0};
}
 const files=name=>{const source=p.sources[name],expected=p.signed_members[name];if(!source||!expected||source.bytes!==expected[0]||source.sha256!==expected[1])throw Error('Changed original scientific record '+name);return read(source)};
 return summarize(p,files,read(p.sources.previous));
}
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,process.argv[2]||'parameters/a30_K81_M13_measured_critical_wall_and_original_matrix_4f20805d.json'),'utf8'));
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
