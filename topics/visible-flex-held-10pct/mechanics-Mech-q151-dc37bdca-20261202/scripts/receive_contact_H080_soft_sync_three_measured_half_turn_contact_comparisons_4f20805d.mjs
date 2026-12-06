import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

export function receive(plan,raw,hash) {
  const check=(v,message)=>{if(!v)throw Error(message)};
  const docs={};
  for(const [key,ref] of Object.entries(plan.sources)){
    check(raw[key].length===ref.bytes && hash(raw[key])===ref.sha256,'Different source '+key);
    docs[key]=JSON.parse(raw[key]);
  }
  const {actual,binding,formal,readback,manifest}=docs;
  const fixture=formal.physical_model;
  check(manifest.run_id==='47613133039' && manifest.solver_step==='success' &&
        manifest.source_sha==='271b0d7956b6907a0337daeff3a8bef8b59ea63f' &&
        readback.source.run_id===47606232291 && readback.source.job_id===145949295427 &&
        readback.fixture.sha256===plan.sources.formal.sha256 && actual.source.formal.sha256===readback.fixture.sha256 &&
        actual.new_equilibria===0 && actual.new_history_nodes===0 && actual.new_material_integrations===0 &&
        readback.new_history_nodes===0 && binding.new_history_nodes===0 &&
        fixture.fixture==='H080-compliant-sync' && fixture.source_rule==='g5t512' && fixture.allowed_shell===632 &&
        fixture.shape_dimension===639 && fixture.spring_coordinates===2 && formal.accepted.length===19,'Different physical source');
  for(const key of ['actual','binding','readback']){
    const name=plan.sources[key].path.split('/').pop();
    const member=manifest.outputs['H080_halfturn/'+name];
    check(member.sha256===plan.sources[key].sha256 && member.bytes===plan.sources[key].bytes,'Different published numerical archive member');
    if(key!=='readback')check(member.sha256===readback.original_outputs[name].sha256 &&
      member.bytes===readback.original_outputs[name].bytes,'Different original probe file');
  }
  check(Object.keys(binding.owners).length===16 && binding.centers.length===4 &&
    binding.centers.every(c=>Object.values(binding.owners).filter(o=>o.h_mm===c.h_mm &&
      o.centers_sha256===c.float64_le_sha256).length===4),'Different original held fixture centers');
  const fields=actual.fields.map((r,j)=>{
    const n=[14,16,18][j],f=formal.accepted[n],b=r.before_exchange,a=r.after_exchange;
    check(r.index===n && r.original_theta_deg===f.theta_deg && r.half_turn_theta_deg===f.theta_deg+180 &&
      r.source_endpoint===f.endpoint && r.source_parent===f.source_predecessor && r.x===f.x && r.original_d===f.d &&
      r.original_material_gradient===f.stored.shell_gradient_raw && b.allowed_dimension===634 && a.allowed_dimension===634 &&
      b.shell_directions===632 && a.shell_directions===632 && b.finger_directions===2 && a.finger_directions===2 &&
      b.release_pose_directions_included===false && a.release_pose_directions_included===false &&
      Number.isFinite(r.full_gradient_difference_inf) && Number.isFinite(r.contact_and_springs_H_relative) &&
      r.first_mismatches.length===r.active_symmetric_difference && r.original_stationary && r.mapped_stationary &&
      r.original_projected_inf<=2e-5 && r.mapped_projected_inf<=2e-5,'Different accepted field or exchange');
    return {index:n,original_theta_deg:r.original_theta_deg,mapped_theta_deg:r.half_turn_theta_deg,
      endpoint:f.endpoint,source_predecessor:f.source_predecessor,x:r.x,original_d:r.original_d,exchanged_d:r.exchanged_d,
      material_gradient:r.original_material_gradient,original_operator:r.original_operator,mapped_operator:r.mapped_operator,
      original_projected_inf:r.original_projected_inf,mapped_projected_inf:r.mapped_projected_inf,
      full_gradient_difference_inf:r.full_gradient_difference_inf,contact_and_springs_H_relative:r.contact_and_springs_H_relative,
      active_counts:[b.active_material_nodes,a.active_material_nodes],active_symmetric_difference:r.active_symmetric_difference,
      original_active_sha256:b.active_set_sha256,expected_exchanged_sha256:r.expected_exchanged_active_sha256,
      actual_exchanged_sha256:a.active_set_sha256,absolute_differences:r.absolute_differences,
      total_energy_difference_Nmm:r.total_energy_difference_Nmm};
  });
  check(fields.length===3 && fields.every(f=>f.active_symmetric_difference===0 &&
    f.actual_exchanged_sha256===f.expected_exchanged_sha256),'Different measured active-set exchange');
  const keys=Object.keys(fields[0].absolute_differences);
  const maxima=Object.fromEntries(keys.map(k=>[k,Math.max(...fields.map(f=>f.absolute_differences[k]))]));
  return {fixture:fixture.fixture,material_rule:fixture.source_rule,model:actual.model,A:fixture.A,W:fixture.W,H0:fixture.H0,
    modeled_coordinates:{shell_coefficients:639,allowed_shell_directions:632,finger_travels:2},
    registered_fixture_centers:binding.centers,physical_probe_archive:readback.source,original_field_registration:readback.fixture,
    readback_archive:plan.reader_archive,fields,max_absolute_differences:maxima,
    max_full_gradient_difference_inf:Math.max(...fields.map(r=>r.full_gradient_difference_inf)),
    max_contact_and_springs_H_relative:Math.max(...fields.map(r=>r.contact_and_springs_H_relative)),
    max_total_energy_difference_Nmm:Math.max(...fields.map(r=>r.total_energy_difference_Nmm)),
    mapping:'Keep each physical shell coefficient vector and its original G5 material energy and gradient. Advance the drive by 180 degrees and exchange the two finger travels. Reassemble the actual held contact, pose, spring response and active set.',
    branch_connection_measured:false,reverse_history_measured_here:false,new_equilibria:0,new_source_integrations:0,new_history_nodes:0};
}

if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
  const p=JSON.parse(readFileSync(resolve(root,'parameters/contact_H080_soft_sync_three_measured_half_turn_contact_comparisons_4f20805d.json'))),raw={};
  const hash=x=>createHash('sha256').update(x).digest('hex');
  for(const [k,v] of Object.entries(p.sources)){
    try{raw[k]=readFileSync(resolve(root,v.path),'utf8')}catch(e){if(e.code!=='ENOENT')throw e;}
    if(!raw[k]||raw[k].length!==v.bytes||hash(raw[k])!==v.sha256)raw[k]=execFileSync('git',['show',v.ref+':./'+v.path],{cwd:root,encoding:'utf8',maxBuffer:100000});
  }
  process.stdout.write(JSON.stringify(receive(p,raw,hash),null,2)+'\n');
}
