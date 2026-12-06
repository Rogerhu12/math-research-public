import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

function receiveFour(plan,extract) {
  const quantities=['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
  const rows=[],check=(x,m)=>{if(!x)throw new Error(m)};
  let totalSource=0,totalSpace=0;
  for(const ref of plan.sources) {
    const d=extract(ref);
    check(d.degree===ref.degree && d.index===ref.index && d.h_mm===0.1 && d.stationary && d.stage==='stationary intermediate field','Different physical control or status');
    check(d.identity.dimensions.join('/')==='2985/3009/3045' && d.current.iteration===ref.iteration && d.current.x_sha256===d.response_field.x_sha256 && d.current.g_sha256===d.response_field.g_sha256 && d.source_cursors.G3.gradient_sha256===d.current.g_sha256,'Different material field');
    const observed={};
    for(const [tag,n] of [['G3',328],['G5',556]]) {
      const c=d.source_cursors[tag],m=d.measured_sources[tag],p=m.current_force_provenance;
      check(c.available && c.done===n && c.total===n && m.qualified && m.projected_inf<=2e-5 && c.member.sha256===p.sha256 && c.gradient_sha256===p.gradient_sha256,'Incomplete independent source');
      observed[tag]={projected_inf:m.projected_inf,force_sha256:c.gradient_sha256,source_member:c.member,completed_blocks:c.done,contract:c.contract};
    }
    const results={};
    let sourceMaximum=0,spaceMaximum=0;
    for(const k of quantities) {
      const a=d.G3_to_G5[k],s3=d.actual_3009_to_actual_3045.G3[k],s5=d.actual_3009_to_actual_3045.G5[k];
      for(const delta of [a,s3,s5]) {
        const abs=Math.abs(delta.first-delta.second),rel=abs/Math.abs(delta.second);
        check(Number.isFinite(rel) && abs===delta.abs_difference && Math.abs(rel-delta.relative_to_second)<=1e-14 && (rel<=.02)===delta.passes_2pct,'Inconsistent source comparison '+k);
      }
      check(a.first===d.measured_sources.G3[k] && a.second===d.measured_sources.G5[k] && s3.first===a.first && s5.first===a.second,'Different quantity or material level');
      results[k]={middle_G3:a.first,middle_G5:a.second,fine_G3:s3.second,fine_G5:s5.second,source_relative:a.relative_to_second,G3_space_relative:s3.relative_to_second,G5_space_relative:s5.relative_to_second};
      sourceMaximum=Math.max(sourceMaximum,a.relative_to_second);
      spaceMaximum=Math.max(spaceMaximum,s3.relative_to_second,s5.relative_to_second);
      totalSource+=Number(a.passes_2pct);
      totalSpace+=Number(s3.passes_2pct&&s5.passes_2pct);
    }
    rows.push({degree:ref.degree,index:ref.index,target_C_mm:d.target_C_mm,original_fine:d.accepted_fine,fine_field:d.fine_field,original_middle_80:d.original_eightieth_field,middle_field:d.current,archive:d.archive,physical_plan:d.physical_plan,resumed_plan:d.resumed_plan,source_fields:observed,quantities:results,maximum_source_difference_percent:100*sourceMaximum,maximum_space_difference_percent:100*spaceMaximum,original_response:ref});
  }
  check(rows.length===4 && totalSource===24 && totalSpace===24,'Different four-control acceptance');
  return {schema:'q151_H010_four_closed_45_60_material_controls_v1',body:'H010',h_mm:.1,units:{energy:'J',strain:'dimensionless maximum absolute principal strain',relative:'absolute difference divided by the absolute value at the second level'},physical_coordinates:[3009,3045],allowed_fixed_directions:[3001,3037],passed_source_quantities:totalSource,passed_spatial_quantities_on_both_rules:totalSpace,rows};
}

const base=path.resolve(process.argv[2] || '.');
const git=(args,options={})=>execFileSync('git',['-C',base,...args],options);
const prefix=git(['rev-parse','--show-prefix'],{encoding:'utf8'}).trimEnd();
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/H010_fixed45_and_fixed60_four_measured_intermediate_controls_4f20805d.json'),'utf8'));
for(const commit of new Set(plan.sources.map(v=>v.source_commit))) {
  if(!/^[0-9a-f]{40}$/.test(commit)) throw new Error('Invalid source commit');
  try {git(['cat-file','-e',commit+'^{commit}'],{stdio:'ignore'});}
  catch {git(['fetch','--no-tags','--depth=1','origin',commit]);}
}
const result=receiveFour(plan,ref=>{
  const name=ref.source_commit+':'+prefix+ref.path;
  if(git(['rev-parse',name],{encoding:'utf8'}).trim()!==ref.git) throw new Error('Different original Git object');
  const raw=git(['show',name],{maxBuffer:100000});
  if(raw.length!==ref.bytes || crypto.createHash('sha256').update(raw).digest('hex')!==ref.sha256) throw new Error('Different source field document');
  return JSON.parse(raw);
});
fs.writeFileSync(path.join(base,'results/source_receipts/H010_fixed45_and_fixed60_four_measured_intermediate_controls_4f20805d.json'),JSON.stringify(result)+'\n');
