import assertNative from 'node:assert/strict';
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const H=s=>createHash('sha256').update(s).digest('hex');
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

function receive(runText,headText,oppositeText,planText,artifact,registration){
 const r=JSON.parse(runText),s=JSON.parse(headText),p=JSON.parse(planText);
 assert.equal(r.run_id,String(registration.run));assert.equal(r.case,registration.case);assert.equal(r.source_sha,registration.source);
 assert.equal(r.script_sha256,registration.worker_sha256);assert.equal(r.solver_step,'success');assert.equal(s.stage,'complete');
 assert.equal(s.producer_sha256,r.script_sha256);assert.equal(s.plan_sha256,H(planText));
 assert.equal(r.job.args[r.job.args.indexOf('--plan-sha256')+1],H(planText));
 assert.equal(artifact.workflow_run.id,+r.run_id);assert.equal(artifact.workflow_run.head_sha,r.source_sha);
 assert.equal(H(headText),r.outputs['ritz_summary.json'].sha256);assert.equal(s.detailed_sha256,r.outputs['ritz_result.json'].sha256);
 assert.equal(s.spectrum_sha256,r.outputs['current_soft_spectrum.json'].sha256);
 assert.deepEqual(s.parent,p.anchor);const n=p.old_full_allowed,m=p.target_full_allowed,shell=m+4;
 assert.equal(n,51*p.old_K+11);assert.equal(m,51*p.target_K+11);assert.equal(p.target_K-p.old_K,4);assert.deepEqual([s.old_K,s.target_K,s.fixed_M,s.old_full_allowed,s.fine_full_allowed],[p.old_K,p.target_K,8,n,m]);
 assert.deepEqual([s.inclusion.old_allowed,s.inclusion.fine_allowed,s.inclusion.added,s.inclusion.old_columns_retained_exact],[n-2,m-2,204,true]);
 assert.deepEqual(s.retained_full_gradient_indices,{old_shell_half_open:[0,n-2],old_plus_and_minus_fingers:[m-2,m-1]});
 assert.equal(s.spectrum_head.dimension,m);assert.ok(Math.abs(s.final.projected_inf-s.spectrum_head.projected_inf)<1e-8);
 const last=r.outputs[s.endpoint];assert.equal(last.npy_raw_payload_sha256['x.npy'],s.final.x_sha256);assert.equal(last.npy_raw_payload_sha256['d.npy'],s.final.d_sha256);
 const files=s.terminal_arrays.files;for(const [n,d] of Object.entries({shell_gradient:shell,contact_gradient:shell,contact_travel_gradient:2,spring_gradient:2,projected_total:m})){
    assert.deepEqual(files[n].shape,[d]);assert.equal(r.outputs[files[n].path].sha256,files[n].npz_sha256);
    assert.equal(r.outputs[files[n].path].npy_raw_payload_sha256['values.npy'],files[n].raw_sha256);}
 assert.equal(files.spring_gradient.raw_sha256,s.final.d_sha256);assert.equal(s.finger_stiffness_N_per_mm,1);
 assert.equal(s.target_frame_identity.W_sha256,s.inclusion.fine_W_sha256);assert.equal(s.target_frame_identity.H0_sha256,s.terminal_arrays.H0_sha256);
 assert.ok(Math.abs(s.final.finger_J-.5*s.final.finger_travel_mm.reduce((a,x)=>a+x*x,0)/1000)<2e-12);
 assert.ok(Math.abs(s.final.total_potential_J-s.final.finger_J-s.final.contact_J-s.final.membrane_J-s.final.bending_J)<2e-12);
 const hand=['drive_torque_Nm','finger_N_0','finger_N_1','finger_J','plus_travel_mm','minus_travel_mm',
            'membrane_J','bending_J','shell_J','total_potential_J','C_over_C0','amplitude_ratio'];
 const face=['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain'];
 const needed=['membrane_J','bending_J','shell_J',...face];
 const h=compare(s.quantities_adjacent,hand),f=compare(s.face_adjacent,face),ind=compare(s.hand_adjacent,['plus_inward_from_fitted_family_mm','minus_inward_from_fitted_family_mm']);
 const source={},sampling={};
 for(const k of ['g3t512','g5t256']){const v=s.source_axes[k]; source[k]={projected_inf:v.projected_inf,stationary:v.stationary,
      values:compare(v.physics,[...hand,...face])};}
 for(const k of ['radial','angular'])sampling[k]=compare(s.face_sampling[k].items,needed);
 const stationary=s.final.proper_pose&&s.final.constraint_residual<1e-7&&s.final.projected_inf<=2e-5;
 const positive=s.spectrum_head.classification==='resolved_positive'&&s.spectrum_head.active_side_lowest>s.spectrum_head.tolerance;
 const axes=stationary&&positive&&Object.values(source).every(q=>q.stationary&&q.projected_inf<=2e-5&&q.values.pass)&&Object.values(sampling).every(v=>v.pass);
 const opposite=JSON.parse(oppositeText);assert.equal(H(oppositeText),r.outputs["same_shell_opposite_control.json"].sha256);assert.equal(H(oppositeText),s.opposite_control.signed_details_sha256);for(const [k,value] of Object.entries(s.opposite_control)){if(k!=="signed_details_sha256")assert.deepEqual(opposite[k],value);}
 const rawOpposite=s.opposite_control??null,fp=s.final.finger_travel_mm,ff=s.final.finger_N;
 if(rawOpposite?.qualified_virtual_positive_finite_equilibrium){
    assert.equal(rawOpposite.actual_opposite_history_propagated,false);assert.equal(rawOpposite.active_set_symmetric_difference_after_label_swap,0);
    assert.ok(rawOpposite.new_stationary_proper&&rawOpposite.virtual_full_gradient_inf<=2e-5&&rawOpposite.minimum_eigenvalue_lower_from_full_current_source>s.spectrum_head.tolerance);}
 return {schema:'q151-actual-270-compliant-source-radial-neighbor-reception-v2',source:{run:r.run_id,case:r.case,source_sha:r.source_sha,job:registration.job,
       official_sha256:H(runText),worker_sha256:r.script_sha256,summary_sha256:H(headText),detailed_sha256:s.detailed_sha256,
       parent_plan_sha256:H(planText),archive_id:artifact.id,archive_bytes:artifact.size_in_bytes,archive_sha256:artifact.digest.slice(7)},
    source_parent:p.anchor,terminal:{endpoint:s.endpoint,endpoint_sha256:last.sha256,x_sha256:s.final.x_sha256,d_sha256:s.final.d_sha256},
    old_complete_dimension:n,new_complete_dimension:m,nesting:s.inclusion,spring_gradient_index_transfer:s.retained_full_gradient_indices,
    initial:s.initial,final:s.final,physical_hand_and_shape:h,physical_surface:f,phase_only_normal_offset:ind,
    discrete_coverage:compare(s.quantities_adjacent,['finger_area_mm2_0','finger_area_mm2_1']),
    penalty_energy:compare(s.quantities_adjacent,['contact_J']),same_field_source_axes:source,same_field_face_axes:sampling,
    terminal_shell_and_finger_stationary:stationary,measured_spectrum:s.spectrum_head,positive_current_discrete_minimum:positive,
    label_exchange_at_virtual_90:rawOpposite,signed_exchanged_control_comparison:opposite,
    near_zero_control_torque:{...h.items.drive_torque_Nm,scope:'Raw relative error is retained. Both torque magnitudes and their absolute difference are given in Nm.'},actual_force_minus_spring_N:ff.map((v,i)=>v-fp[i]),actual_hand_geometry:s.current_hand,
    full_hand_shape_and_required_surface_scope:h.pass&&f.pass&&axes,timings_seconds:s.timing_s,
    scope:'One increasing 270-degree compliant-finger equilibrium on each radial space. The normal phase-family offset includes distributed narrowing. The 90-degree exchanged configuration, if checked, is a virtual same-field evaluation; no independent 90-degree history is transferred.'};}

// Inputs are the official small run, radial summary, opposite-control, producer plan, artifact API record, registration and output path.
const args=process.argv.slice(2);assertNative.equal(args.length,7);
const [run,head,opposite,plan,art,reg]=args.slice(0,6).map(f=>readFileSync(f,'utf8'));
writeFileSync(args[6],JSON.stringify(receive(run,head,opposite,plan,JSON.parse(art),JSON.parse(reg)),null,2)+'\n');
