import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

function receive(plan,extract) {
  const tags=['G3','G5'];
  const primary=['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
  const rows=[],rules={};
  const clone=x=>JSON.parse(JSON.stringify(x));
  const check=(ok,msg)=>{if(!ok)throw Error(msg)};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  function comparison(d,a,b) {
    const diff=Math.abs(a-b);
    check(d.first===a && d.second===b && diff===d.abs_difference && d.zero_denominator===(b===0),'Unmatched comparison endpoints');
    if(b!==0)check(Math.abs(d.relative_to_second-diff/Math.abs(b))<=1e-14*Math.max(1,d.relative_to_second) && d.passes_2pct===(d.relative_to_second<=.02),'Unmatched response error');
    return [diff,d.relative_to_second,d.passes_2pct,d.zero_denominator];
  }
  for(const source of plan.sources) {
    const d=extract(source.middle), f=extract(source.fine);
    const i=source.index, init=d.identity.controls[String(i)];
    check(d.index===i && d.degree===90 && f.degree===90 && d.h_mm===.1 && f.h_mm===.1 && d.target_C_mm===f.target_C_mm && d.stationary && f.source_stationarity && d.stage==='stationary intermediate field','Unmatched control or stationarity');
    check(same(d.identity.dimensions,[2985,3009,3045]) && init.legacy_x===d.original_x && same(d.current,d.response_field) && same(d.fine_field,f.actual_field) && d.original_eightieth_field.iteration===80 && d.current.iteration===(i===0?86:82) && f.actual_field.iteration===(i===0?87:82),'Unmatched coefficient fields');
    const sources={};
    for(const tag of tags) {
      const m=d.measured_sources[tag],h=f.measured_sources[tag],c=d.source_cursors[tag];
      check(c.available && c.done===c.total && c.done===(tag==='G3'?328:556) && c.gradient_sha256===m.current_force_provenance.gradient_sha256 && m.qualified && h.qualified,'Incomplete source');
      const original=clone(d.original_sources[tag]), fine=clone(h.current_force_provenance), rule=original.measured_original_source.source_rule;
      check(same(rule,fine.coverage.rule) && same(rule,m.current_force_provenance.coverage.rule) && (!rules[tag] || same(rule,rules[tag])),'Different source quadrature');
      rules[tag]=rule;
      original.measured_original_source.source_rule=tag;
      fine.coverage.rule=tag;
      sources[tag]={original_source:original,middle_source:c,fine_source:fine,middle_projected_inf:m.projected_inf,middle_projected_l2:m.projected_l2,fine_projected_inf:h.projected_inf,fine_projected_l2:h.projected_l2,fine_allowed:f.measured_fixed_directions};
    }
    check(d.current.g_sha256===sources.G3.middle_source.gradient_sha256 && f.actual_field.g_sha256===sources.G3.fine_source.gradient_sha256,'Different source force');
    const quantities={}; let maxSource=0,maxSpace=0;
    for(const k of Object.keys(d.G3_to_G5)){
      const a=tags.map(t=>d.original_2985_to_3009[t][k].first), b=tags.map(t=>d.measured_sources[t][k]), c=tags.map(t=>f.measured_sources[t][k]);
      const middleSource=comparison(d.G3_to_G5[k],b[0],b[1]), fineSource=comparison(f.between_two_integrations[k],c[0],c[1]);
      const firstSpace=tags.map((t,j)=>comparison(d.original_2985_to_3009[t][k],a[j],b[j])),secondSpace=tags.map((t,j)=>comparison(d.actual_3009_to_actual_3045[t][k],b[j],c[j]));
      quantities[k]={values:[...a,...b,...c],middle_source:middleSource,fine_source:fineSource,original_to_middle:firstSpace,middle_to_fine:secondSpace,original_to_fine:tags.map((t,j)=>{const v=f.original_2985_to_3045[t][k];return {first:v.first,difference:comparison(v,v.first,c[j])}})};
      if(primary.includes(k)){
        check(middleSource[2] && secondSpace.every(s=>s[2]),'Different primary acceptance');
        maxSource=Math.max(maxSource,middleSource[1]);maxSpace=Math.max(maxSpace,...secondSpace.map(s=>s[1]));
      }
    }
    check(Object.keys(quantities).length===12 && primary.every(k=>k in quantities),'Missing responses');
    rows.push({index:i,target_C_mm:d.target_C_mm,archive:d.archive,physical_plan:d.physical_plan,resumed_request:d.resumed_request,request:d.identity.request,natural_H0:d.identity.natural_H0,original_control:init,middle_80th:d.original_eightieth_field,middle_field:d.current,fine_field:f.actual_field,source_members:[d.identity_member,d.original_member,d.summary_member,d.progress_member,d.field_member,d.response_member],sources,embedded_initial_observations:d.original_observed,quantities,maximum_middle_source_percent:100*maxSource,maximum_middle_to_fine_percent:100*maxSpace,originals:source});
  }
  check(same(rows.map(r=>r.index),[0,4]),'Unexpected control set');
  return {schema:'q151_H010_fixed90_two_closed_three_space_controls_v1',h_mm:.1,degree:90,coefficient_count:[2985,3009,3045],source_order:tags,source_rules:rules,columns:['2985_G3','2985_G5','3009_G3','3009_G5','3045_G3','3045_G5'],comparison_columns:['absolute_difference','relative_to_second','passes_2pct','zero_denominator'],units:{energies:'J',C_S:'mm',force:'N',torque:'N m',strain:'dimensionless'},primary,passed_primary_middle_source:12,passed_primary_middle_to_fine_on_both_sources:12,rows};
}

const base=path.resolve(process.argv[2] || '.');
const git=(args,options={})=>execFileSync('git',['-C',base,...args],options);
const prefix=git(['rev-parse','--show-prefix'],{encoding:'utf8'}).trimEnd();
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/H010_fixed90_two_measured_intermediate_controls_after_their_eightieth_iterates_4f20805d.json'),'utf8'));
for(const commit of new Set(plan.sources.flatMap(s=>[s.middle.ref,s.fine.ref]))) {
  if(!/^[0-9a-f]{40}$/.test(commit)) throw new Error('Invalid source commit');
  try {git(['cat-file','-e',commit+'^{commit}'],{stdio:'ignore'});}
  catch {git(['fetch','--no-tags','--depth=1','origin',commit]);}
}
const result=receive(plan,ref=>{
  const name=ref.ref+':'+prefix+ref.path;
  if(ref.git_blob && git(['rev-parse',name],{encoding:'utf8'}).trim()!==ref.git_blob) throw new Error('Different original Git object');
  const raw=git(['show',name],{maxBuffer:100000});
  if(raw.length!==ref.bytes || crypto.createHash('sha256').update(raw).digest('hex')!==ref.sha256) throw new Error('Different source field document');
  return JSON.parse(raw);
});
fs.writeFileSync(path.join(base,'results/source_receipts/H010_fixed90_two_measured_intermediate_controls_after_their_eightieth_iterates_4f20805d.json'),JSON.stringify(result)+'\n');
