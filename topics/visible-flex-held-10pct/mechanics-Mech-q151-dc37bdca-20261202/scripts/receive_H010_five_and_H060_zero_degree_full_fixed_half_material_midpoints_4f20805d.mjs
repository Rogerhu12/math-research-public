import { readFileSync } from 'node:fs'
import { execFileSync } from 'node:child_process'
import { resolve } from 'node:path'
import { pathToFileURL } from 'node:url'
import { createHash } from 'node:crypto'

export function receive(plan,docs){
    function check(v,reason){if(!v)throw Error(reason)}
    const metrics=['total_J','membrane_J','bending_J','C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm',
        'quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs']
    function comparison(data,first,second){
        const absolute=[],relative_to_finer=[],passes=[]
        for(const k of metrics){
            const d=data[k],v=Math.abs(d.first-d.second),f=d.second===0?null:v/Math.abs(d.second)
            check((!first||d.first===first[k])&&d.second===second[k]&&v===d.abs_difference&&
                f===d.relative_to_second&&(f===null?d.zero_denominator:d.passes_2pct===(f<=.02)),'Different comparison '+k)
            absolute.push(v);relative_to_finer.push(f);passes.push(d.passes_2pct)
        }
        return {absolute,relative_to_finer,passes,passed:passes.filter(x=>x===true).length}
    }
    const cases=[]
    for(const owner of plan.cases){
        const get=k=>docs[owner.sources[k].path],p=get('projection'),id=get('identity'),equator=get('equator')
        const shared=owner.h_mm===.1
        const row={h_mm:owner.h_mm,run_id:owner.run_id,job_id:owner.job_id,archive_id:owner.archive_id,
            archive_sha256:owner.archive_sha256,by_degree:{},G5_space_passed:0,source_passed:0}
        if(shared){
            check(p.h_mm===id.h_mm&&p.fixed_directions===3037&&p.source_blocks.G3.block_count===328&&
                p.source_blocks.G5.block_count===556&&equator.seed_degrees.length===37&&equator.maximum_row_error<1e-8,'Different H010 source')
            row.original_source={G3:p.source_blocks.G3.sha256,G5:p.source_blocks.G5.sha256,
                maximum_seed_error:equator.maximum_seed_error,maximum_row_error:equator.maximum_row_error}
        }else{
            const b=get('border'),alt=get('two_h')
            check(p.contract===id.contract&&b.contract===p.contract&&p.fixed_and_body.fixed_C_S.rank===36&&p.fixed_and_body.six_pose.rank===36&&
                b.final_full_relative===p.G3_full_reference_action_relative&&b.final_full_relative<=b.full_relative_gate&&
                b.G3_current_field_blocks_reused===328&&b.G5_current_field_blocks_reused===556&&!b.saved_original_current_work_changed&&
                alt.used_as_target_operator===false&&equator.source_native_arrays_count===53&&equator.registered_seed_angles.length===37,
                'Different H060 current material operator')
            row.reference_action={old_error:b.original_full_relative,corrected_error:b.final_full_relative,gate:b.full_relative_gate,
                measured_groups:b.measured_again,current_blocks_reused:[328,556],corrected_cross:b.updated_cross_sha256,corrected_self:b.updated_self_block_sha256,
                other_reference_weights:alt.weights,other_reference_error:alt.full_action_difference_relative,other_reference_used:false}
        }
        for(const degree of owner.degrees){
            const m=get(String(degree)),base=shared?p.original_fields[degree]:p.actual_old_x
            check(m.degree===degree&&m.h_mm===owner.h_mm&&m.physical_coefficients===3045&&m.measured_fixed_directions===3037&&
                m.full_3037_source_stationarity===true&&m.source_stationarity&&m.original_field_reused&&m.correction_iterations===0&&
                m.displacement_spaces[0]===3009&&m.displacement_spaces[1]===3045,'Different stationary field')
            const checkpoint=get('correction_'+degree)
            check(checkpoint.contract===m.contract&&checkpoint.source===m.current_source&&checkpoint.history.length===0&&
                ['member','x_sha256','g_sha256','sha256','iteration'].every(k=>checkpoint.field[k]===m.actual_field[k]),'Different final original coefficient or gradient checkpoint')
            const f={target_C_mm:m.target_C_mm,old_x_3009:base,actual_field:m.actual_field,by_rule:{},fixed_directions:m.measured_fixed_directions,
                original_field_reused:m.original_field_reused,iterations:m.correction_iterations}
            for(const tag of ['G3','G5']){
                const s=m.measured_sources[tag],old=shared?p.by_angle[degree][tag]:p.embedded_field[tag],arc=s.archive,n=tag==='G3'?328:556
                const src=s.current_force_provenance
                check(s.projected_inf<=s.stationarity_gate&&s.stationarity_pass&&s.constraint_pose_pass&&s.qualified&&old.qualified&&
                    arc.field_sha256===base&&arc.blocks===n&&arc.joined_gradient_sha256===old.archive.joined_gradient_sha256&&
                    s.prior_3001_inf===old.prior_3001_inf&&s.added_inf===old.added_inf&&
                    (shared?(src.old_gradient===arc.joined_gradient_sha256&&src.shared_sweep.sha256===p.source_blocks[tag].sha256):
                    (src.old_force_sha256===arc.joined_gradient_sha256&&src.blocks===n)),'Different material force for '+degree+tag)
                f.by_rule[tag]={values:metrics.map(k=>s[k]),gradient_3009:arc.joined_gradient_sha256,
                    added_source:shared?src.shared_sweep.sha256:src.sha256,projected_inf:s.projected_inf,stationarity_gate:s.stationarity_gate,
                    source_blocks:n,material_space:comparison(m.held_and_midpoint_comparison[tag],null,s)}
            }
            f.between_rules=comparison(m.between_two_integrations,m.measured_sources.G3,m.measured_sources.G5)
            row.by_degree[degree]=f
            row.G5_space_passed+=f.by_rule.G5.material_space.passed
            row.source_passed+=f.between_rules.passed
        }
        cases.push(row)
    }
    return {metrics,displacement_spaces:[3009,3045],cases}
}
if(process.argv[1]&&import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
    const base=resolve(process.argv[2]??'.'),p=JSON.parse(readFileSync(resolve(base,'parameters/H010_five_and_H060_zero_degree_full_fixed_half_material_midpoints_4f20805d.json'))),docs={}
    for(const c of p.cases)for(const s of Object.values(c.sources)){
        let data
        try{data=readFileSync(resolve(base,s.path))}catch{data=execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000})}
        if(data.length!==s.bytes||createHash('sha256').update(data).digest('hex')!==s.sha256)throw Error(s.path)
        docs[s.path]=JSON.parse(data)
    }
    process.stdout.write(JSON.stringify(receive(p,docs),null,2)+'\n')
}
