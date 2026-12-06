import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';

function receive(plan,data) {
  const need=(v,msg)=>{if(!v) throw Error('Original source differs: '+msg);};
  const digest=v=>typeof v==='string'&&/^[a-f0-9]{64}$/.test(v);
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const angles=[30,45,60,90], wanted=angles.map(d=>[d,0]);
  const s=data.summary, g=data.geometry, p=data.physical_plan;
  need(s.body==='D060' && s.h_mm===0.6 && s.natural_source_reused && same(s.controls,wanted) &&
    s.contract===g.contract && same(g.inputs.selected_controls,wanted) &&
    g.inputs.plan===plan.sources.physical_plan.sha256 && g.inputs.h_mm===s.h_mm &&
    g.inputs.body===s.body && p.scale===g.reference.original.scale &&
    g.reference.fixed_directions===3037 && g.reference.source_archive===p.natural_archive.archive_id,
    'D150 geometry, thickness or material basis');
  for (const source of [p.natural_archive,data.natural_recovery.archive]) {
    const a=plan.official_archives.find(x=>x.id===source.archive_id);
    need(a && a.run_id===source.run_id && a.bytes===source.archive_bytes &&
      a.sha256===source.archive_sha256 && a.name===source.archive_name,'natural source archive');
  }
  const major=['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
  const counts={source:{pass:0,fail:0,zero_denominator:0},space:{pass:0,fail:0,zero_denominator:0}};
  const majorPass={source:0,space:0},rows=[];
  function compare(first,second,d,v,kind,key) {
    const diff=Math.abs(first-second),zero=second===0;
    const rel=zero?null:diff/Math.abs(second),pass=zero?null:rel<=0.02;
    need(Number.isFinite(first)&&Number.isFinite(second)&&d.first===first&&d.second===second&&
      d.abs_difference===diff&&d.zero_denominator===zero&&d.relative_to_second===rel&&d.passes_2pct===pass&&
      same(v,[diff,rel,pass,zero]),kind+' '+key);
    counts[kind][zero?'zero_denominator':pass?'pass':'fail']++;
    if (major.includes(key)&&pass) majorPass[kind]++;
    return {first,second,abs_difference:diff,relative_to_second:rel,passes_2pct:pass,zero_denominator:zero};
  }
  for (const degree of angles) {
    const field=data['field_'+degree],old=data['parent_'+degree],parent=field.original_2985_parent,
      curr=field.actual_field,summary=s.measured[degree*100];
    need(summary.stationary && !summary.reused && summary.iterations===field.correction_iterations &&
      curr.iteration===field.correction_iterations && field.degree===degree && field.h_mm===s.h_mm &&
      field.source_stationarity && field.full_3037_source_stationarity && field.physical_coefficients===3045 &&
      field.measured_fixed_directions===3037 && same(field.displacement_spaces,[2985,3045]) &&
      summary.x===curr.x_sha256 && digest(curr.sha256) &&
      summary.file.sha256===plan.sources['field_'+degree].sha256,'stationary full field '+degree);
    need(parent.i===0 && parent.degree===degree && parent.body===s.body &&
      old.n_coeff===2985 && old.degree===degree && old.index===0 && old.h_mm===s.h_mm && old.scale===p.scale &&
      old.field.x_sha256===parent.x_sha256 && old.node_contract===parent.contract &&
      old.field.npz_sha256===parent.state_member_sha256 &&
      parent.original_document.sha256===plan.sources['parent_'+degree].sha256 &&
      old.control.target_mm===field.target_C_mm && same(parent.original_parent,old.actual_previous_parent),
      'original parent and fixed control '+degree);
    const sourceFields={};
    for (const k of ['G3','G5']) {
      const v=field.measured_sources[k],src=v.current_force_provenance,b=src.coverage;
      need(v.qualified && v.projected_inf<=2e-5 && b.blocks===(k==='G3'?328:556) &&
        src.member.includes(curr.x_sha256) && src.sha256===b.sha256 && digest(src.gradient_sha256),
        'complete same-field gradient '+degree+' '+k);
      sourceFields[k]={gradient_sha256:src.gradient_sha256,member:src.member,member_sha256:src.sha256,
        completed_blocks:b.blocks,projected_inf:v.projected_inf,projected_l2:v.projected_l2};
    }
    const source={},space={};
    for (const [key,v] of Object.entries(summary.G5)) {
      need(v===field.measured_sources.G5[key],'current '+key);
      source[key]=compare(field.measured_sources.G3[key],v,field.between_two_integrations[key],
        summary.quadrature[key],'source',key);
      space[key]=compare(old.G5[key],v,field.original_2985_to_3045.G5[key],summary.spatial_G5[key],'space',key);
    }
    rows.push({degree,index:0,target_C_mm:field.target_C_mm,iterations:curr.iteration,
      old_field:old.field,old_point_document:parent.original_document,new_field:curr,
      fixed_directions:field.measured_fixed_directions,source_fields:sourceFields,
      G5:summary.G5,source_G3_to_G5:source,spatial_G5_2985_to_3045:space,
      source_document:plan.sources['field_'+degree]});
  }
  return {body:'D150',h_mm:s.h_mm,manufacturing_scale:p.scale,controls:wanted,
    physical_sizes:[2985,3045],free_directions_fixed_C_S:3037,major_quantities:major,
    major_comparisons_per_axis:major.length*angles.length,major_passed:majorPass,
    all_twelve_quantities:counts,original_manifest_metadata:plan.original_manifest_metadata,
    original_archives:plan.official_archives,new_material_integrations:0,new_equilibria_in_receipt:0,
    stationary_fields_recovered:rows.length,rows};
}

const base = process.argv[2] || '.';
const plan = JSON.parse(fs.readFileSync(path.join(base,'parameters/D150_four_measured_full_amplitude_material_fields_at_30_45_60_90_degrees_4f20805d.json'),'utf8'));
const data = Object.fromEntries(Object.entries(plan.sources).map(([key, source]) => {
  const local = path.join(base,source.path);
  const bytes = fs.existsSync(local) ? fs.readFileSync(local) :
    execFileSync('git',['show',source.ref+':./'+source.path],{cwd:base,maxBuffer:100000});
  if (bytes.length !== source.bytes || createHash('sha256').update(bytes).digest('hex') !== source.sha256)
    throw Error('Changed original source '+source.path);
  return [key,JSON.parse(bytes)];
}));
process.stdout.write(JSON.stringify(receive(plan,data),null,2)+'\n');
