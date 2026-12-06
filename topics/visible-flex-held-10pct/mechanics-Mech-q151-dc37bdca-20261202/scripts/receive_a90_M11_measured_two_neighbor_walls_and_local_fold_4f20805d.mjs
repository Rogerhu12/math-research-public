import {readFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'

export function receive(p,docs) {
    function require(ok,why) { if (!ok) throw Error(why) }
    const get=key=>docs[p.sources[key].path], equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b)
    const c=p,r=get('report'),id=get('identity'),registration=get('registration')
    const src=r.source,fold=get('center'), thin=get('thinner').M11, parent=fold.centers.G5
    const levels={}, K=65,order=11,degree=90,physical=4524,fixed=4516
    require(src.K===K && src.M===order && src.angle_deg===degree && src.study===id.contract && src.study===r.contract &&
        registration.relative_wall===1.01 && registration.target_h_mm===r.target_h_mm && r.relative_wall===1.01 &&
        r.parent===registration.parent_state_sha256 && r.parent===parent.state &&
        r.measured_fold_source[1]===p.sources.center.sha256 && registration.measured_fold[1]===p.sources.center.sha256 &&
        r.local_fold_h_mm===fold.local_M11_fold_h_mm && r.target_h_mm===r.local_fold_h_mm*1.01 &&
        equal(r.parent_source,fold.inputs.source) && r.side==='thicker' && src.physical_h_mm===r.target_h_mm &&
        r.original_reference_and_seed.center_G5_state===parent.state &&
        r.original_reference_and_seed.center_full_section.index_sha256===parent.full_section.index_sha256 &&
        r.original_reference_and_seed.source_tangent.H_sha256===parent.full_tangent.H_sha256 &&
        !r.original_reference_and_seed.original_G5_tangent_reassembled &&
        !r.original_reference_and_seed.source_tangent.original_full_tangent_reassembled &&
        get('material').natural_h_mm===.024 && fold.physical_dimension===physical &&
        fold.fixed_section_dimension===fixed,'Different original fixed-wall tangent or registered coordinate frame')
    require(thin.original_center.state_sha256===parent.state && thin.original_center.x_sha256===parent.x &&
        thin.original_center.h_mm===parent.h_mm && thin.local_fold_h_mm===r.local_fold_h_mm &&
        thin.wall_h_mm===.99*r.local_fold_h_mm && thin.minimum.measured_force_interval_N[1]<0 &&
        thin.measured.lower.force_interval_N[0]>0 && thin.measured.upper.force_interval_N[0]>0,
        'Different thinner-wall source and signed flanks')
    const row=r.local_minimum_steps.at(-1)
    require(id.request_sha256===p.sources.registration.sha256 && src.fixed_section===r.original_reference_and_seed.original_native_reference.fixed_basis_sha256 && row.parent.G3.state_sha256===parent.state && row.parent.G3.x_sha256===parent.x && row.parent.G3.incoming_h_mm===parent.h_mm,'Different fixed-wall frame or original G5 predecessor')
    let previous=null
    for(const [tag,rule,count] of [['G3',3,328],['G5',5,556]]){
        const m=get(tag+'_progress'), ix=get(tag+'_H'), di=get(tag+'_derivative'), o=m.latest_observation
        const h=m.source_block_coverage.full_section
        const cval=row.by_rule[tag]
        const d=row.local_curvature[tag].k_C.source_blocks.fixed_wall_k_C
        const state=cval.state_sha256
        require(m.status==='solved' && m.K===K && m.M===order && m.order===rule && m.angle_deg===degree &&
            m.profile_contract===id.contract && m.x_sha256===cval.x_sha256 && o.x_sha256===cval.x_sha256 &&
            m.C_mm===cval.C_mm && m.h_mm===cval.h_mm && m.checkpoint_sha256===state &&
            o.physical_coefficients===physical && o.all_fixed_coefficients===fixed && o.fixed_section_minimum_resolved &&
            o.force_N===cval.force_N && o.k_N_per_mm===cval.k_N_per_mm,
            'Different physical endpoint, tangent or source rule')
        require(ix.phase==='full_section' && ix.completed===count && ix.total===count && h.completed_blocks===count &&
            h.index_sha256===c.sources[tag+'_H'].sha256 && ix.contract_sha256===h.contract_sha256 &&
            di.phase==='fixed_wall_k_C' && di.completed===count && di.total===count &&
            d.completed_blocks===count && di.contract_sha256===d.contract_sha256 && d.index_sha256===c.sources[tag+'_derivative'].sha256,
            'Different original full tangent or directional source coverage')
        if(previous) require(m.parent.state_sha256===previous,'Broken G3 to G5 predecessor')
        previous=state
        require(Object.keys(m.parent).length===Object.keys(row.parent[tag]).length && Object.keys(m.parent).every(k=>m.parent[k]===row.parent[tag][k]),'Different fixed wall predecessor')
        levels[tag]={h_mm:m.h_mm,C_mm:m.C_mm,state:state,x_sha256:m.x_sha256,parent:m.parent,
            H_index:h.index_sha256,derivative_index:d.index_sha256,completed_blocks:count,
            section_g_inf:o.projected_inf,fixed_lambda_min:o.fixed_section_lambda_min,force_N:o.force_N,
            relaxed_force_N:o.relaxed_radial_force_N,k_N_per_mm:o.k_N_per_mm,dr_dh_N_per_mm:o.dr_dh_N_per_mm,
            dk_dC_N_per_mm2:row.local_curvature[tag].k_C.richardson,
            U_J:o.energy_J,Um_J:o.membrane_J,Ub_J:o.bending_J,
            mid_abs:o.mid_abs,exterior_abs:o.exterior_abs,interior_abs:o.interior_abs,
            k_C_halved_steps:row.local_curvature[tag].k_C.half,
                 k_C_coarse:row.local_curvature[tag].k_C.coarse,
                 correction:r.minimum.linear_position_and_quadratic_force_offsets[tag]}
    }

    require(r.status==='positive_measured_local_minimum' && row.h_mm===r.target_h_mm && row.C_mm===r.minimum.C_mm &&
        r.minimum.measured_reaction_sign===1 && r.minimum.measured_force_interval_N[0]>0 &&
        r.flank_steps.lower_C.length===0 && r.flank_steps.upper_C.length===0 && !r.global_minimum_certified,
        'Different measured neighboring-wall classification')
    const comparisons={}
    for(const key of ['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs']) {
        const datum=row.physical_response[key], v=row.by_rule.G5.source_observables[key],w=row.by_rule.G3.source_observables[key]
        const delta=Math.abs(v-w),rel=v?delta/Math.abs(v):null
        require(datum.G3===w && datum.G5===v && datum.absolute_difference===delta &&
            datum.relative_to_G5===rel,'Different observed endpoint response '+key)
        comparisons[key]=datum
    }
    return {schema:'q151-a90-M11-connected-fold-and-measured-neighbor-wall-pair-v1',inputs:p,
        angle_deg:degree,K,M:order,physical,fixed,local_fold_h_mm:r.local_fold_h_mm,original_center:thin.original_center,
        relative_to_finer_at_each_local_fold:fold.M9_to_M11_at_each_own_local_fold,
        neighboring_space_h_within_2pct:fold.thickness_axis_pass_2pct,
        neighboring_space_C_within_2pct:fold.amplitude_axis_pass_2pct,
        thinner_wall:{h_mm:thin.wall_h_mm,ratio:thin.relative_wall,minimum:thin.minimum,
            lower_saddle_bracket_C_mm:thin.lower_saddle_bracket_C_mm,upper_minimum_bracket_C_mm:thin.upper_minimum_bracket_C_mm},
        thicker_wall:{h_mm:r.target_h_mm,ratio:r.relative_wall,actual_C_mm:row.C_mm,minimum:r.minimum,
            source_responses:levels,comparison_G3_G5:comparisons,global_minimum_certified:r.global_minimum_certified},
        source_status:r.status}
}

if(process.argv[1] && import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
    const base=resolve(process.argv[2]??'.')
    const p=JSON.parse(readFileSync(resolve(base,'parameters/a90_M11_measured_two_neighbor_walls_and_local_fold_4f20805d.json')))
    const docs={}
    for(const s of Object.values(p.sources)){
        let raw
        try{raw=readFileSync(resolve(base,s.path))}catch{raw=execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000})}
        if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256) throw Error(s.path)
        docs[s.path]=s.format==='csv'?raw.toString('utf8'):JSON.parse(raw)
    }
    process.stdout.write(JSON.stringify(receive(p,docs),null,2)+'\n')
}
