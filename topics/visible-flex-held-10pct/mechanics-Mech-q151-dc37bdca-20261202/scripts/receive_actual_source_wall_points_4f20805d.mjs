import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';

export function receive(p,read,sha) {
    const need=(v,why)=>{if(!v)throw Error(why)};
    const dir=p.path+'/output/';
    const signed=(n,h)=>{const s=read(dir+n);need(sha(s)===h,'Different small physical receipt '+n);return JSON.parse(s)};
    const w=signed('wall_results.json',p.wall_results_sha256);
    need(w.angle_deg===p.degree&&w.target_K===p.K&&w.M===5&&w.actual_h_mm>0&&w.kind===p.kind&&w.side===p.side&&
         !w.new_center_computed,'Different source or physical control');
    const points={};
    for(const [label,levels] of Object.entries(w.points)){
        points[label]={};
        for(const [level,item] of Object.entries(levels)){
            const prefix=item.state.split('/').slice(0,-2).join('/');
            const d=signed(prefix+'/progress.json',item.progress_sha256);
            need(d.status===item.status&&d.h_mm===item.h_mm&&d.C_mm===item.C_mm&&d.x_sha256===item.x_sha256&&
                 d.checkpoint_sha256===item.npz_sha256&&prefix+'/'+d.checkpoint_file===item.state&&
                 d.K===p.K&&d.M===5&&d.angle_deg===p.degree&&d.order===Number(level.slice(1)),'Different physical state');
            const o=d.latest_observation;
            if(item.status==='solved'){
                const gate=d.solver_tolerances;
                need(o.fixed_section_minimum_resolved&&o.all_fixed_coefficients===33*p.K+7&&o.negative===0&&o.near_zero===0&&
                    o.projected_inf<=gate.inner&&o.min_area_ratio>0&&o.registration_min_eigen_mm2>0&&o.gauge_inf<1e-8,
                    'Wrong solved fixed section');
                if(d.mode==='reaction_root')need(o.radial_type===label&&Math.max(Math.abs(o.force_N),Math.abs(o.relaxed_radial_force_N))<gate.force,'Wrong signed force root');
            }
            const info={state:item.state,state_sha256:item.npz_sha256,x_sha256:item.x_sha256,progress_sha256:item.progress_sha256,
                status:d.status,mode:d.mode,C_mm:d.C_mm,h_mm:d.h_mm,full_section_index_sha256:d.source_block_coverage?.full_section?.index_sha256,
                complete_blocks:d.source_block_coverage?.full_section?.completed_blocks};
            if(o)Object.assign(info,Object.fromEntries(['force_N','relaxed_radial_force_N','k_N_per_mm','direct_schur_N_per_mm',
                'radial_type','projected_inf','all_fixed_coefficients','fixed_section_lambda_min','energy_J','membrane_J','bending_J',
                'mid_abs','exterior_abs','interior_abs','dr_dh_N_per_mm'].filter(q=>q in o).map(q=>[q,o[q]])));
            points[label][level]=info;
        }
    }
    let result={source:p,physical_h_mm:w.actual_h_mm,center_h_mm:w.center_h_mm,points,reopened_checkpoint_binaries:false,
        large_source_manifest_read_via_connector:false,K_or_M_convergence_established_for_this_barrier:false};
    if(p.kind==='bracket'){
        const c=w.conditional_side;
        result.side_qualified=c.both_rules_side_qualified;
        if(result.side_qualified){
            need(c.minimum_observed_side_margin_N>c.force_resolution_floor_N&&c.G3.sign_and_inertia_conditions_met&&
                c.G5.sign_and_inertia_conditions_met,'Unresolved fixed-wall signs');
            result.side_gates={G3:c.G3,G5:c.G5,minimum_observed_side_margin_N:c.minimum_observed_side_margin_N,
                source_rule_force_difference_N:c.source_rule_force_difference_N,force_resolution_floor_N:c.force_resolution_floor_N};
            result.delta_energy_G3_G5=c.lower_barrier_adjacent_rule_check??null;
            if(p.side==='lower'){
                const lo=points.saddle.G3.energy_J-points.minimum.G3.energy_J;
                const hi=points.saddle.G5.energy_J-points.minimum.G5.energy_J;
                const check=result.delta_energy_G3_G5;
                need(check&&check.G3_J===lo&&check.G5_J===hi&&check.absolute_difference_J===Math.abs(hi-lo)&&
                     check.relative_to_abs_G5===Math.abs(hi-lo)/Math.abs(hi)&&check.adjacent_2pct===(check.relative_to_abs_G5<=.02)&&
                     !check.included_in_side_or_thickness_gate,'Different observed saddle-to-well source difference');
            }
        }
    }else{
        const b=w.common_wall_barrier;
        result.real_pair_both_rules=b.real_pair_both_rules;
        if(b.real_pair_both_rules){
            const levels={};
            for(const rule of ['G3','G5']){
                const x=points.saddle[rule],y=points.minimum[rule],h=w.actual_h_mm;
                const delta=x.energy_J-y.energy_J,dm=x.membrane_J-y.membrane_J,db=x.bending_J-y.bending_J;
                const B=.168745121242193*(h/.6)**3;
                need(x.C_mm<y.C_mm&&x.k_N_per_mm<0&&y.k_N_per_mm>0&&x.h_mm===y.h_mm&&
                    delta===b[rule].saddle_minus_well_J&&b[rule].ratio_to_prescribed===delta/B&&
                    Math.abs(delta-(dm+db))<=1e-13*Math.max(Math.abs(x.energy_J),Math.abs(y.energy_J)),
                    'Different physical saddle/well comparison');
                levels[rule]={barrier_J:delta,delta_membrane_J:dm,delta_bending_J:db,prescribed_bending_J:B,
                    barrier_over_prescribed:delta/B,stationary_barrier_slope_J_per_mm:(dm+3*db)/h,
                    stationary_ratio_slope_per_mm:-2*dm/(h*B)};
            }
            const v=Math.abs(levels.G5.barrier_J-levels.G3.barrier_J)/Math.abs(levels.G5.barrier_J);
            need(v===b.barrier_G3_G5_relative_to_abs_G5&&b.barrier_source_2pct===(v<=.02),'Wrong difference denominator');
            result.common_absolute_wall={levels,barrier_G3_G5_absolute_J:b.barrier_G3_G5_absolute_J,
                barrier_G3_G5_relative_to_abs_G5:v,barrier_source_2pct:b.barrier_source_2pct,thin_limit_verified:false};
        }
    }
    return JSON.stringify(result,null,2)+'\n';
}
if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
    const [input,base,out]=process.argv.slice(2),p=JSON.parse(readFileSync(input,'utf8'));
    const result=receive(p,n=>readFileSync(join(base,n),'utf8'),s=>createHash('sha256').update(s).digest('hex'));
    mkdirSync(out,{recursive:true});writeFileSync(join(out,p.result_file),result);
}
