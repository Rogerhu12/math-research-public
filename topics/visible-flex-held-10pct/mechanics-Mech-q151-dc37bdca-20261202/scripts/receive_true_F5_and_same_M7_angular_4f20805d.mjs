import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';

const [request,base,jsonPath,csvPath]=process.argv.slice(2);
function check(ok,message){if(!ok)throw new Error(message)}
const sha=bytes=>createHash('sha256').update(bytes).digest('hex');
const hashRE=/^[a-f0-9]{64}$/;
function signed(name,digest){
  const bytes=readFileSync(join(base,name));
  check(hashRE.test(digest)&&sha(bytes)===digest,'Mismatched file '+name);
  return JSON.parse(bytes);
}
function same(a,b){return a===b||(Number.isFinite(a)&&Number.isFinite(b)&&Math.abs(a-b)<=1e-12*Math.max(1e-28,Math.abs(a),Math.abs(b)))}
function comparison(lo,hi,document,format){
  const [a,b,k,v,f]=format;
  const diff=Math.abs(hi-lo),relative=hi===0?null:diff/Math.abs(hi);
  check(Number.isFinite(lo)&&Number.isFinite(hi)&&same(lo,document[a])&&same(hi,document[b])&&same(diff,document[k])&&
      same(relative,document[v])&&(relative===null||document[f]===(relative<=.02)),'Inconsistent physical observable or fine denominator');
  return {coarse:lo,fine:hi,absdiff:diff,relative_to_abs_fine:relative,within_2pct:relative===null?null:relative<=.02};
}
const radial=['coarse','fine','absolute_difference','relative_to_abs_fine','passes_fine_2pct'];
const angle=['original_128','combined_256','absolute_difference','relative_to_abs_256','adjacent_2pct'];
const metrics=['total_J','membrane_J','bending_J','C_mm','torque_Nm','S_constraint_reaction_N','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
const surface=d=>({...d,maximum_surface_abs:Math.max(d.quadrature_exterior_abs,d.quadrature_interior_abs)});
const requestDoc=JSON.parse(readFileSync(request));
const rows=[],data=[];
for(const v of requestDoc.producers){
  const manifest=signed(v.path+'/run.json',v.run_sha256),members=manifest.outputs;
  check(Number(manifest.run_id)===Number(v.run)&&manifest.attempt==='1'&&manifest.case===v.case&&manifest.solver_step==='success'&&
     manifest.source_sha===v.source_revision&&manifest.script_sha256===v.script_sha256,'Physical producer differs');
  const member=n=>signed(v.path+'/output/'+n,members[n].sha256);
  const argv=manifest.job.args,plan=signed(argv[argv.indexOf('--plan')+1].replace('{task}/',''),argv[argv.indexOf('--plan-sha')+1]);
  const ident=member('source.json'), summary=member(requestDoc.operation==='one_F5'?'pilot_summary.json':'summary.json');
  check(ident.contract===summary.contract&&summary.complete,'Incomplete producer');
  if(requestDoc.operation==='one_F5'){
    check(ident.parameter_sha256===argv[argv.indexOf('--plan-sha')+1]&&ident.old_dimension===2985&&ident.new_dimension===2986&&
       ident.old_trial_columns_unchanged&&summary.requested===Object.keys(summary.states).length&&
       !summary.full_phase_histories_complete&&!summary.new_phase_density_axis_converged,'Different trial or controls');
    for(const c of plan.cases){
      const state=summary.states[c.label],d=member(state.result),f=d.field;
      check(d.contract===ident.contract&&members[state.result].sha256===state.result_sha256&&d.label===c.label&&d.size===c.size&&
          d.h_mm===c.h_mm&&d.scale===c.scale&&d.degree===5&&d.control.target_mm===null&&d.n_coeff===2986&&d.G3_status==='G3_assessed'&&
          d.source_history_kind===c.kind&&d.source_stationarity_both&&state.source_stationarity_both&&state.field.x_sha256===f.x_sha256&&
          members[f.member].sha256===f.npz_sha256&&members[f.member].npy_raw_payload_sha256['x.npy']===f.x_sha256,'Different signed pilot field');
      const reference=d.new_source_natural_direction,ref=member('phase_reference_h'+c.h_mm+'.json');
      check(reference.complete_reference_sha256===ref.complete_reference_sha256&&ref.identified&&!ref.previous_L2_matrix_reassembled&&
         ref.new_natural_columns===1&&ref.complete_source_HVPs.length===2&&members[ref.border_member].sha256===ref.border_sha256&&
         ref.complete_source_HVPs.every(h=>h.source_blocks===328&&members[h.stored_member].sha256===h.stored_npz_sha256),'Natural border differs');
      const rep=d.retained_physical_field_audit.chart_checks;
      const jet=Math.max(...rep.flatMap(t=>[...t.true_F5_by_jet,...t.old_parent_by_jet]));
      check(jet<1e-7&&rep.filter(t=>t.sample==='fixed_polar_markers').length===2,'Carrier sample audit differs');
      const forces={};
      for(const name of ['G3','G5']){
        const g=d[name],a=d[name+'_force'];
        check(g.stationarity_pass&&g.constraint_pose_pass&&g.stationarity_gate===2e-5&&g.projected_inf<=2e-5&&
            g.old_L1_reference_projected_inf<=2e-5&&a.x_sha256===f.x_sha256&&members[a.member].sha256===a.npz_sha256&&
            members[a.member].npy_raw_payload_sha256['g.npy']===a.g_payload_sha256,'Source variation differs');
        forces[name]=a;
      }
      const pilotC=surface(d.G3),pilotF=surface(d.G5),all={};
      for(const key of metrics)all[key]=comparison(pilotC[key],pilotF[key],d.source_quadrature.all_observables[key],radial);
      let oldValues=null;
      if(c.kind==='actual_L2_5_source_extension'){
        const old=plan.actual_H060_phase5,[run,att,caseName]=old.producer.split('/');
        const t='results/runs/'+run+'/extension-'+att+'-'+caseName+'/output/';
        const prior=signed(t+old.document,old.document_sha256);
        check(prior.field.x_sha256===old.field.x_sha256&&old.field.x_sha256===d.actual_previous_parent.field.x_sha256&&
              d.actual_previous_parent.source_document_sha256===old.document_sha256&&prior.L2_source_qualified,'Unknown legacy branch');
        oldValues={};
        for(const key of metrics)oldValues[key]=comparison(surface(prior.G5)[key],pilotF[key],d.displacement_F15_to_one_exact_F5.all_observables[key],radial);
      }else{
        check(d.actual_previous_parent.field.analytic_undeformed_A&&d.actual_previous_parent.field.natural_energy_J===0&&
              d.new_control_step_started_at_A&&d.displacement_F15_to_one_exact_F5===null,'Unknown first phase parent');
      }
      const gpass=Object.values(all).every(t=>t.within_2pct===true);
      check(gpass===d.source_quadrature.energy_force_amplitude_2pct&&d.source_quadrature.membrane_and_cross_surface_peak_2pct&&
        Object.values(d.source_quadrature.each_physical_face_2pct).every(Boolean),'Inconsistent radial qualification');
      data.push({label:c.label,point_sha256:state.result_sha256,body:c.size,thickness_mm:c.h_mm,source_history:d.source_history_kind,field:f,
        actual_source_parent:d.actual_previous_parent,full_G3_inf:pilotC.projected_inf,full_G5_inf:pilotF.projected_inf,
        retained_G3_inf:pilotC.old_L1_reference_projected_inf,retained_G5_inf:pilotF.old_L1_reference_projected_inf,
        registered_B_mm:pilotF.B_registered_rms_mm,original_material_rings_q:d.material_ring_q,actual_source_forces:forces,
        same_space_G3_G5:all,legacy_F15_to_one_F5_same_5deg:oldValues,source_observables_2pct:gpass,maximum_sixjet_relative:jet,
        new_complete_G3_HVP_counts:ref.complete_source_HVPs.map(t=>t.source_blocks),old_metric_reassembled:false,new_natural_columns:1,
        complete_reference_sha256:ref.complete_reference_sha256,full_phase_cycle_complete:d.full_phase_cycle_complete,
        phase_density_qualified:d.phase_density_convergence_complete,deformed_stability_assessed:d.complete_deformed_stability_classification});
      for(const [kind,part] of [['source_G3_G5',all],['legacy_F15_to_one_F5',oldValues]])if(part)for(const [key,a]of Object.entries(part))
        rows.push([c.label,kind,key,a.coarse,a.fine,a.absdiff,a.relative_to_abs_fine,a.within_2pct]);
    }
  }else{
    check(requestDoc.operation==='M7_angular'&&ident.same_x_only&&ident.old_even_integrals_repeated===false&&ident.complete_natural_matrix_restored_not_reassembled&&
      ident.plan_sha256===argv[argv.indexOf('--plan-sha')+1]&&Object.keys(summary.fields).length===3,'Different material-angle experiment');
    for(const name of plan.cases){
      const s=summary.fields[name],d=member(s.path),b=d.odd_128_receipt,f=d.arrays,coef=name==='full90'?5055:4695;
      const stored=members['points/'+name+'/'+f.file];
      check(members[s.path].sha256===s.sha256&&s.complete&&d.complete&&d.case===name&&d.x_sha256===s.x_sha256&&
        d.x_sha256===d.source_field.x_sha256&&d.x_sha256===f.x_sha256&&d.x_sha256===stored.npy_raw_payload_sha256['x.npy']&&
        b.physical_field_sha256===f.x_sha256&&b.completed_blocks===556&&b.dimension===coef&&b.source_identity===d.identity&&
        members[b.index].sha256===b.index_sha256&&stored.sha256===f.sha256,'Different source field or angular bank');
      for(const k of ['original_128','odd_128','combined_256'])check(stored.npy_raw_payload_sha256[k+'_gradient.npy']===f[k+'_gradient_sha256'],'Gradient archive does not match '+k);
      const even=d.original_128.source_observables,odd=d.odd_128_observables,joined=d.combined_256.source_observables,result={};
      const ekeys=['energy_J','membrane_J','bending_J'];
      for(const [k,z]of Object.entries(d.observable_comparisons)){
        const expected=ekeys.includes(k)?(even[k]+odd[k])/2:Math.max(even[k],odd[k]);
        check(same(joined[k],expected),'Incorrect angular energy or peak union '+k);
        result[k]=comparison(even[k],joined[k],z,angle);
      }
      check(same(joined.min_area_ratio,Math.min(even.min_area_ratio,odd.min_area_ratio)),'Incorrect minimum area');
      for(const [k,z]of Object.entries(d.reaction_comparisons))result[k]=comparison(d.original_128[k],d.combined_256[k],z,angle);
      for(const k of ['original_128','combined_256']){
        const m=d[k];check(m.complete_and_retained_stationary&&m.stationarity_gate===2e-5&&m.projected_inf<=2e-5&&m.retained_M5_projected_inf<=2e-5&&
                              m.constraint_pose_pass,'Failed source stationarity or control');
      }
      check(d.energy_and_gradient_angular_axis_qualified&&s.energy_and_gradient_angular_axis_qualified&&
        [d.new_equilibria,d.new_even_128_integrations,d.new_natural_H_integrations,d.new_deformed_H_integrations,d.new_deformed_spectra].every(x=>x===0)&&
        !d.stability_classification_inferred_from_this_read,'Incorrect stability or integration scope');
      data.push({name,physical_coordinates:coef,source_point_sha256:s.sha256,original_field:d.source_field,control:d.control,
        original_128_full_inf:d.original_128.projected_inf,original_128_retained_inf:d.original_128.retained_M5_projected_inf,
        combined_256_full_inf:d.combined_256.projected_inf,combined_256_retained_inf:d.combined_256.retained_M5_projected_inf,
        actual_projected_gradient_increment:d.actual_128_to256_gradient_increment,source_observables_and_reactions:result,
        new_odd_blocks:b.completed_blocks,first_variation_archive:f,same_field_angular_observables_all_2pct:Object.values(result).every(x=>x.within_2pct===true),
        new_deformed_Hessians:0,new_equilibria:0,stability_transferred:false});
      for(const [k,a]of Object.entries(result))rows.push([name,'G5_128_to_256',k,a.coarse,a.fine,a.absdiff,a.relative_to_abs_fine,a.within_2pct]);
    }
  }
}
check(data.length===requestDoc.expected_points,'Wrong physical field count');
const csv=['field,comparison,metric,coarse,fine,absolute_difference,relative_to_abs_fine,within_2pct',...rows.map(a=>a.join(','))].join('\n')+'\n';
writeFileSync(jsonPath,JSON.stringify({operation:requestDoc.operation,producers:requestDoc.producers,observed_fields:data,
  table_sha256:sha(csv),binary_state_payloads_independently_reopened:false},null,2)+'\n');
writeFileSync(csvPath,csv);
