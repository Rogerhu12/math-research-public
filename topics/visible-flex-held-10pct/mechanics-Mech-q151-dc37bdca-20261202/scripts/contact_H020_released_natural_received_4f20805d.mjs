import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';

function receive(reg,docs,sha){
    const [run,fail,path,result,ptr]=docs, check=(yes,message)=>{if(!yes)throw Error(message)};
    check(run.run_id===reg.run&&run.case===reg.case&&run.source_sha===reg.source_sha&&run.solver_step==='failure','Different producer');
    for(const [k,v]of Object.entries(reg.member_identities))if(k.startsWith('output/')){
        const b=run.outputs[k.slice(7)];check(b.bytes===v.bytes&&b.sha256===v.sha256,'Different manifest member '+k);
    }
    const obs=result.actual,seed=result.seed_observed,original=result.measured_original;
    check(result.stationary&&result.source_equilibrium_in_all_shape_and_pose_coordinates===832&&result.frame.new_shape_columns===826&&result.frame.world_pose_columns===6,'Incomplete shape or pose space');
    check(path.admitted&&path.terminal_stationary&&path.points.length===17&&path.points.slice(1).every(q=>q.step_admissible&&q.delta_J<0&&q.delta_J<=q.armijo_bound_J),'Different descending path');
    check(path.points.every((q,i)=>q.fraction===i/16&&q.upper_pose_is_proper&&q.min_area_ratio>0&&q.normalized_body_gauge_residual<1e-7),'Path or gauge violation');
    check(path.independent_full_gradient.length===3&&path.independent_full_gradient.every((q,j)=>q.matched&&q.fraction===j/2),'Missing three independent full gradients');
    check(path.independent_full_gradient[2].projected_inf===0&&result.primary==='g5t512'&&obs.projected_inf===0&&
         result.registered_native_RMS_from_natural_mm===0&&[obs.C_over_C0,obs.amplitude_ratio,result.shape.radius_R2_ratio].every(k=>k===1),'Different final released shape');
    check(['membrane_J','bending_J','finger_J','contact_J','total_potential_J'].every(k=>obs[k]===0)&&obs.finger_N.every(k=>k===0)&&obs.fingers.every(f=>f.active_nodes===0)&&[...obs.pose_rotation_rad,...obs.pose_translation_mm].every(v=>v===0),'Wrong final potential, contact or pose');
    check(result.face_grid.join(',')==='48,512'&&Object.values(result.face).every(v=>v===0)&&
          Object.values(result.independent_source).every(v=>v.stationary&&v.projected_inf===0&&Object.values(v.values.items).every(t=>t.absolute_difference===0)),'Different independent terminal responses');
    check(ptr.path===reg.terminal_member&&ptr.sha256===run.outputs[ptr.path].sha256&&ptr.contract.producer===reg.frozen_relaxation_sha256&&
         obs.x_sha256===path.endpoint_x_sha256&&obs.extra_sha256===path.endpoint_pose_sha256&&
         ptr.x_sha256===sha('\0'.repeat(832*8))&&ptr.extra_sha256===sha('\0'.repeat(6*8))&&
         obs.x_sha256!==ptr.x_sha256&&obs.extra_sha256!==ptr.extra_sha256&&fail.error==='Different released material field or pose'&&fail.trace.includes('phase=measure('),'Unexpected postprocessing endpoint identity or failure');
    const compact=o=>({total_potential_J:o.total_potential_J,membrane_J:o.membrane_J,bending_J:o.bending_J,contact_J:o.contact_J,amplitude_ratio:o.amplitude_ratio,projected_C_mm:o.projected_C_mm,projected_S_mm:o.projected_S_mm,finger_N:o.finger_N,active_nodes:o.fingers.map(f=>f.active_nodes),projected_inf:o.projected_inf});
    return {schema:'q151-received-H020-fixed-waist-polar-release-i144-to-natural-shape-v1',run:reg.run,case:reg.case,source:reg.source_sha,artifact:reg.artifact,signed_source_files:reg.member_identities,
        fixture:{h_mm:.2,original_index:144,theta_deg:0,waist:'Two fixed spherical pad centers with tangential slip and unilateral normal contact.',polar:'Upper mean frame is a body gauge. Six free exterior pose coordinates remain; both poles carry no imposed angle or traction.'},
        primary_source:result.primary,restrained_F15_K16_at_release:compact(original),registered_material_slide_seed:compact(seed),
        first_slide_drop_J:result.first_downhill_scan_change_J,seed_to_natural_drop_J:result.seed_to_current_J,
        sampled_shape_and_pose_descent:{points:path.points.length,accepted_steps:path.points.length-1,largest_potential_increment_J:Math.max(...path.points.slice(1).map(p=>p.delta_J)),
             maximum_body_gauge_residual:Math.max(...path.points.map(p=>p.normalized_body_gauge_residual)),minimum_area_ratio:Math.min(...path.points.map(p=>p.min_area_ratio)),
             first_directional_work_J:path.points[0].directional_work_J_per_unit_fraction,three_full_derivatives:path.independent_full_gradient,scope:path.scope},
        endpoint:{coordinates:result.frame.full_coordinates,shape_directions:result.frame.new_shape_columns,world_pose_directions:result.frame.world_pose_columns,
             actual:compact(obs),shape:result.shape,world_rotation_rad:obs.pose_rotation_rad,world_translation_mm:obs.pose_translation_mm,
             native_shape_RMS_from_natural_mm:result.registered_native_RMS_from_natural_mm,
             independent_sources:Object.fromEntries(Object.entries(result.independent_source).map(([key,o])=>[key,{rule:o.rule,projected_inf:o.projected_inf,stationary:o.stationary,all_absolute_differences_zero:Object.values(o.values.items).every(t=>t.absolute_difference===0),zero_relative_denominators:o.values.zero_fine_denominator}])),
             face_grid:result.face_grid,face_values:result.face,field_file:ptr.path,field_file_sha256:ptr.sha256,
             move_of_world_point_set_in_material_slide_mm:result.start_world_points_alignment_error_mm},
        postprocessing:{stage:result.stage,error:fail.error,full_current_spectrum_evaluated:false,final_material_work_sample_evaluated:false,
          measured_endpoint_sha256:[obs.x_sha256,obs.extra_sha256],saved_all_positive_zero_sha256:[ptr.x_sha256,ptr.extra_sha256],
          path_helper_sha256:reg.frozen_direction_sha256,relaxation_sha256:reg.frozen_relaxation_sha256,
          reason:'At t=1 the gradient read uses (1-t) times the signed seed vectors. The path helper returns zeros_like vectors with positive zeros and the earlier read. Their numeric coordinates agree while the raw pair of SHA256 values differ. The material-work read rejected this identity pair.',
          binary_scope:'Original public small receipts and both frozen source implementations were checked. A separate optional ZIP read directly compares signed-zero array fingerprints.'},
        scope:'For the recorded H.2 fixed-waist return-to-zero history, one sampled admissible descent after polar release reaches the unloaded natural shape with zero potential. Coercivity and uniqueness of world pose, real-time dynamics, and other fixtures are separate.'};
}

const args=process.argv.slice(2),root=fileURLToPath(new URL('../',import.meta.url));
if(args.length!==2&&args.length!==3)throw Error('Usage: node contact_H020_released_natural_received_4f20805d.mjs registration.json result.json [official-artifact.zip]');
const p=JSON.parse(readFileSync(args[0],'utf8')),sha=x=>createHash('sha256').update(x).digest('hex');
for(const [path,wanted]of [[p.frozen_direction_script,p.frozen_direction_sha256],[p.frozen_relaxation_script,p.frozen_relaxation_sha256]]){
    if(sha(readFileSync(join(root,path)))!==wanted)throw Error('Different frozen implementation '+path);
}
const docs=Object.entries(p.member_identities).map(([name,registered])=>{
    const b=readFileSync(join(root,p.actual_run_directory,name));
    if(b.length!==registered.bytes||sha(b)!==registered.sha256)throw Error('Different actual source '+name);
    return JSON.parse(b.toString('utf8'));
});
const result=receive(p,docs,sha);
if(args[2]){
    const q=spawnSync('python3',[fileURLToPath(new URL('contact_H020_signed_zero_832_field_4f20805d.py',import.meta.url)),args[0],args[2]],{encoding:'utf8'});
    if(q.status!==0)throw Error('Original binary field verification failed: '+q.stderr);
    result.postprocessing.verified_original_npz=JSON.parse(q.stdout);
}
writeFileSync(args[1],JSON.stringify(result,null,2)+'\n');
