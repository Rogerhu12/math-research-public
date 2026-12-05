import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
function receive(p,docs){
    function check(v,message){if(!v)throw new Error(message);}
    function same(x,y){return JSON.stringify(x)===JSON.stringify(y);}
    const {fold,M9,M11_middle}=docs;
    const common=M11_middle.shared_middle;
    check(fold.source_branch[1]===p.sources.M11_middle.sha256 && fold.status==='two_source_local_fold_candidates' &&
        fold.physical_dimensions===4524 && fold.fixed_C_S_dimensions===4516 &&
        common.G5_state===fold.initial.common_middle.G5_state && common.reaction_sign===-1 &&
        fold.initial.linked_higher_section.parent===common.G5_state && fold.initial.linked_higher_section.continuation_accepted &&
        M9.status==='two_source_local_fold_candidates' && M9.degree===90 && M9.fixed_section_dimension===3736,
        'Different finite branch, physical space, or fold report');
    const known=new Set([common.G5_state]);
    const last={};
    for(const v of fold.trials){
        check(known.has(v.source_parent),'Disconnected source section');
        known.add(v.npz_sha256);
        last['G'+v.order]=v;
    }
    const compare=(a,b)=>({M9:a,M11:b,absolute_difference:Math.abs(b-a),
        relative_to_M11:b===0?null:Math.abs(b-a)/Math.abs(b),passes_2pct:b===0?null:Math.abs(b-a)/Math.abs(b)<=.02});
    const source_centers={},comparison={};
    const metrics=['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'];
    for(const [tag,n] of [['G3',328],['G5',556]]){
        const cur=fold.measured_centers[tag],src=docs[tag+'_progress'],H=docs[tag+'_full'],der=docs[tag+'_derivatives'];
        const ob=src.latest_observation,fixed=src.source_block_coverage.full_section,dir=cur.directional_blocks.directional_derivatives;
        check(src.status==='solved' && src.K===65 && src.M===11 && src.angle_deg===90 &&
            src.reference_seed_h_mm===.024 && src.profile_contract===fold.contract && src.checkpoint_sha256===cur.npz_sha256 &&
            src.x_sha256===cur.x_sha256 && cur.npz_sha256===last[tag].npz_sha256 &&
            src.parent.state_sha256===last[tag].source_parent && cur.C_mm===src.C_mm && cur.h_mm===src.h_mm &&
            cur.h_mm===fold.local_fold_h_mm && ob.x_sha256===cur.x_sha256 && ob.physical_coefficients===4524 &&
            ob.all_fixed_coefficients===4516 && ob.fixed_section_minimum_resolved && ob.fixed_section_lambda_min>0 &&
            cur.r_N===ob.force_N && cur.relaxed_r_N===ob.relaxed_radial_force_N && cur.k_N_per_mm===ob.k_N_per_mm &&
            cur.section_g_inf===ob.projected_inf && cur.fixed_lambda_min===ob.fixed_section_lambda_min,
            'Different actual M11 state or stability measurement '+tag);
        check(H.phase==='full_section' && H.completed===n && H.total===n && fixed.completed_blocks===n &&
            fixed.contract_sha256===H.contract_sha256 && fixed.index_sha256===p.sources[tag+'_full'].sha256 &&
            der.phase==='directional_derivatives' && der.completed===n && der.total===n && dir.completed_blocks===n &&
            dir.contract_sha256===der.contract_sha256 && dir.index_sha256===p.sources[tag+'_derivatives'].sha256 &&
            cur.physical_rank.fold_rank_resolved && cur.physical_rank.transverse_dr_dh && cur.physical_rank.transverse_dk_dC &&
            cur.physical_rank.scaled_singular_values_N[1]>cur.physical_rank.scaled_observed_derivative_error_bound_N &&
            cur.dr_dh_N_per_mm>0 && cur.dk_dC_N_per_mm2>0,'Incomplete source blocks or unresolved physical rank '+tag);
        for(const key of metrics)check(cur.physical_observables[key]===ob[key],'Changed physical observable '+key);
        const old=M9.centers[tag];
        source_centers[tag]={x:cur.x_sha256,state:cur.npz_sha256,member:cur.state,parent:src.parent,
            h_mm:cur.h_mm,C_mm:cur.C_mm,order:cur.order,section_g_inf:cur.section_g_inf,
            fixed_lambda_min:cur.fixed_lambda_min,r_N:cur.r_N,relaxed_r_N:cur.relaxed_r_N,k_N_per_mm:cur.k_N_per_mm,
            dr_dh_N_per_mm:cur.dr_dh_N_per_mm,dk_dC_N_per_mm2:cur.dk_dC_N_per_mm2,dk_dh_N_per_mm2:cur.dk_dh_N_per_mm2,
            physical_rank:cur.physical_rank,linear_h_C_resolution_mm:cur.linear_h_C_resolution_mm,
            proposed_h_C_step_mm:cur.proposed_h_C_step_mm,full_tangent:cur.full_tangent,
            full_section:fixed,directional_blocks:dir,source_observables:cur.physical_observables};
        comparison[tag]={h_mm:compare(old.h_mm,cur.h_mm),C_mm:compare(old.C_mm,cur.C_mm),
            ...Object.fromEntries(metrics.map(key=>[key,compare(old.physical_observables[key],cur.physical_observables[key])]))};
    }
    check(source_centers.G5.parent.state_sha256===source_centers.G3.state &&
        fold.source_G3_G5_at_same_h_C && source_centers.G3.C_mm===source_centers.G5.C_mm &&
        same(M11_middle.shared_middle.by_rule.G5.state_sha256,common.G5_state),'Different G3/G5 branch or parent');
    return {inputs:p,common_middle_G5:common.G5_state,physical_dimension:4524,fixed_section_dimension:4516,
        local_M11_fold_h_mm:fold.local_fold_h_mm,local_source_linear_h_envelope_mm:fold.local_source_linear_h_envelope_mm,
        centers:source_centers,M9_to_M11_at_each_own_local_fold:comparison,thickness_axis_pass_2pct:comparison.G5.h_mm.passes_2pct,
        amplitude_axis_pass_2pct:comparison.G5.C_mm.passes_2pct,M11_side_validation_complete:fold.side_validation_complete,
        scope:'Relative changes use the M11 value at its own critical configuration. The two finite spaces share the original material chart and differ by the M10 and M11 Fourier modes. The local uncertainty is a linearized numerical estimate.'};
}
const base=process.argv[2] || '.';
const spec=JSON.parse(fs.readFileSync(path.join(base,'parameters/a90_two_source_M11_coupled_fold_and_M9_comparison_4f20805d.json'),'utf8'));
const docs={};
for(const [key,src] of Object.entries(spec.sources)){
    const file=path.join(base,src.path);
    const bytes=fs.existsSync(file)?fs.readFileSync(file):execFileSync('git',['-C',base,'show',src.ref+':./'+src.path],{maxBuffer:100000});
    if(bytes.length!==src.bytes || createHash('sha256').update(bytes).digest('hex')!==src.sha256)throw Error('Changed input '+src.path);
    docs[key]=JSON.parse(bytes);
}
process.stdout.write(JSON.stringify(receive(spec,docs),null,2)+'\n');
