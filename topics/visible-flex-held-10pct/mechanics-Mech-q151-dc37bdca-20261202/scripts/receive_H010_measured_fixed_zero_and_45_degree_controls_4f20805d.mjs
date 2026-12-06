export function receive(plan,read) {
  const check=(c,m)=>{if(!c)throw Error(m);},same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const m=read(plan.reader.manifest),metrics=['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
  check(m.run_id===String(plan.reader.run_id)&&m.source_sha===plan.reader.source_commit&&m.solver_step==='success'&&
    m.source_recovery==='success'&&m.script_sha256===plan.reader.script_sha256&&m.job.name===plan.reader.case&&
    m.job.args.includes(plan.reader.request_sha256),'Different actual archive reader');
  const source=(spec,member)=>{const o=m.outputs[member];check(o&&o.bytes===spec.bytes&&o.sha256===spec.sha256,'Different produced member '+member);return read(spec);};
  const reports=[];
  for(const item of plan.cases) {
    const d=source(item.index,item.degree+'/original_material_control_index.json');
    const summary=source(item.summary,item.degree+'/H010_'+item.degree+'_actual_fixed_curve_material_comparison.json');
    check(d.new_source_integrations===0&&d.new_equilibria===0&&d.stage==='measured_material_inputs'&&
      summary.body==='H010'&&summary.h_mm===.1&&summary.degree===item.degree&&summary.contract===d.contract&&
      summary.original_control_count===25&&!summary.accepted_midpoint_recomputed&&summary.original_parent_chain_preserved&&
      same(summary.pending,d.pending_at_last_summary)&&same(d.recovered_stationary_controls,item.completed),'Different material control registration');
    check(d.original_summary.bytes===item.summary.bytes&&d.original_summary.sha256===item.summary.sha256,'Changed original summary');
    for(const [tag,count]of [['G3',328],['G5',556]])check(d.sources[tag].completed===count&&d.sources[tag].total===count,
      'Incomplete original shared source '+tag);
    const rows=[],partial=[];
    for(const [index,spec]of Object.entries(item.controls)){
      const i=Number(index),owner=d.control_files[index],a=source(spec,item.degree+'/'+owner.path),s=a.state,r=s.response;
      check(a.control===i&&owner.bytes===spec.bytes&&owner.sha256===spec.sha256&&s.original_x===owner.original_x&&
        same(s.actual_original_source,a.G5_initial_source.original_source_document)&&
        a.G3_initial_source.original_x===s.original_x&&a.G5_initial_source.original_x===s.original_x,
        'Different original control or measured source '+index);
      if(!owner.qualified){
        check(!s.qualified&&!r&&d.remaining_controls.includes(i),'Unexpected accepted partial point');
        partial.push({index:i,current:s.current,original_x:s.original_x,contract:s.contract,source:spec});
        continue;
      }
      check(s.qualified&&r.stationary&&!r.reused&&same(r.spaces,[2985,3045])&&r.x===s.current.x&&
        r.iterations===s.current.iteration&&r.file.sha256===s.original_response.sha256&&
        same(summary.results[index],r),'Different accepted fixed-amplitude field '+index);
      for(const[tag,count]of [['G3',328],['G5',556]]){
        const g=s.sources[tag];
        check(g.x===r.x&&g.completed_blocks===count&&g.qualified&&g.projected_inf<=2e-5&&
          /^[a-f0-9]{64}$/.test(g.g)&&g.source_member.includes(r.x),'Different complete source at current field '+tag);
      }
      check(s.sources[s.current.source].g===s.current.g&&Math.abs(r.G5.C_mm-r.C_mm)<1e-8&&Math.abs(r.G5.S_mm)<1e-8,
        'Different current gradient or controls');
      const quad={},space={};
      for(const k of metrics){
        check(Number.isFinite(r.G5[k])&&r.G5[k]>0,'Unexpected nonpositive quantity '+k);
        for(const[raw,out]of [[r.quadrature[k],quad],[r.spatial_G5[k],space]]){
          const[absolute,relative,passed,zero]=raw,expected=absolute/Math.abs(r.G5[k]);
          check(!zero&&relative===expected&&passed===(relative<=.02),'Different original adjacent arithmetic '+k);
          out[k]={absolute_difference:absolute,relative_to_current:relative,passes_2pct:passed};
        }
      }
      rows.push({index:i,C_mm:r.C_mm,G5:r.G5,iterations:r.iterations,field:s.current,original_x:s.original_x,
        original_predecessor_x:s.original_predecessor_x,original_response:s.original_response,
        sources:s.sources,source_comparisons:quad,space_comparisons:space,
        source_passes:Object.values(quad).filter(v=>v.passes_2pct).length,
        space_passes:Object.values(space).filter(v=>v.passes_2pct).length,
        auxiliary_reaction_comparisons:Object.fromEntries(['C_reaction_N','S_constraint_reaction_N','torque_Nm'].map(k=>
          [k,{value:r.G5[k],source:r.quadrature[k],space:r.spatial_G5[k]}])),source:spec});
    }
    rows.sort((a,b)=>a.index-b.index);partial.sort((a,b)=>a.index-b.index);
    check(same(rows.map(r=>r.index),item.completed),'Missing selected completed field');
    const half=d.reused_midpoint_result;
    check(half.reused&&half.stationary&&half.iterations===0&&same(summary.results['12'],half)&&
      half.file.sha256===d.reused_midpoint.sha256,'Changed accepted midpoint');
    let natural=null;
    if(item.degree===0){
      natural=d.natural_A;
      check(natural.reported.source_kind==='analytic-natural-A'&&natural.new_integrations===0&&
        same(summary.results['0'],natural.reported)&&metrics.every(k=>natural.reported.G5[k]===0),
        'Changed natural reference state');
    }
    reports.push({degree:item.degree,h_mm:.1,original_control_count:25,original_selected_controls:d.selected_controls,
      material_spaces:[2985,3045],completed_new_controls:rows.map(r=>r.index),rows,partial_controls:partial,
      selected_remaining_controls:d.remaining_controls,reused_midpoint:{C_mm:half.C_mm,x:half.x,G5:half.G5,spaces:half.spaces,source:half.file,recomputed:false},analytic_natural_A:natural?{original_index:natural.original_index,original_shard:natural.original_shard,original_x:natural.original_x,fine_zero_x:natural.fine_zero_x,G5:natural.reported.G5,source:natural.reported.file,relative_convergence_for_zero_denominators:null}:null,
      source_passes:rows.reduce((n,r)=>n+r.source_passes,0),space_passes:rows.reduce((n,r)=>n+r.space_passes,0),
      comparison_count:rows.length*metrics.length,original_physical_archive:d.archive,
      original_source_banks:d.sources,source_index:item.index,source_summary:item.summary,
      full_refined_curve_established:false});
  }
  const zero=reports.find(r=>r.degree===0),zs=zero.rows;
  return {session:plan.session,reader:plan.reader,primary_engineering_quantities:metrics,
    primary_quantity_scope:'Energy and membrane/exterior/interior strain quantities requested for E(C). Auxiliary reactions are retained with their original comparisons; near-zero symmetry reactions are not turned into additional relative acceptance gates.',
    source_passes:reports.reduce((n,r)=>n+r.source_passes,0),space_passes:reports.reduce((n,r)=>n+r.space_passes,0),
    comparison_count:reports.reduce((n,r)=>n+r.comparison_count,0),cases:reports,
    zero_degree_sampled_energy_increases_when_C_decreases:zs.every((r,i)=>i===0||r.G5.total_J>zs[i-1].G5.total_J),
    monotonicity_scope:'Only the received relaxed controls and the original accepted natural/midpoint controls. This is not a proof about unsampled states.',
    new_equilibria:0,new_source_integrations:0};
}
export function csv(data){
  const k=['degree','index','C_mm','total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','C_reaction_N','torque_Nm','source_passes','space_passes','comparison_count'];
  const rows=data.cases.flatMap(c=>c.rows.map(r=>({degree:c.degree,index:r.index,C_mm:r.C_mm,...r.G5,source_passes:r.source_passes,space_passes:r.space_passes,comparison_count:6})));
  return k.join(',')+'\n'+rows.map(r=>k.map(x=>r[x]).join(',')).join('\n')+'\n';
}
export function angleDocument(result,degree){
  const c=result.cases.find(c=>c.degree===degree);
  if(!c)throw Error('Choose an available angle');
  return {session:result.session,reader:result.reader,primary_engineering_quantities:result.primary_engineering_quantities,
    primary_quantity_scope:result.primary_quantity_scope,...c,
    zero_degree_sampled_energy_increases_when_C_decreases:degree===0?result.zero_degree_sampled_energy_increases_when_C_decreases:null,
    monotonicity_scope:result.monotonicity_scope,new_equilibria:0,new_source_integrations:0};
}
export function summary(result){
  return {session:result.session,reader:result.reader,primary_engineering_quantities:result.primary_engineering_quantities,
    primary_quantity_scope:result.primary_quantity_scope,source_passes:result.source_passes,space_passes:result.space_passes,
    comparison_count:result.comparison_count,cases:result.cases.map(c=>({degree:c.degree,h_mm:c.h_mm,completed_new_controls:c.completed_new_controls,
      selected_remaining_controls:c.selected_remaining_controls,source_passes:c.source_passes,space_passes:c.space_passes,
      comparison_count:c.comparison_count,result:'results/source_receipts/H010_fixed'+c.degree+'_actual_material_controls_4f20805d.json'})),
    zero_degree_sampled_energy_increases_when_C_decreases:result.zero_degree_sampled_energy_increases_when_C_decreases,
    monotonicity_scope:result.monotonicity_scope,new_equilibria:0,new_source_integrations:0};
}

import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(base,process.argv[2]||'parameters/H010_measured_fixed_zero_and_45_degree_controls_4f20805d.json'),'utf8'));
  const read=s=>{
    if(!/^[a-f0-9]{40}$/.test(s.ref)||s.path.startsWith('/')||s.path.split('/').includes('..'))throw Error('Invalid original source');
    let b;const f=path.join(base,s.path);
    if(fs.existsSync(f)){const t=fs.readFileSync(f);if(t.length===s.bytes&&createHash('sha256').update(t).digest('hex')===s.sha256)b=t;}
    if(!b)b=execFileSync('git',['show',s.ref+':./'+s.path],{cwd:base,maxBuffer:100000});
    if(b.length!==s.bytes||createHash('sha256').update(b).digest('hex')!==s.sha256)throw Error('Changed source '+s.path);
    return JSON.parse(b);
  };
  const result=receive(plan,read),at=process.argv.indexOf('--degree');
  process.stdout.write(process.argv.includes('--csv')?csv(result):JSON.stringify(at>=0?angleDocument(result,Number(process.argv[at+1])):summary(result),null,2)+'\n');
}
