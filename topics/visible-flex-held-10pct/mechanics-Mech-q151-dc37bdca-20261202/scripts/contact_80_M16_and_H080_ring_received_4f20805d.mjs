/** Rebuild the signed 80-degree K24/M16 receipt and the independent outer-skin material-ring receipt. */
import { createHash } from 'node:crypto';
import { readFileSync, mkdirSync, writeFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
const H = value => createHash('sha256').update(value,'utf8').digest('hex');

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
      (older===16 && fineM===20 && s.parent.kind==='K24-M16-terminal-30'));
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
  const pass=stationary&&positive&&shellHand.pass&&material.pass&&(parentPeak===null||parentPeak.pass)&&Object.values(axes).every(v=>v.pass)&&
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
     ...(locations?{matched_material_peak_and_pad_positions:locations}:{}),discrete_contact_coverage:area,local_indentation_adjacent:indentation,space_global_strains:material,additional_von_mises:optionalVM,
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


function receiveRing(runText,ringText,planText,artifact,registration){
 const r=JSON.parse(runText),s=JSON.parse(ringText),p=JSON.parse(planText);
 const eq=(v,w,label)=>{if(v!==w)throw Error(label)};
 const near=(a,b,tol=2e-11)=>Number.isFinite(a)&&Number.isFinite(b)&&Math.abs(a-b)<=tol*Math.max(1,Math.abs(a),Math.abs(b));
 const must=(v,label)=>{if(!v)throw Error(label)};
 eq(r.run_id,String(registration.run),'different run');eq(r.source_sha,registration.source,'different source');eq(r.case,registration.case,'different case');
 eq(artifact.workflow_run.id,Number(r.run_id),'different artifact run');eq(artifact.workflow_run.head_sha,r.source_sha,'different artifact head');
 const base='held_h080cf_ring/';const file=base+'material_ring_local_residual.json';
 eq(r.outputs[file].sha256,H(ringText),'different performed ring analysis');
 eq(s.schema,'q151-held-outer-skin-background-residual-at-actual-pressure-peaks-v1','different reading type');
 eq(s.plan_sha256,H(planText),'different selection');
 eq(s.producer_sha256,registration.reader_sha256,'different geometric reading kernel');
 eq(s.source.endpoint_sha256,p.source.endpoint_sha256,'different equilibrium x');eq(s.source.x_sha256,p.source.x_sha256,'different coefficients');
 eq(s.source.d_sha256,p.source.d_sha256,'different finger travel');eq(s.new_equilibria,0,'extra equilibrium');eq(s.new_source_integrals,0,'extra physical integral');
 const names=['all_ring_m2','outside_both_active_pads_m2','all_ring_m4','outside_both_active_pads_m4'];
 const fingers={};
 for(const name of ['plus','minus']){
   const rr=s.readings[name],tab={};
   for(const n of p.sample_angular_nodes){
      const q=rr.ring_levels[n];eq(q.angular_nodes,n,'different material arc');
      for(const scheme of names){const fit=q.fits[scheme];
        must(near(fit.background_inward_mm+fit.residual_inward_mm,rr.phase_family_inward_mm),'offset does not decompose');
        must(near(fit.background_inward_mm,fit.harmonic_contributions_at_pressure_peak_mm.reduce((a,b)=>a+b,0)),'harmonic sensor sum');
        must(fit.coefficients_mm.length===2*fit.background_harmonic_order+1,'wrong harmonic fit order');
        if(n===p.sample_angular_nodes[p.sample_angular_nodes.length-1])tab[scheme]={
           used_material_nodes:fit.retained_nodes,low_harmonic_background_mm:fit.background_inward_mm,
           residual_inward_mm:fit.residual_inward_mm,fit_rms_mm:fit.rms_of_fit_on_retained_arc_mm,
           harmonic_contributions_at_peak_mm:fit.harmonic_contributions_at_pressure_peak_mm,
           fraction_of_phase_only_offset:rr.phase_family_inward_mm===0?null:fit.residual_inward_mm/rr.phase_family_inward_mm};}
   }
   for(let j=1;j<p.sample_angular_nodes.length;j++){
      const a=p.sample_angular_nodes[j-1],b=p.sample_angular_nodes[j];
      for(const scheme of names){const l=rr.ring_levels[a].fits[scheme].residual_inward_mm,h=rr.ring_levels[b].fits[scheme].residual_inward_mm;
        const rel=h===0?null:Math.abs(l-h)/Math.abs(h);const recorded=rr.adjacent_ring_quadrature[a+'_to_'+b][scheme];
        must(near(recorded.absolute_difference_mm,Math.abs(l-h))&&(rel===null?recorded.relative_to_fine===null:near(rel,recorded.relative_to_fine)),'incorrect fine residual comparator');}}
   fingers[name]={actual_peak_material:rr.pressure_peak_material,phase_only_inward_mm:rr.phase_family_inward_mm,
      final_actual_pad_penetration_mm:rr.peak_overlap_mm,current_outer_body_mm:rr.current_outer_body_mm,
      fitted_backgrounds:tab,angular_quadrature_at_fixed_state:rr.adjacent_ring_quadrature};
 }
 let figure=null;
 if(s.plot&&s.plot.file){const f=base+s.plot.file;eq(r.outputs[f].sha256,s.plot.sha256,'wrong signed PNG');eq(r.outputs[f].bytes,s.plot.bytes,'wrong PNG bytes');
     eq(s.plot.source,p.plotter_sha256,'different plotter');figure={official_member:f,sha256:s.plot.sha256,bytes:s.plot.bytes,angular_nodes:s.plot.displayed_angular_nodes};}
 return {schema:'q151-actual-outer-ring-residual-reception-v1',source:{run:r.run_id,case:r.case,source_sha:r.source_sha,run_receipt_sha256:H(runText),
    ring_member:file,ring_sha256:H(ringText),artifact_id:artifact.id,zip_sha256:artifact.digest.slice(7),zip_bytes:artifact.size_in_bytes,
    ring_plan_sha256:H(planText),reader_sha256:s.producer_sha256},physical_parent:p.source,
    figure,figure_stage:s.plot,source_solves:0,source_integrals:0,fitted_phase_deg:s.fitted_phase_deg,
    phase_only_family_full_shape_rms_mm:s.fitted_family_global_rms_mm,true_two_component_amplitude_ratio:s.two_component_amplitude_ratio,
    two_independent_spring_travels_mm:s.independent_finger_travel_mm,sphere_centers_body_mm:s.center_positions_body_mm,
    fingers,interpretation:s.interpretation};}

const base=process.argv[2] || dirname(dirname(fileURLToPath(import.meta.url)));
const output=process.argv[3];
if (!output) throw Error('Usage: node contact_80_M16_and_H080_ring_received_4f20805d.mjs <engineering-directory> <output-directory>');
const read=path=>readFileSync(join(base,path),'utf8');
const binding=JSON.parse(read('parameters/contact_F15_80deg_K24_M16_M20_4f20805d.json')).anchor;
if(binding.artifact_id!==15755651309 || binding.zip_sha256!=='88308be64ff048b16fac4b11c25a3d8696b83e98ad9ade14bb0869a57c41e402') throw Error('Different registered physical artifact');
const run=read(binding.receipt_path),root=dirname(binding.receipt_path);
const angular=read(root+'/output/ritz_summary.json');
if(H(run)!==binding.receipt_sha256 || H(angular)!==binding.summary_sha256) throw Error('Different official source files');
const previous=read('parameters/contact_F15_80deg_K24_M12_M16_4f20805d.json');
const ring=read(root+'/output/held_h080cf_ring/material_ring_local_residual.json');
const ringPlan=read('parameters/contact_H080_actual_outer_skin_ring_4f20805d.json');
const status=JSON.parse(read(root+'/output/held_h080cf_ring/independent_stage.json'));
if(status.completed!==true || status.returncode!==0 || status.new_equilibria!==0) throw Error('The independent outer-skin reading did not complete');
const reg={run:Number(binding.run),source:binding.source_sha,case:binding.case,job:144408446844,worker_sha256:binding.producer_sha256,kind:'terminal-azimuthal'};
const artifact={id:binding.artifact_id,name:'q151-extension-'+binding.run+'-1-'+binding.case,size_in_bytes:binding.zip_bytes,digest:'sha256:'+binding.zip_sha256,
                workflow_run:{id:Number(binding.run),head_sha:binding.source_sha}};
const a=receive(run,angular,previous,artifact,reg);
const b=receiveRing(run,ring,ringPlan,artifact,{...reg,reader_sha256:'ff836c8ad5dff3b7f781e894482aea15d5a395bddb1f54e4192c16624b1ab5cd'});
mkdirSync(output,{recursive:true});
for(const [name,result] of [['contact_F15_80deg_K24_M16_received_4f20805d.json',a],
    ['contact_H080_outer_skin_ring_received_4f20805d.json',b]]) writeFileSync(join(output,name),JSON.stringify(result,null,2)+'\n');
