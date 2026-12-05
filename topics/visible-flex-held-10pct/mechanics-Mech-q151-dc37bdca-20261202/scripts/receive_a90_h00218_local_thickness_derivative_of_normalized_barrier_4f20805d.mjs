import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

function collect(p){
    const need=(ok,msg)=>{if(!ok)throw Error(msg)}
    const h=p.h_mm,ref=p.reference
    need(h>0&&p.angle_deg===90&&p.roots.saddle.common_starting_checkpoint===p.roots.minimum.common_starting_checkpoint,
        'Different wall or unlinked pair')
    const B=ref.isometric_bending_J_at_this_wall
    need(Math.abs(B-ref.reference_Ub_J*(h/ref.reference_wall_mm)**3)<=2e-15*B,'Prescribed isometric bending reference changed')
    const by_rule={}
    for(const tag of ['G3','G5']){
        const levels={}
        for(const role of ['saddle','minimum']){
            const root=p.roots[role],s=root.source_levels[tag],resolution=root.local_resolution
            need(Number.isFinite(s.dr_dh_N_per_mm)&&s.source_blocks===(tag==='G3'?328:556)&&
                s.section_gradient_inf<2e-5&&s.fixed_section_lambda_min>0&&Math.sign(s.k_N_per_mm)===(role==='saddle'?-1:1),
                'Different fixed section or radial type')
            const r=s.relaxed_force_N,k=s.k_N_per_mm,rh=s.dr_dh_N_per_mm
            const energy=s.observables
            // At stationary constrained sections r_h=(r+2r_b)/h and r=r_m+r_b.
            // A force times 1 mm contributes 0.001 J.
            const membrane_slope=(3*r-h*rh)/2000
            const C_h=-rh/k
            levels[role]={source_state_sha256:s.state_sha256,C_mm:root.C_mm,
                linearized_position_resolution_mm:resolution.linearized_distance_mm,
                membrane_J:energy.membrane_J,bending_J:energy.bending_J,
                relaxed_amplitude_force_N:r,measured_radial_stiffness_N_per_mm:k,
                reaction_wall_derivative_N_per_mm:rh,root_continuation_dC_dh:C_h,
                fixed_section_membrane_slope_J_per_mm:membrane_slope,
                membrane_energy_position_scale_J:Math.abs(membrane_slope)*resolution.linearized_distance_mm,
                radial_residual_motion_scale_J_per_mm:Math.abs(r*C_h)/1000}
        }
        const {saddle,minimum}=levels,bar=p.barrier[tag]
        const delta_m=saddle.membrane_J-minimum.membrane_J,delta_b=saddle.bending_J-minimum.bending_J
        need(Math.abs(delta_m-bar.membrane_difference_J)<=1e-21&&Math.abs(delta_b-bar.bending_difference_J)<=1e-21&&
            Math.abs((delta_m+delta_b)-bar.saddle_minus_well_J)<=2e-21&&bar.saddle_minus_well_J>0,'Barrier or components changed')
        const pos=saddle.membrane_energy_position_scale_J+minimum.membrane_energy_position_scale_J
        by_rule[tag]={original_section_and_root_readings:levels,barrier_J:bar.saddle_minus_well_J,
            delta_membrane_J:delta_m,delta_bending_J:delta_b,barrier_over_B:bar.saddle_minus_well_J/B,
            stationary_branch_d_deltaU_dh_J_per_mm:(delta_m+3*delta_b)/h,
            stationary_branch_d_ratio_d_log_h:-2*delta_m/B,stationary_branch_d_ratio_dh_per_mm:-2*delta_m/(h*B),
            summed_radial_position_scale_for_delta_membrane_J:pos,
            relative_position_scale_for_delta_membrane:pos/Math.abs(delta_m),
            corresponding_scale_for_d_ratio_d_log_h:2*pos/B,
            measured_radial_residual_motion_scale_for_d_ratio_d_log_h:h/B*(
                saddle.radial_residual_motion_scale_J_per_mm+minimum.radial_residual_motion_scale_J_per_mm)}
    }
    return{angle_deg:p.angle_deg,h_mm:h,reference_bending_J:B,by_rule,
        identities:{stationary_energy:'For U(h,x)=h M(x)+h^3 K(x) on a smooth stationary branch at positive thickness and fixed material frame, dU/dh=(U_m+3 U_b)/h.',
            normalized_barrier:'For B_iso proportional to h^3 and R=(U_saddle-U_minimum)/B_iso, dR/dln(h)=-2(U_m,saddle-U_m,minimum)/B_iso.',
            position_scale:'The relaxed unit-amplitude tangent gives dU_m/dC=(3r-h*r_h)/2000 in J/mm when r is in N and h,C are in mm. The two measured root position estimates multiply the absolute slopes.'},
        interpretation:'In the measured K65/M9+24 space, the local stationary-branch estimate of dR/dln(h) is negative near h=0.00218 mm. Reduction of thickness locally raises the normalized energy barrier.',
        resolution_scope:'The root-position propagation and residual-motion estimates use a local linear model. They do not bound all discretization or transverse errors. No second thickness, adjacent displacement order, finite interval of monotonicity, critical thickness, or h→0 limit is inferred.',
        physical_updates:0}
}

const base=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const reg=JSON.parse(readFileSync(resolve(base,process.argv[2]||'parameters/a90_h00218_local_thickness_derivative_of_normalized_barrier_4f20805d.json'),'utf8'));
const raw=readFileSync(resolve(base,reg.input[0]));
if(createHash('sha256').update(raw).digest('hex')!==reg.input[1])throw Error('Different measured root pair');
writeFileSync(resolve(base,reg.output),JSON.stringify(collect(JSON.parse(raw)),null,2)+'\n');
