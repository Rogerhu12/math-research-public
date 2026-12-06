import {readFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'

export function receive(p,docs){
    function check(test,msg){if(!test)throw Error(msg)}
    const get=k=>docs[p.sources[k].path]
    const m=get('manifest'),sum=get('summary'),identity=get('identity'),state=identity.inputs
    check(m.solver_step==='success' && Number(m.run_id)===p.archive.run_id && m.source_sha===p.archive.source_commit &&
        p.archive.archive_name.endsWith('-1-'+m.case) && get('stop').kind==='TimeoutError' &&
        state.plan===get('stop').plan_sha256 && m.job.args.includes(state.plan),'Different original calculation')
    for(const [key,spec] of Object.entries(p.sources)){
        if(key==='manifest')continue
        const info=m.outputs[spec.path.split('/output/')[1]]
        check(info.bytes===spec.bytes && info.sha256===spec.sha256,'Changed original source '+key)
    }
    const indices=Array.from({length:24},(_,i)=>i).filter(i=>i!==12)
    check(state.degree===sum.degree && sum.degree===30 && state.h_mm===sum.h_mm && sum.h_mm===.6 &&
        state.physical===3009 && state.fixed_directions===3001 && sum.input_count===25 &&
        identity.contract===sum.contract && JSON.stringify(sum.new_controls)===JSON.stringify(indices) &&
        indices.every(i=>sum.embedded_stationarity_by_i[i]===false && sum.pending.includes(i)) &&
        Object.keys(sum.results).length===0 && sum.original_parent_chain_preserved &&
        sum.corrected_path_continuation_between_distinct_C_established===false,'Different actual control status')
    const sources={}
    for(const [tag,blocks] of [['G3',328],['G5',556]]){
        const s=get(tag),member=m.outputs['embedded_sources/'+tag+'.npz'],fields={}
        check(Object.keys(s.field_records).length===23 && s.source_npz_sha256===member.sha256 &&
            s.completed_blocks===blocks && state.source_rules[tag==='G3'?0:1].order===Number(tag[1]),'Wrong material source coverage')
        for(const i of indices){
            const r=s.field_records[i]
            check(r.source_contract===s.contract && r.field_sha256===state.original_fields[i][0] &&
                r.actual_full_cartesian_new_directions===24 && r.canonical_dictionary_work_witnesses===15 &&
                r.constraint_and_strain_observables.min_area_ratio>0,'Different embedded coefficient field or virtual work')
            fields[i]=r.joined_gradient_sha256
        }
        sources[tag]={completed_blocks:blocks,original_native_gradient_reused_at_same_x:Object.values(s.field_records).filter(x=>x.original_bank!==null).length,
            source_contract:s.contract,accumulator_npz:member.sha256,complete_joined_gradient_sha256:fields}
    }
    const sameFieldQuadrature={}
    const keys=['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs']
    for(const key of keys){
        let passing=0,worst=null
        for(const i of indices){
            const g3=get('G3').field_records[i].constraint_and_strain_observables[key]
            const g5=get('G5').field_records[i].constraint_and_strain_observables[key]
            check(Number.isFinite(g3)&&Number.isFinite(g5)&&g5>0,'Invalid original energy or absolute strain '+key)
            const absolute=Math.abs(g3-g5),relative=absolute/Math.abs(g5)
            if(relative<=.02)passing++
            if(worst===null||relative>worst.relative_to_G5){
                worst={i,field_sha256:state.original_fields[i][0],G3:g3,G5:g5,absolute,relative_to_G5:relative}
            }
        }
        sameFieldQuadrature[key]={compared:indices.length,passing_2pct:passing,worst}
    }
    const controls={}
    for(const i of [0,11,13]){
        const e=get('i'+i),parent=state.original_fields[i]
        check(e.contract===identity.contract && e.parent.sha256===parent[1] &&
            e.parent.field.x_sha256===parent[0] && e.stationary===false,'Different loaded amplitude parent')
        const amplitudes={}
        for(const tag of ['G3','G5']){
            const r=e.source[tag]
            check(r.archive.joined_gradient_sha256===sources[tag].complete_joined_gradient_sha256[i] &&
                r.all_three_stationarity_pass===false && r.constraint_pose_pass===true,'Different virtual reaction read')
            amplitudes[tag]={joined_inf:r.projected_inf,retained_inf:r.legacy_L2_retained_projected_inf,
                canonical_inf:r.canonical_fixed_projected_inf,C_mm:r.C_mm,S_mm:r.S_mm,energy_J:r.total_J}
        }
        const q=controls[i]={original_2985_field:parent[0],original_point:parent[1],target_C_mm:e.fixed_target_mm,embedded:amplitudes,
            last_correction:null}
        if(i===0)continue
        const step=get('progress'+i),cache=get('cache'+i),last=step.history.at(-1),member=m.outputs['fields/i'+i+'/corrector_resume_cache.npz']
        check(step.original.sha256===parent[1] && step.status==='G3_iteration_budget' && step.G3_valid===false &&
            step.field.iteration===last.iteration && last.iteration===cache.iteration && cache.owner.node_contract===step.contract &&
            cache.owner.physical_state_sha256===step.field.x_sha256 && m.outputs[step.field.member].sha256===step.field.npz_sha256 &&
            cache.array.sha256===member.sha256 && cache.array.gradient_sha256===member.npy_raw_payload_sha256['gradient.npy'] &&
            cache.array.inverse_sha256===member.npy_raw_payload_sha256['inverse.npy'] &&
            cache.owner.reduced_dimension===3001 && cache.has_BFGS_inverse===true,'Different actual iterate or source-gradient cache')
        q.last_correction={iteration:last.iteration,field:step.field,source_G3_energy_J:last.U_J,
            projected_inf:last.full_inf,retained_inf:last.retained_L1_inf,G3_stationary:false,
            numerical_source_cache:cache.array,step_history_rows:step.history.length,
            accepted_full_step_G3_PCG:step.history.filter(s=>s.accepted_direction==='G3-short-PCG'&&s.accepted_step===1).length}
    }
    return {archive:p.archive,h_mm:.6,angle_deg:30,source_contract:identity.contract,
        material_spaces:[2985,3009],fixed_C_and_S_directions:3001,actual_embedded_controls:indices,
        completed_sources:sources,quadrature_at_the_original_coefficient_fields:sameFieldQuadrature,embedded_three_projection_passes:0,corrected_double_source_controls:[],
        targeted_peak_and_valley_controls:controls,corrector_stop:sum.stopped,
        old_declared_half:sum.existing_joint_midpoint,old_declared_zero:sum.original_zero,
        measured_search_cost:{HVP_calls:get('krylov').physical_HVPs,HVP_seconds:get('krylov').physical_HVP_seconds,
          scalar_trial_calls:get('trials').energy_only_sweeps,scalar_trial_seconds:get('trials').energy_only_seconds},
        accepted_joined_curve_or_barrier:null}
}
if(process.argv[1] && import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
    const base=resolve(process.argv[2]??'.')
    const p=JSON.parse(readFileSync(resolve(base,'parameters/H060_fixed30_twenty_three_actual_embedded_sources_and_two_valley_iterates_4f20805d.json')))
    const docs={}
    for(const s of Object.values(p.sources)){
        let raw
        try{raw=readFileSync(resolve(base,s.path))}catch{raw=execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000})}
        if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256) throw Error(s.path)
        docs[s.path]=JSON.parse(raw)
    }
    process.stdout.write(JSON.stringify(receive(p,docs),null,2)+'\n')
}
