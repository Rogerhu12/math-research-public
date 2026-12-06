export function receive(plan, read) {
  const check=(ok, why)=>{if(!ok) throw Error(why);};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const docs=Object.fromEntries(Object.entries(plan.sources).map(([k,s])=>[k,read(s)]));
  const {manifest,index}=docs;
  check(Number(manifest.run_id)===plan.reader.run_id && manifest.source_sha===plan.reader.source_commit &&
    manifest.solver_step==='success' && manifest.source_recovery==='success' &&
    index.new_equilibria===0 && index.new_source_integrations===0 &&
    same(index.archive,plan.physical_archive),'Different measured original archive');
  for(const s of Object.values(plan.sources)) if(s.member) check(manifest.outputs[s.member].sha256===s.sha256 &&
    manifest.outputs[s.member].bytes===s.bytes,'Different available short output '+s.member);
  const by_body={};
  for(const [body,i] of Object.entries(plan.controls)) {
    const z=docs[body],prev=docs[body+'_fine'],seq=String(3000+i);
    const f=prev.controls[seq],summary=index.controls[body];
    check(summary.sha256===plan.sources[body].sha256 && summary.index===i &&
      z.body===body && z.index===i && z.degree===30 && z.stationary && f.qualified &&
      z.current.x_sha256===summary.x && z.current.g_sha256===summary.g &&
      z.current.iteration===summary.iteration && z.current.sha256===z.current_member.sha256 &&
      z.original_x===f.original_x && z.previous_fine.sha256===f.current.member.sha256 &&
      z.fine_x===f.current.x && z.target_C_mm===f.response.C_mm,'Different original or intermediate field '+body);
    const observations={};
    for(const [tag,n] of [['G3',328],['G5',556]]){
      const o=z.measured_sources[tag], source=z.original_sources[tag], owner=o.current_force_provenance;
      const signed=z.signed_current_source_members[tag], row=prev.sources[tag].rows[seq];
      check(source.original.original_field===f.original_x && source.original.gradient_3045_sha256===row.full_3045_g &&
        source.original.shared_source_sha256===prev.sources[tag].sha256 && source.original.completed_blocks===n &&
        owner.coverage.blocks===n && signed.sha256===owner.sha256 && o.qualified && o.projected_inf<=2e-5 &&
        signed.member.endsWith('/'+owner.member) && owner.member.endsWith('-'+summary.x+'.npz'),
        'Different gradient at '+body+' '+tag);
      observations[tag]={gradient:owner.gradient_sha256,completed_blocks:n,member:signed,
        projected_inf:o.projected_inf,projected_l2:o.projected_l2,
        values:Object.fromEntries(Object.keys(z.G3_to_G5).map(k=>[k,o[k]]))};
    }
    const axes={};
    for(const [key,values] of Object.entries({G3_to_G5:z.G3_to_G5,
      G5_2985_to_3009:z.original_2985_to_3009.G5,G5_3009_to_3045:z.actual_3009_to_actual_3045.G5})){
      for(const q of Object.keys(values)){
        const v=values[q];
        let a,b;
        if(key==='G3_to_G5'){a=observations.G3.values[q];b=observations.G5.values[q];}
        else if(key==='G5_2985_to_3009'){a=['total_J','bending_J','membrane_J'].includes(q)?z.original_observed.G5[q]:docs[body+'_old'].G5[q];b=observations.G5.values[q];}
        else {a=observations.G5.values[q];b=f.response.G5[q];}
        check(v.first===a && v.second===b && v.abs_difference===Math.abs(a-b),'Different measured '+body+' '+key+' '+q);
      }
      const good=plan.main.filter(q=>values[q].passes_2pct);
      axes[key]={passed:good.length,total:plan.main.length,failed:plan.main.filter(q=>!values[q].passes_2pct),
        max_relative:Math.max(...plan.main.map(q=>values[q].relative_to_second)),measured:values};
    }
    by_body[body]={index:i,degree:30,target_C_mm:z.target_C_mm,natural_H0:z.natural_H0,
      original_2985:z.original_x,current_3009:z.current,stationary_3045:f.current,
      response_member:z.response_member,signed_sources:observations,axes};
  }
  return {controls:by_body,main_quantities:plan.main,physical_archive:index.archive,
    compact_archive:plan.reader,source_documents:plan.sources,new_equilibria:0,new_source_integrations:0};
}

import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,process.argv[2]||'parameters/H040_H080_two_measured_30_degree_intermediate_surface_peaks_4f20805d.json'),'utf8'));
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
