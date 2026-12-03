import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {dirname,join,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

function receive(inputs,hash){
  const check=(v,e)=>{if(!v)throw Error(e);};
  const [rs,ps,os,ns]=inputs;
  const docs=inputs.map(JSON.parse),[run,p,...details]=docs;
  const paths=['physical_comparison.json','dense_old/result.json','dense_richer/result.json'];
  for(const [i,k] of paths.entries())check(run.outputs[k].sha256===hash(inputs[i+1]),'Different signed member '+k);
  check(run.run_id==='47024586442'&&run.source_sha==='61d215769cadac16357d101d06b05bf7d8a561ed'&&p.both_stationary&&
    p.physically_corrected_states===2&&p.complete_source_representation_gate===false,'Unexpected signed source');
  const diff=(c,f)=>({old:c,rich:f,absolute:Math.abs(f-c),relative_to_rich:f===0?null:Math.abs(f-c)/Math.abs(f)});
  const dsum=(c,f)=>({native:c,fine:f,absolute:Math.abs(f-c),relative_to_fine:f===0?null:Math.abs(f-c)/Math.abs(f)});
  const resolved={schema:'q151-common-201-290-held-F5-receipt-v1',run:run.run_id,case:run.case,source:run.source_sha,
    official_sha256:hash(rs),artifact_id:15696220296,github_zip_sha256:'ed1862898c7c9df24a2965559a3e068e3743a2a3df741dcd51c89979b6dafb52',
    sha256:Object.fromEntries(paths.map((s,i)=>[s,hash(inputs[i+1])])),original_F5_parent:p.source_artifact,
    original_F5_x_sha256:p.source_x_sha256,selected_physics:p.selected_physics,
    independent_richer_directions:p.retained_source_count,native_rank:p.native_space_check.numerical_rank,
    full_phase_source_representation_pass:p.complete_source_representation_gate,
    headline_old_to_rich:p.old_to_rich,space_comparison_same_48x512:{},region_failures_same_48x512:{},models:{}};
  const endpoint=details.map(d=>d.independent_shell.outputs[3]);
  const scale=v=>v.relative_to_rich!==null&&v.relative_to_rich<=.02;
  for(const k of ['membrane_J','bending_J','shell_J',...Object.keys(endpoint[0].extrema)]){
    const [l,r]=endpoint.map(d=>k.endsWith('_J')?d[k]:d.extrema[k].strain);
    resolved.space_comparison_same_48x512[k]=diff(l,r);
  }
  resolved.global_48x512_failed=Object.entries(resolved.space_comparison_same_48x512).filter(([k,v])=>!scale(v)).map(([k])=>k);
  for(const [region,items] of Object.entries(endpoint[0].regional_strains)){
    for(const [k,c] of Object.entries(items)){
      const f=endpoint[1].regional_strains[region][k],max=Math.max(Math.abs(c),Math.abs(f));
      if(Math.abs(c-f)>(max<=2e-5?2e-5:.02*max))resolved.region_failures_same_48x512[region+'/'+k]=diff(c,f);
    }
  }
  for(const [i,doc] of details.entries()){
    const name=['dense_old','dense_richer'][i],s=doc.state,spec=doc.full_constrained_spectrum;
    check(s.stationary&&s.proper_pose&&s.grad_inf_scaled<=.00002&&spec.dimension===doc.coordinate_count-6,'Wrong held state');
    const state=run.outputs[name+'/equilibrium.npz'];
    check(state.npy_raw_payload_sha256['x.npy']===s.x_sha256&&state.npy_raw_payload_sha256['d.npy']===s.d_sha256,'State mismatch');
    const fines=endpoint[i];
    const y=resolved.models[name]={coordinates:doc.coordinate_count,allowed:spec.dimension,iterations:s.iterations,projected_inf:s.grad_inf_scaled,
      spectrum:{classification:spec.classification,lowest:spec.sorted_eigenvalues[0],second:spec.sorted_eigenvalues[1],
      tolerance:spec.tolerance,eigenvalues_within_native_tolerance:spec.sorted_eigenvalues.filter(v=>Math.abs(v)<=spec.tolerance).length,
      matrix_change_operator_norm:spec.matrix_change_operator_norm,half_skew_norm:spec.max_skew_half_operator_norm},
      native:{total_potential_J:s.total_potential_J,membrane_J:s.membrane_J,bending_J:s.bending_J,drive_torque_Nm:s.drive_torque_Nm,
        C_mm:s.projected_C_mm,S_mm:s.projected_S_mm,amplitude_ratio:s.projected_amplitude_ratio,surface_abs:s.surface_abs,
        finger_N:s.fingers.map(f=>f.outward_center_force_N)},state_npz:state,peak_rss_kib_linux:doc.peak_rss_kib_linux,
      native_to_fixed_48x512:{},fixed_field_shell_axes:{},fixed_field_contact_axes:{}};
    y.native_to_fixed_48x512.total_potential_J=dsum(s.total_potential_J,doc.total_angular_at_fixed_48.fine);
    for(const [k,key] of [['membrane_J','membrane_J'],['bending_J','bending_J'],['shell_J','total_J']]){
      y.native_to_fixed_48x512[k]=dsum(s[key],fines[k]);
    }
    for(const k of Object.keys(fines.extrema)){
      const key=k.replace('middle_','mid_');y.native_to_fixed_48x512[k]=dsum(s[key],fines.extrema[k].strain);
    }
    for(const axis of ['radial_at_fixed_256','angular_at_fixed_48']){
      const a=doc.independent_shell[axis],z=Object.entries(a.fine_relative_energy_and_faces);
      y.fixed_field_shell_axes[axis]={original_global_regions_pass:a.passes_existing_field_criterion,
        strict_global_failed:z.filter(([k,m])=>m.relative_to_fine===null||m.relative_to_fine>.02).map(([k])=>k),
        largest_strict_global:z.sort((a,b)=>b[1].relative_to_fine-a[1].relative_to_fine)[0]};
    }
    for(const [axis,a] of Object.entries(doc.independent_contact_axis_comparisons)){
      const all=Object.entries(a).flatMap(([k,v])=>Array.isArray(v)?v.map((s,i)=>[k+'_'+i,s]):[[k,v]]);
      y.fixed_field_contact_axes[axis]={failed:all.filter(([k,v])=>v.relative_to_fine===null||v.relative_to_fine>.02)
          .map(([k,v])=>[k,v.relative_to_fine]),drive_torque:a.drive_torque_Nm,finger_N:a.force_N};
    }
  }
  resolved.scope='Two independently relaxed models on common native 8x256, at 30 degrees with kp=8 and 24x768 fingertip integration. The fine field comparisons keep both signed displacement fields. Source-aligned full gradients were not computed by this physical job.';
  return resolved;
}

const base=resolve(dirname(fileURLToPath(import.meta.url)),'../results');
const dir=join(base,'runs/47024586442/extension-1-contact-h060-F5-vs-analytic-cap-30deg-common-n8t256');
const paths=['run.json','output/physical_comparison.json','output/dense_old/result.json','output/dense_richer/result.json'];
const inputs=paths.map(s=>readFileSync(join(dir,s),'utf8'));
const result=receive(inputs,s=>createHash('sha256').update(s).digest('hex'));
writeFileSync(process.argv[2]??join(base,'contact_F5_201_290_30deg_returned_4f20805d.json'),JSON.stringify(result,null,2)+'\n');
