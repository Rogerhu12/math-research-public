import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
function receive(p,d) {
  function require(ok,error){if(!ok)throw Error(error);}
  function compare(first,second,measured){
    const difference=Math.abs(first-second);
    const relative=second===0?null:difference/Math.abs(second);
    const pass=relative===null?difference===0:relative<=.02;
    require(measured.first===first && measured.second===second && measured.abs_difference===difference &&
      measured.relative_to_second===relative && measured.zero_denominator===(second===0) &&
      measured.passes_2pct===pass,'Changed adjacent physical comparison');
    return {first,second,abs_difference:difference,relative_to_second:relative,passes_2pct:pass};
  }
  const keys=['total_J','membrane_J','bending_J','C_mm','S_mm','C_reaction_N','S_constraint_reaction_N',
              'torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  const r=d.sharedFrame.registration;
  require(r.legacy_dim===2985 && r.canonical_dim===3009 && r.joined_dim===3009 && r.additional_rank===24 &&
          !d.sharedFrame.infinitesimal_unresolved_difference_combinations_tested,'Different joint material chart');
  const rows=[],failures=[];let source_pass=0,space_pass=0;
  for(let i=0;i<2;i++){
    const group=d['group'+i], manifest=d['manifest'+i], plan=d['plan'+i];
    require(+manifest.run_id===p.run_id && manifest.source_sha===p.run_head && manifest.solver_step==='success' &&
      JSON.stringify(group.degrees)===JSON.stringify(p.groups[i].degrees) &&
      JSON.stringify(plan.angles)===JSON.stringify(group.degrees) && group.all_selected_assessed && group.all_selected_stationary &&
      !group.pending.length && manifest.job.args.includes(p.sources['plan'+i].sha256) &&
      manifest.outputs['selected_group_results.json'].sha256===p.sources['group'+i].sha256 &&
      manifest.outputs['joint_identity.json'].sha256===p.sources.sharedFrame.sha256,'Changed group, request or material frame');
    for(const angle of group.degrees){
      const doc=d['new'+angle], old=d['old'+angle], chart=group.current_source_results[angle], field=doc.field;
      require(doc.degree===angle && doc.controls.degree===angle && doc.controls.target_mm===old.target_mm &&
        old.h_mm===.6 && old.degree===angle && old.L2_dimension===2985 && old.L2_source_qualified &&
        doc.parent.node_contract===old.node_contract && doc.parent.field.x_sha256===old.field.x_sha256 &&
        doc.parent.document_sha256===p.sources['old'+angle].sha256 && doc.source_stationarity_pass && !doc.same_original_x &&
        chart.source_stationarity_pass && chart.x_sha256===field.x_sha256 && chart.result_sha256===p.sources['new'+angle].sha256 &&
        manifest.outputs['fields/a'+angle+'/result.json'].sha256===chart.result_sha256 &&
        manifest.outputs[field.member].sha256===field.npz_sha256 &&
        manifest.outputs[field.member].npy_raw_payload_sha256['x.npy']===field.x_sha256 &&
        field.iteration===chart.G3_correction_iterations && field.iteration===doc.G3_correction_iterations,
        'Changed stationary field or former fixed-amplitude parent');
      const sources={};
      for(const tag of ['G3','G5']){
        const u=doc.source[tag],ar=u.archive,m=manifest.outputs[ar.file],gate=u.stationarity_gate;
        require(u.all_three_stationarity_pass && u.stationarity_pass && u.constraint_pose_pass && gate===.00002 &&
          Math.max(u.projected_inf,u.legacy_L2_retained_projected_inf,u.canonical_fixed_projected_inf)<=gate &&
          ar.field_sha256===field.x_sha256 && ar.blocks===(tag==='G3'?328:556) && m.sha256===ar.sha256 &&
          m.npy_raw_payload_sha256['gradient.npy']===ar.joined_gradient_sha256 &&
          m.npy_raw_payload_sha256['canonical.npy']===ar.canonical_gradient_sha256,'Changed physical source or residual');
        sources[tag]={blocks:ar.blocks,gradient:ar.joined_gradient_sha256,canonical_gradient:ar.canonical_gradient_sha256,
          full_inf:u.projected_inf,legacy_inf:u.legacy_L2_retained_projected_inf,canonical_inf:u.canonical_fixed_projected_inf};
      }
      let by_quantity={};
      for(const k of keys){
        const quad=compare(doc.source.G3[k],doc.source.G5[k],doc.source_rules_observables[k]);
        const adjacent=compare(old.G5[k],doc.source.G5[k],doc.old_to_new_at_G5[k]);
        source_pass+=Number(quad.passes_2pct);space_pass+=Number(adjacent.passes_2pct);
        if(!adjacent.passes_2pct) failures.push({degree:angle,quantity:k,...adjacent});
        by_quantity[k]={coarse_G5:adjacent.first,joint_G5:adjacent.second,
          source_relative:quad.relative_to_second,space_relative:adjacent.relative_to_second,
          source_pass:quad.passes_2pct,space_pass:adjacent.passes_2pct};
      }
      rows.push({degree:angle,C_mm:old.target_mm,old_x:old.field.x_sha256,joint_x:field.x_sha256,G3_iterations:field.iteration,
        source_residuals:sources,responses:by_quantity});
    }
  }
  return {h_mm:.6,run_id:p.run_id,old_material_dimension:r.legacy_dim,joint_dimension:r.joined_dim,
    added_physical_directions:r.additional_rank,original_source_stationarity_gate:.00002,
    criteria:'Each relative difference uses the absolute new or finer value as denominator. Absolute differences are also retained for near-zero controlled quantities.',
    source_comparisons_passing:source_pass,spatial_comparisons_passing:space_pass,comparisons_per_axis:keys.length*rows.length,
    rows,spatial_exceptions:failures,scope:'Five prescribed half-amplitude fields only. An exterior peak also sets the cross-face maximum at zero degrees. These two reported quantities refer to the same physical peak.'};
}
const base=process.argv[2]||'.';
const p=JSON.parse(fs.readFileSync(path.join(base,'parameters/H060_five_fixed_half_fields_measured_joint_source_responses_4f20805d.json'),'utf8'));
const d=Object.fromEntries(Object.entries(p.sources).map(([key,s])=>{
  const raw=fs.readFileSync(path.join(base,s.path));
  if(raw.length!==s.bytes||createHash('sha256').update(raw).digest('hex')!==s.sha256) throw Error('Changed '+s.path);
  return [key,JSON.parse(raw)];
}));
process.stdout.write(JSON.stringify(receive(p,d),null,2)+'\n');
