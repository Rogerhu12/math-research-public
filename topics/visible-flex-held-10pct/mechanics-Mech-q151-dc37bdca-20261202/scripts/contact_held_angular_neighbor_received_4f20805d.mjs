/** Rebuild one signed angular Ritz reception from its registered fine-mesh parent plan and official small files. */
import { createHash } from 'node:crypto';
import { readFileSync,writeFileSync } from 'node:fs';
import { join,dirname } from 'node:path';
const H=value=>createHash('sha256').update(value,'utf8').digest('hex');
const canonical=v=>JSON.stringify(v,(k,v)=>v&&!Array.isArray(v)&&typeof v==='object'?Object.fromEntries(Object.entries(v).sort(([a],[b])=>a.localeCompare(b))):v);const equal=(a,b)=>{if(a!==b)throw Error('Mismatch '+a+' '+b)};const assert={equal,ok:(q,m)=>{if(!q)throw Error(m||'false')},deepEqual:(a,b)=>equal(canonical(a),canonical(b))};function compare(table, names) {
  const items={};
  for (const name of names) {
    const row=table[name];
    assert.ok(row && Number.isFinite(row.coarse) && Number.isFinite(row.fine),'Missing physical comparison '+name);
    const delta=Math.abs(row.coarse-row.fine), relative=row.fine===0?null:delta/Math.abs(row.fine);
    if (relative===null) assert.equal(row.relative_to_fine,null);
    else assert.ok(Math.abs(relative-row.relative_to_fine)<1.e-13*Math.max(relative,1),'Different adjacent denominator '+name);
    items[name]={coarse:row.coarse,fine:row.fine,absolute:delta,relative_to_fine:relative};
  }
  const failed=names.filter(n=>items[n].relative_to_fine!==null && items[n].relative_to_fine>.02);
  const zero=names.filter(n=>items[n].relative_to_fine===null);
  return {pass:failed.length===0 && zero.length===0,failed,undefined_fine:zero,items};
}

function receive(runText,headText,planText,artifact,registration) {
  
  const r=JSON.parse(runText), s=JSON.parse(headText), p=JSON.parse(planText);
  assert.equal(r.run_id,String(registration.run));assert.equal(r.source_sha,registration.source);
  assert.equal(r.case,registration.case);assert.equal(r.solver_step,'success');
  assert.equal(r.job.name,r.case);assert.equal(s.producer_sha256,r.script_sha256);
  assert.equal(r.script_sha256,registration.worker_sha256);assert.equal(s.stage,'complete');
  assert.equal(r.job.args[r.job.args.indexOf('--parent-plan-sha256')+1],H(planText));
  assert.equal(artifact.name,'q151-extension-'+r.run_id+'-'+r.attempt+'-'+r.case);
  assert.ok(Number.isInteger(artifact.id) && artifact.size_in_bytes>0 && /^sha256:[0-9a-f]{64}$/.test(artifact.digest));
  if(artifact.workflow_run){assert.equal(artifact.workflow_run.head_sha,r.source_sha);assert.equal(artifact.workflow_run.id,+r.run_id);}
  const legacy20=registration.kind==='K20';
  const next=registration.kind==='terminal-radial';
  const angular=registration.kind==='terminal-azimuthal';
  assert.ok(legacy20 || next || angular || registration.kind==='K16','Unregistered Ritz summary family');
  const target=angular?p.fixed_K:legacy20?20:next?p.target_K:16;
  assert.ok([16,20,24].includes(target));
  if(next){assert.equal(s.target_K,target);assert.equal(s.coarse_K,target-4);assert.equal(p.anchor.registered_control.K,target-4);}
  const fineM=angular?p.target_M:8, added=angular?24*target:204;
  if(angular){
    assert.equal(s.schema,'q151-held-fixed-radial-order-azimuthal-comparison-v1');
    assert.equal(s.fixed_K,target);assert.equal(p.anchor.registered_control.K,target);
    const older=p.anchor.registered_control.M;
    assert.ok((older===8 && fineM===12) ||
      (older===12 && fineM===16 && ['K24-M12-terminal-30','K24-M12-terminal-80'].includes(s.parent.kind)) ||
      (older===16 && fineM===20 && ['K24-M16-terminal-30','K24-M16-terminal-80'].includes(s.parent.kind)) ||
      (older===20 && fineM===24 && ['K24-M20-terminal-30','K24-M20-terminal-80'].includes(s.parent.kind)) ||
      (older===24 && fineM===28 && s.parent.kind==='K24-M24-terminal-30'));
    assert.equal(s.coarse_M,older);assert.equal(s.target_M,older+4);assert.equal(s.angular_probe.added_columns,added);
    assert.deepEqual(Object.keys(s.angular_probe.groups).sort(),Array.from({length:4},(_,i)=>String(older+i+1)).sort());
    for(const g of Object.values(s.angular_probe.groups)){
      assert.ok(Number.isFinite(g.signed_at_maximum)&&g.max_abs_natural_metric_normalized_direction===Math.abs(g.signed_at_maximum));
    }
  }
  const allowed=3*(2*fineM+1)*target+9,oldallowed=allowed-added;
  const head=legacy20?'order20_summary.json':'ritz_summary.json';
  const detail=legacy20?'order20_result.json':'ritz_result.json';
  assert.equal(H(headText),r.outputs[head].sha256);
  assert.equal(unescape(encodeURIComponent(headText)).length,r.outputs[head].bytes);
  assert.equal(s.detailed_sha256,r.outputs[detail].sha256);
  const ep=r.outputs[s.endpoint];
  assert.ok(ep && ep.npy_raw_payload_sha256['x.npy']===s.final.x_sha256);
  const registered=legacy20?p.K16:p.anchor;
  if (legacy20) assert.deepEqual(s.parent,p); else assert.deepEqual(s.parent,p.anchor);
  const nesting=legacy20?s.space:s.inclusion;
  assert.equal(nesting.old_allowed,oldallowed);assert.equal(nesting.fine_allowed,allowed);
  assert.equal(nesting.added,added);assert.ok(nesting.old_columns_retained_exact);
  assert.equal(s.spectrum_head.dimension,allowed);
  assert.ok(Math.abs(s.spectrum_head.projected_inf-s.final.projected_inf)<1.e-8);
  const handNames=['drive_torque_Nm','finger_N_0','finger_N_1','membrane_J','bending_J','shell_J',
    'contact_J','total_potential_J','C_over_C0','amplitude_ratio'];
  const faceNames=['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain',
    'surface_most_compressive_strain','surface_most_tensile_strain'];
  const vm=['exterior_von_mises_MPa','interior_von_mises_MPa','surface_von_mises_MPa'];
  const allFace=['membrane_J','bending_J','shell_J',...faceNames];
  const hand=compare(legacy20?s.adjacent:s.quantities_adjacent,handNames);
  const handTable=legacy20?s.adjacent:s.quantities_adjacent;
  const shellHand=compare(handTable,handNames.filter(x=>x!=='contact_J'));
  const area=compare(handTable,['finger_area_mm2_0','finger_area_mm2_1']);
  const indentation=legacy20?null:compare(s.hand_adjacent,['minus_inward_from_fitted_family_mm','plus_inward_from_fitted_family_mm']);
  const material=compare(s.face_adjacent,faceNames);
  const optionalVM=compare(s.face_adjacent,vm);
  const axes={};
  for(const [name,d] of Object.entries(s.face_sampling)) {
    const required=compare(d.items,allFace);
    axes[name]={pass:required.pass,failed:required.failed,zero:required.undefined_fine,
                von_mises:compare(d.items,vm)};
  }
  for(const name of ['radial','angular']) assert.ok(axes[name]);
  let parentPeak=null;
  if(s.parent_face_radial_48_to_96){
    assert.equal(s.parent.kind,'K20-terminal-80');assert.equal(s.coarse_K,20);assert.equal(s.target_K,24);
    const a=s.face_comparison_sampling;
    assert.equal(a.parent_field_sha256,s.parent.x_sha256);
    assert.equal(a.parent_source_summary,s.parent.summary_sha256);
    assert.deepEqual(a.parent_old,[48,512]);assert.deepEqual(a.parent_new,[96,512]);assert.deepEqual(a.fine_final,[96,512]);
    parentPeak=compare(s.parent_face_radial_48_to_96,allFace);
  }
  let parentRead=null;
  if(s.parent_48_to_96_read){
    const r=s.parent_48_to_96_read;
    assert.equal(r.x_sha256,s.parent.x_sha256);
    assert.deepEqual(r.original_grid,[48,512]);assert.deepEqual(r.fine_grid,[96,512]);
    assert.ok(s.face_comparison_sampling.parent_refined_this_job);
    for(const name of allFace)assert.equal(r.fine_envelope[name],s.face_adjacent[name].coarse);
    parentRead={x_sha256:r.x_sha256,original_grid:r.original_grid,fine_grid:r.fine_grid,
      radial:compare(r.same_field_axes.radial.items,allFace),
      angular:compare(r.same_field_axes.angular.items,allFace)};
  }
  let locations=null;
  if(angular&&s.face_comparison_sampling){
    const grid=p.peak_read_grid;
    assert.deepEqual(s.face_comparison_sampling.old,grid);assert.deepEqual(s.face_comparison_sampling.fine,grid);
    assert.equal(s.face_comparison_sampling.old_source,p.anchor.summary_sha256);
    const results={};
    for(const [which,loc,x,mo] of [['coarse',s.parent_peak_locations,s.parent.x_sha256,s.coarse_M],
                                   ['fine',s.current_peak_locations,s.final.x_sha256,s.target_M]]){
      assert.equal(loc.x_sha256,x);assert.equal(loc.K,target);assert.equal(loc.M,mo);
      assert.ok(loc.new_field_integrals===0 && loc.new_equilibria===0 && loc.fingers.length===2);
      const h=loc.signed_principal_extrema, c=loc.controlling, controls={};
      for(const [metric,id] of Object.entries({middle_max_abs_strain:'middle_max_abs',exterior_max_abs_strain:'exterior_max_abs',
          interior_max_abs_strain:'interior_max_abs',surface_most_compressive_strain:'surface_min',surface_most_tensile_strain:'surface_max'})){
        const nearest=[];
        for(const key of c[id]){
          const peak=h[key],observed=metric.includes('_max_abs_')?Math.abs(peak.strain):peak.strain;
          assert.ok(Number.isFinite(observed)&&Math.abs(observed-s.face_adjacent[metric][which])<1.e-13);
          for(const coord of peak.current_midsurface_body_mm) assert.ok(Number.isFinite(coord));
          const distances=Object.values(peak.current_midsurface_chord_to_pressure_peak_mm);
          nearest.push({peak:key,chart:peak.chart,side:peak.side,q:peak.q,u_rad:peak.u_rad,
                 strain:peak.strain,body_mm:peak.current_midsurface_body_mm,nearest_pressure_peak_mm:distances.length?Math.min(...distances):null});
        }
        assert.ok(nearest.length);controls[metric]=nearest;
      }
      results[which]={x_sha256:x,M:mo,controls,pads:loc.fingers};
    }
    locations={matched_grid:grid,...results};
  }
  if(angular&&s.coarse_M>=12){
    const refs=s.terminal_arrays;
    for(const key of ['A','W','H0'])assert.equal(s.target_frame_identity[key+'_sha256'],
          key==='A'?refs.files.A.raw_sha256:refs[key+'_sha256']);
    assert.equal(s.target_frame_identity.W_sha256,s.inclusion.fine_W_sha256);
  }
  const src={};
  for (const [name,k] of Object.entries(legacy20?s.independent_source:s.source_axes)){
    const table=legacy20?k.quantities:k.physics;
    const items=compare(table,[...handNames.filter(x=>x!=='contact_J'),...faceNames]);
    const penalty=compare(table,['contact_J']);
    src[name]={projected_inf:k.projected_inf,stationary:k.stationary,pass:items.pass,contact_penalty_relative:penalty.items.contact_J.relative_to_fine,
          failed:items.failed,undefined_fine:items.undefined_fine};
  }
  for(const name of ['g3t512','g5t256']) assert.ok(src[name]);
  const refine=legacy20?s.K20_contact_probe_refinement:s.spectrum_refinement;
  const refined=refine?.final_classification;
  const positive=(s.spectrum_head.classification==='resolved_positive'&&s.spectrum_head.active_side_lowest>s.spectrum_head.tolerance) ||
      (s.spectrum_head.classification==='inconclusive_active_set_switch_at_probe' &&
       ['resolved_positive_at_refined_same_field_probes','resolved_positive_by_same_field_common_lower_bound'].includes(refined)
       && refine.lower_bound>s.spectrum_head.tolerance);
  const stationary=s.final.proper_pose && s.final.constraint_residual<1.e-7 && s.final.projected_inf<=2.e-5;
  const pass=stationary&&positive&&shellHand.pass&&material.pass&&(!parentRead||(parentRead.radial.pass&&parentRead.angular.pass))&&(parentPeak===null||parentPeak.pass)&&Object.values(axes).every(v=>v.pass)&&
    Object.values(src).every(v=>v.stationary&&v.projected_inf<=2.e-5&&v.pass);
  return {schema:angular?'q151-held-azimuthal-ritz-physical-balance-reception-v1':'q151-held-radial-ritz-physical-balance-reception-v1',source:{run:r.run_id,case:r.case,
     source_sha:r.source_sha,job:registration.job,worker_sha256:r.script_sha256,official_sha256:H(runText),
     summary_sha256:r.outputs[head].sha256,detailed_sha256:r.outputs[detail].sha256,plan_sha256:H(planText),
     artifact_id:artifact.id,zip_bytes:artifact.size_in_bytes,zip_sha256:artifact.digest.slice(7)},
     source_endpoint:registered.endpoint,source_x:registered.x_sha256,endpoint:s.endpoint,endpoint_sha256:ep.sha256,
     end_x:s.final.x_sha256,target_K:target,old_K:angular?target:target-4,old_allowed:oldallowed,allowed,
     ...(angular?{old_M:s.coarse_M,target_M:fineM,added_directions:added,angular_probe:s.angular_probe}: {all_204_new:true}),
     native_frame:nesting,initial:s.initial,final:s.final,full_source_stationary:stationary,
     space_hand_energy_and_shape_including_contact_penalty:hand,space_hand_shell_energy_and_shape:shellHand,
     ...(locations?{matched_material_peak_and_pad_positions:locations}:{}),...(parentRead?{parent_finer_peak_read:parentRead}:{}),discrete_contact_coverage:area,local_indentation_adjacent:indentation,space_global_strains:material,additional_von_mises:optionalVM,
     same_field_peak_axes:axes,...(parentPeak===null?{}:{parent_surface_sampling_48_to_96:parentPeak,matched_surface_readback:s.face_comparison_sampling}),
     separate_source_axes:src,original_full_tangent:s.spectrum_head,
     refined_same_field_if_needed:refine??null,finite_model_stability_resolved_positive:positive,
     original_parent_stability:legacy20?s.signed_K16_spectrum:s.old_spectrum,
     parent_refinement_if_needed:s.K16_contact_probe_refinement??null,
     time_s:legacy20?s.timing_seconds:s.timing_s,
     actual_finger_quantities:legacy20?s.local_indentation:s.hand_adjacent,
     shell_force_torque_shape_and_strain_scope_pass:pass,
     shell_force_torque_shape_strain_and_indentation_scope_pass:indentation==null?null:pass&&indentation.pass,
     coverage_scope_pass:area.pass,
     scope:'One registered loading point and branch. Other load angles, thicknesses, release conditions, phase spaces and temporal step sizes keep their separate checks.'};
}

const [base,bindingFile,jobID,output]=process.argv.slice(2);
if(!base || !bindingFile || !output || !/^\d+$/.test(jobID)) throw Error('Expected engineering directory, next parent plan, official job ID and receipt output file');
const read=path=>readFileSync(join(base,path),'utf8');
const anchor=JSON.parse(read(bindingFile)).anchor;
const official=read(anchor.receipt_path), reg=JSON.parse(official);
const result=read(dirname(anchor.receipt_path)+'/output/'+anchor.summary_member);
if(H(official)!==anchor.receipt_sha256 || H(result)!==anchor.summary_sha256) throw Error('Unexpected registered source');
const src=reg.job.args[reg.job.args.indexOf('--parent-plan')+1];
if(!/^\{task\}\/parameters\/[A-Za-z0-9_\-.]+\.json$/.test(src)) throw Error('Unknown original mechanical parameter path');
const plan=read(src.slice(7));
const registration={run:Number(anchor.run),source:anchor.source_sha,case:anchor.case,job:Number(jobID),worker_sha256:anchor.producer_sha256,kind:'terminal-azimuthal'};
const artifact={id:anchor.artifact_id,name:'q151-extension-'+anchor.run+'-'+reg.attempt+'-'+anchor.case,
    size_in_bytes:anchor.zip_bytes,digest:'sha256:'+anchor.zip_sha256,workflow_run:{id:Number(anchor.run),head_sha:anchor.source_sha}};
const merged=receive(official,result,plan,artifact,registration);
writeFileSync(output,JSON.stringify(merged,null,2)+'\n');
