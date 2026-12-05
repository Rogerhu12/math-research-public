import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function collect(p,r,read,hash){
  function check(ok, message){if(!ok)throw Error(message);}
  const src=read(r+'/run.json'), m=JSON.parse(src);
  check(hash(src)===p.first_manifest.sha256 && m.source_sha===p.first_source_commit,'original run');
  function member(key){
    const txt=read(r+'/output/'+key);
    check(hash(txt)===m.outputs[key].sha256 && hash(txt)===p.first_members[key],key);
    return JSON.parse(txt);
  }
  const axes=member('signed_source_coordinate_replay.json'), marker=member('mapped_execution.json');
  const joint=member('joint_results.json'), geo=member('geometry_cache.json');
  check(marker.execution_plan_sha256===p.previous_execution_plan_sha256 &&
        marker.physical_plan_sha256===p.physical_plan_sha256 && joint.pending.length===5 &&
        !Object.keys(joint.assessed).length && !joint.all_five_stationary,'scope');
  check(axes.on_current_runner.source_squares_verified && axes.on_original_screen.source_squares_verified &&
        axes.canonical_chart_equal && axes.canonical_unit_tensors_equal && geo.material_h_mm===.8,'material source');
  const fields=p.measured_fields.map(field=>{
    const prefix='fields/a'+field.degree+'/';
    const s=member(prefix+'progress.json'), c=member(prefix+'corrector_resume_cache.json');
    const np=m.outputs[prefix+c.array.name], h=field.field.x_sha256;
    check(s.field.x_sha256===h && s.field.npz_sha256===m.outputs[s.field.member].sha256 &&
          c.owner.physical_state_sha256===h && s.sample_witness.x_sha256===h &&
          s.sample_witness.sha256===m.outputs[s.sample_witness.file].sha256,'actual field');
    check(c.has_BFGS_inverse && c.iteration===s.field.iteration &&
          c.array.sha256===np.sha256 && Object.entries(field.numeric_payloads).every(([key,sha])=>
          np.npy_raw_payload_sha256[key]===sha),'same field numerical cache');
    check(!s.G3.stationarity_pass && s.G3.constraint_pose_pass &&
          s.G3.projected_inf>s.G3.stationarity_gate,'measured G3 residual');
    return {degree:field.degree,iteration:s.field.iteration,field_sha256:h,C_mm:s.G3.C_mm,
      S_mm:s.G3.S_mm,energy_J:s.G3.total_J,G3_projected_inf:s.G3.projected_inf,
      G3_projected_l2:s.G3.projected_l2,stationarity_gate:s.G3.stationarity_gate,
      retained_projected_inf:s.G3.old_L1_reference_projected_inf,
      last_accepted_step:s.history.filter(row=>row.accepted_step>0).at(-1).accepted_step,
      cache_sha256:np.sha256,payloads:field.numeric_payloads,stationary_at_G3:false,final_G5_available:false};
  });
  return {run_id:m.run_id,case:m.case,manifest:p.first_manifest,archive:p.first_parent,physical_plan_sha256:marker.physical_plan_sha256,
    axes:{current_equals_screen:axes.current_equals_screen_numeric_axes,source_axes:axes.rule_replay,
      current_natural_checks:axes.on_current_runner,screen_natural_checks:axes.on_original_screen,
      current_native_six_jets:axes.source_native_sixjet_maximum,reference_native_six_jets:axes.saved_native_sixjet_maximum},
    geometry_cache:{calls:geo.stats.calls,hits:geo.stats.cache_hits,read_seconds:geo.stats.read_seconds},fields,
    stationary_fields:0,comparison_with_prior_space_available:false,deformed_stability_assessed:joint.deformed_stability_assessed};
}

const base=process.argv[2]||'.';
const p=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
const [run,attempt,caseName]=p.first_parent.split('/');
const r='results/runs/'+run+'/extension-'+attempt+'-'+caseName;
const read=n=>fs.readFileSync(path.join(base,n),'utf8');
const hash=t=>createHash('sha256').update(t).digest('hex');
process.stdout.write(JSON.stringify(collect(p,r,read,hash),null,2)+'\n');
