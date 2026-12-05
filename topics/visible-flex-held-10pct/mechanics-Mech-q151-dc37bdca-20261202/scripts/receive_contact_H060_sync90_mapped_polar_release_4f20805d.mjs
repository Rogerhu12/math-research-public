import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
function receive(q,run,report,bands){
    const check=(x,s)=>{if(!x)throw Error(s)};
    check(q.run===run.run_id&&q.case===run.case&&q.producer_sha256===run.script_sha256&&run.source_sha===q.source_sha&&
          run.solver_step==='success','Different release source');
    check(report.all_three_replayed&&report.shape_coordinates===633&&report.independent_springs===2&&
          report.world_pose_coordinates===6&&bands.same_outer_nodes&&bands.all_checked_positions_open&&
          bands.other_24_weight_arrays_identical,'Different polar or unilateral contact model');
    const states={};
    for(const key of ['from_loaded','negative_0_+1','negative_0_-1']){
        const s=report.states[key],o=s.mapped_observed;
        check(s.replayed&&s.allowed&&o.proper_pose&&o.projected_inf<=2e-5&&o.constraint_residual<1e-7&&
            s.source_x===s.target_x&&o.x_sha256===s.target_x&&o.extra_sha256===s.mapped_extra&&
            s.swapped_active===s.mapped_active&&s.active_symmetric_difference===0&&s.material_six_jet_max.length===6&&
            o.operator_identity===report.operator&&o.source_rule==='g5t512','Changed mapped material state or actuator '+key);
        states[key]={shell_field:s.target_x,original_pose_and_fingers:s.source_extra,mapped_pose_and_fingers:s.mapped_extra,
          six_jet_rms:s.material_six_jet_rms,six_jet_max:s.material_six_jet_max,
          active_nodes:s.active_nodes,swapped_active:s.swapped_active,actual_active:s.mapped_active,
          active_set_symmetric_difference:s.active_symmetric_difference,source_gradient_inf:s.source_projected_inf,
          mapped_gradient_inf:o.projected_inf,potential_difference_J:s.energy_difference_J,opening_difference_N:s.opening_force_difference_N,
          shell_membrane_J:o.membrane_J,shell_bending_J:o.bending_J,shell_J:o.shell_J,contact_J:o.contact_J,
          spring_J:o.finger_J,potential_J:o.total_potential_J,opening_N:o.finger_N,travel_mm:o.finger_travel_mm,
          amplitude_ratio:o.amplitude_ratio,pose_rotation_rad:o.pose_rotation_rad,pose_translation_mm:o.pose_translation_mm};
    }
    const mode=report.compressed_negative_direction;
    check(mode.resolved&&mode.checks.length===2&&mode.checks.every(x=>x.rayleigh< -mode.source_tolerance&&x.active_nodes_changed===0),
          'Different negative direction on compressed target');
    return {producer:q,actual_synchronous_held:report.target_held,actual_free_end_held:report.source_held,
         source_release:report.source_run,source_operator:report.source_operator,target_operator:report.operator,
         polar_allowed_coordinates:641,states,compressed_negative_mode:mode,source_selected_branch:report.source_chosen,
         new_target_full_spectrum_computed:report.computed_target_spectrum,
         outer_different_band:{same_nodes:bands.same_outer_nodes,other_24_weights_identical:bands.other_24_weight_arrays_identical,
             all_checked_positions_open:bands.all_checked_positions_open,source_names:Object.keys(bands.source),target_names:Object.keys(bands.target)},
         interpretation:'The compressed equilibrium has a negative direction. Both observed descending endpoints reproduce a nearly natural unloaded shape with zero pad contact at different admissible world poses. This is a release from the measured returning 90 degree held state.'};
}
const [registration,runFile,outputFolder,target]=process.argv.slice(2);
if(!target)throw Error('node receive_contact_H060_sync90_mapped_polar_release_4f20805d.mjs registration.json run.json output_folder result.json');
const q=JSON.parse(readFileSync(registration));
function read(path,ref){const b=readFileSync(path);if(b.length!==ref.bytes||createHash('sha256').update(b).digest('hex')!==ref.sha256)throw Error('Different file '+path);return JSON.parse(b);}
const r=read(runFile,{bytes:q.receipt_bytes,sha256:q.receipt_sha256}),f={};
for(const [n,info] of Object.entries(q.members)){if(r.outputs[n].sha256!==info.sha256)throw Error('Changed member '+n);f[n]=read(join(outputFolder,n),info);}
writeFileSync(target,JSON.stringify(receive(q,r,f['mapped_polar_release.json'],f['both_native_outer_bands.json']),null,2)+'\n');
