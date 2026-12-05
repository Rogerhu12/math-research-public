import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {dirname,join} from 'node:path';
function receive(p, read, hash){
  const check=(ok,msg)=>{if(!ok)throw Error(msg);};
  const get=r=>{const x=read(r[0]);check(hash(x)===r[1],'Changed '+r[0]);return x;};
  const readJSON=r=>JSON.parse(get(r));
  const reg=readJSON(p.reader_registration),run=readJSON(p.manifest),r=readJSON(p.report),wall=readJSON(p.original_wall);
  get(p.reader);
  check(run.source_sha===p.reader_source&&run.run_id===String(p.reader_run)&&run.attempt==='1'&&run.solver_step==='success'&&
    run.script_sha256===p.reader[1]&&run.job.args.includes(p.reader_registration[1])&&
    run.outputs['actual_60deg_connected_minimum.json'].sha256===p.report[1]&&
    reg.run_id===p.original_case&&r.run_id===reg.run_id&&r.job_id===reg.job_id&&r.job_id===p.original_job&&
    r.source_commit===reg.source_commit&&r.original_artifact_id===reg.archive_id&&reg.archive_id===p.original_archive_id&&
    r.archive_sha256===reg.archive_sha256&&reg.archive_sha256===p.original_archive_sha256&&
    r.archive_bytes===p.original_archive_bytes&&reg.archive_bytes===r.archive_bytes&&
    r.source_status==='solved_on_measured_finite_material_branch','Different measured result or source');
  const mid=wall.sections.same_amplitude,right=wall.sections.force_flank,root=r.qualified_root;
  check(wall.angle_deg===60&&r.angle_deg===60&&wall.h_mm===r.wall_mm&&wall.source===r.original_wall_source&&
    r.physical_dimension===3745&&r.free_fixed_section_dimension===3736&&wall.fixed_section_coordinates===3736&&
    r.original_affine_chord===wall.coordinates.preserved_chord_coordinate&&r.original_affine_chord!==0&&
    !r.raw_additional_chord_info.chord_residual_resolved&&!r.all_35_target_labels_reproduced&&
    mid.field_and_force.G5.state_sha256===r.common_middle_state_sha256&&mid.field_and_force.G5.x_sha256===r.common_middle_x_sha256&&
    mid.C_mm===r.common_middle_C_mm&&right.parent===r.common_middle_state_sha256&&right.field_and_force.G5.state_sha256===r.initial_positive_state_sha256&&
    mid.force_interval_N[1]<0&&right.force_interval_N[0]>0&&r.paired_barrier===null,'Different connected middle or variational section');
  const linked=new Set([r.common_middle_state_sha256]),steps=[];
  for(const row of r.steps){
    if(!row.continuation_accepted)continue;
    check(linked.has(row.parent_state_sha256)&&row.oriented_increment>0&&row.predictor_ratio<=1&&
      row.sources.G3.completed_blocks===328&&row.sources.G5.completed_blocks===556,'Missing accepted predecessor');
    linked.add(row.sources.G5.state_sha256);
    steps.push({C_mm:row.C_mm,parent:row.parent_state_sha256,state_G5:row.sources.G5.state_sha256,
      force_interval_N:row.reaction_N,oriented_increment:row.oriented_increment,correction_to_predictor:row.predictor_ratio});
  }
  check(linked.has(root.source_checkpoint)&&root.by_rule.G5.state_sha256===root.source_checkpoint&&
    root.stiffness_interval[0]>0&&root.accuracy.linearized_distance_mm>0,'Missing connected positive-curvature root');
  const by_rule={};
  for(const [tag,n] of [['G3',328],['G5',556]]){
    const s=root.by_rule[tag],obs=s.source_observables;
    check(s.status==='solved'&&s.fixed_section_dimensions===3736&&s.fixed_section_positive&&s.source_blocks===n&&
      s.h_mm===r.wall_mm&&s.C_mm===root.C_mm&&s.k_N_per_mm>0&&obs.min_area_ratio>0&&
      steps.some(x=>x.C_mm===s.C_mm)&&r.steps.some(x=>x.continuation_accepted&&x.sources[tag].state_sha256===s.state_sha256&&
      x.sources[tag].x_sha256===s.x_sha256),'Different source root or section');
    by_rule[tag]={state:s.state_sha256,x:s.x_sha256,U_J:obs.energy_J,Um_J:obs.membrane_J,Ub_J:obs.bending_J,
      mid_abs:obs.mid_abs,exterior_abs:obs.exterior_abs,interior_abs:obs.interior_abs,
      g_inf:s.section_g_inf,lambda_min_fixed_C_S:s.minimum_fixed_eigenvalue,r_N:s.force_N,
      relaxed_r_N:s.relaxed_force_N,k_N_per_mm:s.k_N_per_mm,source_blocks:n};
  }
  return {degree:r.angle_deg,h_mm:r.wall_mm,role:'high-amplitude local minimum on the measured affine material branch',
    C_mm:root.C_mm,source_observed_sign_bracket_mm:r.measured_force_bracket_mm,r_interval_N:root.force_interval_N,
    slope_interval_N_per_mm:root.stiffness_interval,local_linearized_position_scale_mm:root.accuracy.linearized_distance_mm,
    local_energy_correction_scales_J:root.accuracy.local_energy_correction_scales,
    physical_coordinates:3745,fixed_C_S_dimension:3736,preserved_chord_coordinate:r.original_affine_chord,
    additional_chord_resolved:r.raw_additional_chord_info.chord_residual_resolved,all_35_target_labels_reproduced:r.all_35_target_labels_reproduced,
    common_middle_x:r.common_middle_x_sha256,common_middle_state:r.common_middle_state_sha256,
    steps,by_rule,paired_barrier_J:null,critical_thickness_mm:null,
    numerical_source:{run:p.original_case,job:p.original_job,commit:r.source_commit,archive_id:r.original_artifact_id,
      archive_bytes:r.archive_bytes,archive_sha256:r.archive_sha256,original_root_member_bytes:r.original_root_member_bytes,
      original_root_member_sha256:r.original_root_member_sha256},
    readback:{run:p.reader_run,job:p.reader_job,archive_id:p.reader_archive_id,archive_sha256:p.reader_archive_sha256,
      publication_commit:p.publication_commit,source_sha256:p.report[1]}};
}
const base=dirname(dirname(fileURLToPath(import.meta.url)));
const read=p=>readFileSync(join(base,p),'utf8');
const sha=s=>createHash('sha256').update(s).digest('hex');
const config=read('parameters/read_a60_actual_connected_minimum_with_original_chord_4f20805d.json');
if(sha(config)!=='bef2b3488d4392482953ef2296144c6f55ec4d7f030e888948786acb4a33ad5c')throw Error('Different source registration');
writeFileSync(join(base,'results/source_receipts/a60_actual_connected_minimum_with_original_chord_4f20805d.json'),JSON.stringify(receive(JSON.parse(config),read,sha),null,2)+'\n');
