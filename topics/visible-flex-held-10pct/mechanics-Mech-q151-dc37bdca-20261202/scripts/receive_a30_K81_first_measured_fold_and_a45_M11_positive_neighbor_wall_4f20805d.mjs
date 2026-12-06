import {readFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'

export function receive(p,docs){
    function require(ok,why){if(!ok) throw Error(why)}
    const result=[]
    for(const [i,c] of p.cases.entries()){
        const get=k=>docs[c.sources[k].path]
        const r=get('report'), id=get('identity'), mat=get('material'), fold=i===0
        const order=fold?9:11,K=fold?81:65,degree=fold?30:45,physical=fold?4656:4524,fixed=physical-8
        require(id.contract===r.contract && mat.natural_h_mm===(fold?.05:.034),'Different study identity or natural metric')
        const row=fold?null:r.local_minimum_steps.at(-1), levels={}
        let previous=null
        for(const [tag,rule,count] of [['G3',3,328],['G5',5,556]]){
            const m=get(tag+'_progress'), ix=get(tag+'_H'), di=get(tag+'_derivative'), o=m.latest_observation
            const h=m.source_block_coverage.full_section
            const cval=fold?r.measured_centers[tag]:row.by_rule[tag]
            const d=fold?cval.directional_blocks.directional_derivatives:row.local_curvature[tag].k_C.source_blocks.fixed_wall_k_C
            const state=fold?cval.npz_sha256:cval.state_sha256
            require(m.status==='solved' && m.K===K && m.M===order && m.order===rule && m.angle_deg===degree &&
                m.profile_contract===id.contract && m.x_sha256===cval.x_sha256 && o.x_sha256===cval.x_sha256 &&
                m.C_mm===cval.C_mm && m.h_mm===cval.h_mm && m.checkpoint_sha256===state &&
                o.physical_coefficients===physical && o.all_fixed_coefficients===fixed && o.fixed_section_minimum_resolved &&
                o.force_N===(fold?cval.r_N:cval.force_N) && o.k_N_per_mm===cval.k_N_per_mm,
                'Different physical endpoint, tangent or source rule')
            require(ix.phase==='full_section' && ix.completed===count && ix.total===count && h.completed_blocks===count &&
                h.index_sha256===c.sources[tag+'_H'].sha256 && ix.contract_sha256===h.contract_sha256 &&
                di.phase===(fold?'directional_derivatives':'fixed_wall_k_C') && di.completed===count && di.total===count &&
                d.completed_blocks===count && di.contract_sha256===d.contract_sha256 && d.index_sha256===c.sources[tag+'_derivative'].sha256,
                'Different original full tangent or directional source coverage')
            if(previous) require(m.parent.state_sha256===previous,'Broken G3 to G5 predecessor')
            previous=state
            if(fold) require(cval.physical_rank.fold_rank_resolved && cval.dr_dh_N_per_mm===o.dr_dh_N_per_mm,
                'Unresolved fold rank or transverse derivative')
            else require(Object.keys(m.parent).length===Object.keys(row.parent[tag]).length && Object.keys(m.parent).every(k=>m.parent[k]===row.parent[tag][k]),'Different fixed wall predecessor')
            levels[tag]={h_mm:m.h_mm,C_mm:m.C_mm,state:state,x_sha256:m.x_sha256,parent:m.parent,
                H_index:h.index_sha256,derivative_index:d.index_sha256,completed_blocks:count,
                section_g_inf:o.projected_inf,fixed_lambda_min:o.fixed_section_lambda_min,force_N:o.force_N,
                relaxed_force_N:o.relaxed_radial_force_N,k_N_per_mm:o.k_N_per_mm,dr_dh_N_per_mm:o.dr_dh_N_per_mm,
                dk_dC_N_per_mm2:fold?cval.dk_dC_N_per_mm2:row.local_curvature[tag].k_C.richardson,
                U_J:o.energy_J,Um_J:o.membrane_J,Ub_J:o.bending_J,
                mid_abs:o.mid_abs,exterior_abs:o.exterior_abs,interior_abs:o.interior_abs,
                ...(fold?{rank:cval.physical_rank,linear_resolution_mm:cval.linear_h_C_resolution_mm,
                         H_sha256:cval.full_tangent.H_sha256,w_sha256:cval.full_tangent.radial_tangent_sha256,
                         vh_sha256:cval.full_tangent.wall_tangent_sha256}:
                    {k_C_halved_steps:row.local_curvature[tag].k_C.half,
                     k_C_coarse:row.local_curvature[tag].k_C.coarse,
                     correction:r.minimum.linear_position_and_quadratic_force_offsets[tag]})}
        }
        let wall
        if(fold){
            require(r.status==='two_source_local_fold_candidates' && r.source_G3_G5_at_same_h_C &&
                r.local_fold_h_mm===levels.G5.h_mm && r.local_fold_h_mm===levels.G3.h_mm &&
                levels.G3.C_mm===levels.G5.C_mm && r.converged_critical_h_mm===null,'Different fold classification')
            wall={local_fold_h_mm:r.local_fold_h_mm,linear_h_envelope_mm:r.local_source_linear_h_envelope_mm,
                side_validation_complete:r.side_validation_complete,neighboring_space_verified:r.displacement_space_convergence_verified,
                converged_critical_h_mm:r.converged_critical_h_mm}
        }else{
            require(r.status==='positive_measured_local_minimum' && r.relative_wall===1.01 && r.target_h_mm===r.local_fold_h_mm*1.01 &&
                row.h_mm===r.target_h_mm && r.minimum.measured_reaction_sign===1 && r.minimum.measured_force_interval_N[0]>0 &&
                r.flank_steps.lower_C.length===0 && r.flank_steps.upper_C.length===0 && !r.global_minimum_certified,'Different positive wall classification')
            wall={local_fold_h_mm:r.local_fold_h_mm,test_wall_h_mm:r.target_h_mm,ratio:r.relative_wall,
                  local_minimum:r.minimum,flank_steps:r.flank_steps,global_minimum_certified:r.global_minimum_certified}
        }
        result.push({archive_id:c.archive_id,archive_sha256:c.archive_sha256,archive_bytes:c.archive_bytes,run:c.run,job:c.job,
            original_report_sha256:c.sources.report.sha256,degree,K,M:order,physical,fixed,natural_h_mm:mat.natural_h_mm,
            status:r.status,...wall,by_rule:levels})
    }
    return {schema:'q151-a30-K81-fold-and-a45-M11-positive-side-v1',cases:result}
}
if(process.argv[1] && import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
    const base=resolve(process.argv[2]??'.')
    const p=JSON.parse(readFileSync(resolve(base,'parameters/a30_K81_first_measured_fold_and_a45_M11_positive_neighbor_wall_4f20805d.json')))
    const docs={}
    for(const c of p.cases) for(const s of Object.values(c.sources)){
        let raw
        try{raw=readFileSync(resolve(base,s.path))}catch{raw=execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000})}
        if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256) throw Error(s.path)
        docs[s.path]=JSON.parse(raw)
    }
    process.stdout.write(JSON.stringify(receive(p,docs),null,2)+'\n')
}
