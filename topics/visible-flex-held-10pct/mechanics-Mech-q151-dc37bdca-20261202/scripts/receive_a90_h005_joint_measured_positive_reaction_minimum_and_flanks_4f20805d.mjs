import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
function assemble(plan,read) {
  function check(test,message) { if(!test) throw Error(message); }
  const path=plan.directory+'/output/';
  const p=read(path+'fixed_wall_force_profile.json'), incoming=read(path+'actual_sections.json');
  const previous=read(p.old_measured_sections[0]), id=read(path+'identity.json');
  check(id.contract===p.contract && id.request_sha256===plan.request_sha256,'Changed wall study');
  check(JSON.stringify(incoming.source)===JSON.stringify(previous.source),'Changed previous physical producer');
  check(p.h_mm===.005 && p.angle_deg===90 && p.K===65 && p.M===9 && p.physical_directions===3744 &&
        p.all_fixed_section_directions===3736 && JSON.stringify(p.original_material_grid)==='[64,128]','Wrong allowed section');
  const rows=[], comparisons={};
  const columns=['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'];
  for(const label of ['left','force_minimum','right']){
    const q3=p.by_rule.G3[label], q5=p.by_rule.G5[label];
    check(q3.x_sha256===q5.x_sha256 && q3.C_mm===q5.C_mm,'Different fixed fields');
    for(const [rule,section] of [['G3',q3],['G5',q5]]){
      const blocks=rule==='G3'?328:556;
      const carried=section.directly_reused_G3_section;
      check(carried===(label==='right'&&rule==='G3') && section.source_blocks===blocks,'Wrong source provenance');
      check(section.fixed_section_dimensions===3736 && section.fixed_section_positive &&
            section.minimum_fixed_eigenvalue>0 && section.section_g_inf<1e-8 && section.h_mm===.005,'Unqualified section');
      let owner=plan.producer, stage=null;
      if(carried){
        owner=incoming.source.producer;
        const r=previous.branch_seeds.saddle.completed_G3_sections.find(v=>v.x_sha256===section.x_sha256);
        check(section.state.startsWith(owner+'/') && section.state.endsWith('/'+section.state_sha256+'.npz') &&
              r && r.C_mm===section.C_mm && r.force_N===section.force_N && r.relaxed_force_N===section.relaxed_force_N &&
              r.schur_N_per_mm===section.k_N_per_mm && r.negative===0 && r.near_zero===0,'Changed inherited right section');
      }else{
        const base='points/'+label+'/'+rule+'/', pp=path+base+'progress.json', m=read(pp), o=m.latest_observation;
        check(m.status==='solved' && m.x_sha256===section.x_sha256 && m.h_mm===.005 && m.C_mm===section.C_mm &&
              m.profile_contract===p.contract && m.checkpoint_sha256===section.state_sha256 &&
              base+m.checkpoint_file===section.state && o.x_sha256===section.x_sha256 &&
              o.negative===0 && o.near_zero===0 && o.relaxed_radial_force_N===section.relaxed_force_N &&
              o.force_N===section.force_N && o.k_N_per_mm===section.k_N_per_mm,'Different measured state');
        const indices={};
        for(const phase of label==='force_minimum'?['full_section','directional_derivatives']:['full_section']){
          const ixPath=path+base+'states/blocks/'+phase+'/index.json', ix=read(ixPath);
          const pass=(phase==='full_section'?o.full_section_passes:o.derivative_passes).at(-1);
          check(ix.completed===blocks && ix.total===blocks && ix.contract_sha256===pass.contract_sha256 &&
                pass.total_blocks===blocks && pass.field_sha256===section.x_sha256 &&
                pass.new_completed_blocks+pass.restored_blocks===blocks,'Incomplete measured source');
          indices[phase]={index_sha256:plan.files[ixPath],source_contract:ix.contract_sha256,source_blocks:ix.completed};
        }
        stage={progress_sha256:plan.files[pp],state_sha256:m.checkpoint_sha256,indices,fixed_gradient_l2:o.projected_l2};
      }
      const ob=section.source_observables;
      check(ob.min_area_ratio>0 && ob.gauge_inf<1e-8 && Math.abs(ob.actual_C_S_mm[0]-section.C_mm)<1e-8 &&
            Math.abs(ob.actual_C_S_mm[1])<1e-8 && Math.abs(ob.energy_J-ob.bending_J-ob.membrane_J)<1e-16,'Physical witness changed');
      rows.push({role:label,rule,owner,state:section.state,state_sha256:section.state_sha256,x_sha256:section.x_sha256,
        C_mm:section.C_mm,force_N:section.force_N,relaxed_force_N:section.relaxed_force_N,schur_N_per_mm:section.k_N_per_mm,
        direct_schur_N_per_mm:section.direct_schur_N_per_mm,force_over_h_cubed:section.force_N_per_h_cubed,
        schur_over_h_cubed:section.k_per_h_cubed,section_g_inf:section.section_g_inf,fixed_lambda_min:section.minimum_fixed_eigenvalue,
        dk_dC_N_per_mm2:section.dk_dC_N_per_mm2,source_observables:ob,source_blocks:blocks,index_proof:stage});
    }
    for(const k of columns){
      const r=p.source_rule_comparison[label].physical_response[k];
      check(r.G3===q3.source_observables[k] && r.G5===q5.source_observables[k] &&
            r.relative_to_G5===Math.abs(r.G3-r.G5)/Math.abs(r.G5) && r.relative_to_G5<=.02 && r.passes_2pct,'Wrong source comparison');
    }
    comparisons[label]={same_physical_x:true,relaxed_force_source_difference_N:Math.abs(q3.relaxed_force_N-q5.relaxed_force_N),
      G3_raw_minus_relaxed_force_N:q3.force_N-q3.relaxed_force_N,G5_raw_minus_relaxed_force_N:q5.force_N-q5.relaxed_force_N,
      physical_responses:p.source_rule_comparison[label].physical_response};
  }
  const extrema={};
  for(const [rule,t] of Object.entries(p.by_rule)){
    const z=t.force_minimum;
    check(t.extremum_between_actual_flanks && t.left.k_N_per_mm<0 && t.right.k_N_per_mm>0 &&
          [t.left,z,t.right].every(a=>a.relaxed_force_N>0 && a.force_N>0) &&
          t.left.relaxed_force_N>z.relaxed_force_N && t.right.relaxed_force_N>z.relaxed_force_N &&
          t.measured_positive_local_minimum && z.dk_dC_N_per_mm2>0 && !Object.values(t.opposite_force_brackets).some(Boolean),
          'Local reaction profile changed');
    const d=z.centered_and_half_step_slope_derivatives.richardson;
    extrema[rule]={local_quadratic_force_offset_N:t.local_quadratic_force_offset_estimate_N,
      force_wall_derivative_N_per_mm:z.derivative_resolution.analytic_dr_dh,dk_dC_N_per_mm2:d[0],
      dk_dh_N_per_mm2:d[1],local_predicted_dCmin_dh:-d[1]/d[0]};
  }
  check(!p.positive_wall_fold_solved&&!p.well_saddle_pair_solved&&p.barrier_J===null,'New root or barrier asserted');
  return {producer:plan.producer,job_id:plan.job_id,artifact_bytes:plan.artifact_bytes,publication_commit:plan.publication_commit,
    source_commit:plan.producer_commit,manifest_git_blob:plan.run_manifest_git_blob,request_sha256:plan.request_sha256,
    profile_sha256:plan.files[path+'fixed_wall_force_profile.json'],previous:incoming.source,angle_deg:90,K:65,M:9,
    original_material_grid:[64,128],h_mm:.005,physical_directions:3744,fixed_section_directions:3736,
    material_scope:p.original_material_scope,rows,comparisons,extrema,measured_local_minimum_positive:true,
    root_bracket_at_either_flank:false,barrier_J:null,ratio_to_reference_bending:null,critical_thickness_mm:null,
    scope:'These three sampled controls locate a positive local minimum of released-amplitude force on this continued branch. The adjacent well and saddle needed to measure a barrier have not been identified in this material space.'};
}
const [base,registration,out,stage]=process.argv.slice(2);
if(!out) throw Error('Expected project path, registration and output, with optional staged project directory');
const plan=JSON.parse(readFileSync(join(base,registration)));
function read(path){
  const raw=readFileSync(join(path.startsWith('results/runs/')?(stage||base):base,path));
  if(createHash('sha256').update(raw).digest('hex')!==plan.files[path]) throw Error('Changed signed input '+path);
  return JSON.parse(raw);
}
writeFileSync(out,JSON.stringify(assemble(plan,read),null,2)+'\n');
