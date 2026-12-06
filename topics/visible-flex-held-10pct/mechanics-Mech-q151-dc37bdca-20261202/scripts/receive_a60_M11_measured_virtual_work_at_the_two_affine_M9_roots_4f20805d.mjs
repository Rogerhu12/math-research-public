import {readFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'

export function receive(p,docs) {
    const get=key=>docs[p.sources[key].path]
    function check(test, why) { if(!test) throw Error(why) }
    const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b)
    const sameNumber=(a,b)=>Number.isFinite(a)&&Number.isFinite(b)&&Math.abs(a-b)<=1e-14*Math.max(Math.abs(a),Math.abs(b),1e-24)
    const r=get('report'),m=get('manifest'),old=get('old_pair').a60_affine
    const c=get('coordinates'),id=get('identity'),native=get('natural'),frame=get('retained_60_basis_replay')
    const h0=r.native.natural_reference,chord=r.affine_chord_coordinate
    check(m.run_id===String(p.producer.run_id) && m.solver_step==='success' && m.case===p.producer.case &&
        m.source_sha===p.producer.source_commit && r.source_pair[1]===p.sources.old_pair.sha256 &&
        r.common_M9_middle===old.common_middle_G5 && r.h_mm===old.h_mm && r.angle_deg===60 &&
        r.chord_coordinate_released===false && chord===old.affine_chord_coordinate && chord===r.original_chart.preserved_chord_coordinate &&
        old.physical_coefficients===3745 && old.fixed_C_S_dimensions===3736 &&
        eq(r.source_shape,[4525,4516]) && h0.retained===3745 && h0.added===780 &&
        h0.reference_h_mm===r.original_chart.old_reference_h_mm && h0.reference_h_mm===.028 &&
        frame.native===h0.old_sha256 && r.native.new_fixed_rank===4516 && r.native.old_fixed_rank===3736 &&
        native.matrices.direct.dimension===4525 && native.matrices.direct.matrix_sha256===c.natural_sha256 &&
        h0.new_sha256===c.natural_sha256 && c.contract===id.contract &&
        r.M11_critical_h_mm===null && r.M11_re_equilibrated_barrier_J===null && r.M11_fixed_section_inertia===null,
        'Different geometry, displacement space or scope')
    for(const [key,src] of Object.entries(p.sources)){
        if(key==='manifest'||key==='old_pair')continue
        const member=src.path.split('/output/')[1],info=m.outputs[member]
        check(info.sha256===src.sha256 && info.bytes===src.bytes,'Different original output '+member)
    }
    const nr=p.sources.natural.path.split('/output/')[1],naturalDirectory=nr.slice(0,nr.lastIndexOf('/')+1)
    const coords=p.sources.coordinates.path.split('/output/')[1].replace(/\.json$/,'.npz')
    check(m.outputs[coords].sha256===c.sha256 && native.matrices.direct.upper_parts.length===142 &&
        native.matrices.direct.upper_parts.every(x=>m.outputs[naturalDirectory+x.file].sha256===x.sha256) &&
        get('registered_chord_field').old_section_reference_h_mm===.028 &&
        get('registered_chord_field').same_physical_coordinate_bytes && !r.original_chart.raw_chord_status.chord_residual_resolved,
        'Different native matrix, chord or stored coordinate arrays')
    const rules={}
    for(const [tag,order,count] of [['G3',3,328],['G5',5,556]]){
        for(const [key,phase] of [['work','first_variation'],['action','selected_HVP']]){
            const raw=get(tag+'_'+key),source=r.source_coverage[tag][phase],spec=p.sources[tag+'_'+key]
            const path=spec.path.split('/output/')[1].replace(/index\.json$/,'')
            check(raw.total===count && raw.completed===count && source.completed_blocks===count &&
                source.index_sha256===spec.sha256 && source.contract_sha256===raw.contract_sha256,
                'Incomplete measured material source')
            for(const parts of Object.values(raw.members)){
                let previous=0
                for(const part of parts){
                    check(part.start===previous && part.stop>previous && part.file===part.sha256+'.npz' &&
                        m.outputs[path+part.file].sha256===part.sha256,'Different material source shard')
                    previous=part.stop
                }
            }
        }
        const endpoints={}
        for(const role of ['well','saddle']){
            const source=r.measurements[tag][role],step=r.responses[tag][role],chosen=r.selected[role]
            const named=old.by_rule[tag][role],f=get(role+'_'+tag+'_affine_frame_replay')
            const e=source.source.embedding
            check(named.state===source.source.old_state && named.x===source.source.old_x && named.energy_J===source.actual_M9_affine_energy_J &&
                named.state===f.original_state && source.source.full_section_index===f.source_index &&
                source.source.physical_witness.x_sha256===named.x && e.old_x_sha256===named.x &&
                e.new_zero_coordinates===780 && e.six_jet_relative.every(n=>n===0) && e.control_change_mm===0 &&
                source.new_raw_work_count===780 && source.retained_force_values===3745 &&
                source.retained_witness_ids.length===8 && source.retained_witness_ids.includes(3744) &&
                f.role===role && f.order===order && f.original_rank===9 && f.current_rank===9 &&
                f.fixed_chord===chord && f.radial_chord_change===0 && !Object.keys(f.failed_physical_fields).length &&
                f.response.original_full_tangent_reassembled===false,'Changed affine section, retained root or physical field')
            const g=m.outputs['M11_'+role+'_'+tag+'_force.npz'],v=m.outputs['M11_'+role+'_'+tag+'_local_direction.npz']
            check(g.sha256===source.force_array_sha256 && g.npy_raw_payload_sha256['x.npy']===e.embedded_x_sha256 &&
                v.sha256===step.direction_data_sha256 && v.npy_raw_payload_sha256['raw.npy']===chosen.chosen_direction_sha256 &&
                v.npy_raw_payload_sha256['relaxed.npy']===step.relaxed_direction_sha256 &&
                Boolean(v.npy_raw_payload_sha256['source_HVP.npy']) && chosen.source_order===5 &&
                (Math.abs(step.old_k_N_per_mm-named.k_N_per_mm)<1.e-12*Math.max(1,Math.abs(named.k_N_per_mm)) && step.old_k_N_per_mm*named.k_N_per_mm>0) && step.relaxed_stiffness>0 &&
                sameNumber(step.quadratic_step,-step.relaxed_work/step.relaxed_stiffness) &&
                sameNumber(step.quadratic_energy_change_J,-.5*step.relaxed_work**2/step.relaxed_stiffness/1000),
                'Different original measured gradient, Hessian action or relaxed response')
            endpoints[role]={M9_state:named.state,M9_x:named.x,M11_embedded_x:e.embedded_x_sha256,
                C_mm:named.C_mm,actual_energy_J:named.energy_J,retained_fixed_inf:source.retained_fixed_inf,
                new_fixed_inf:source.new_fixed_inf,new_fixed_l2:source.new_fixed_l2,full_fixed_inf:source.fixed_inf,
                amplitude_work_N:source.amplitude_work_N,retained_witness_error:source.retained_witness_error,
                energy_replay_error_J:source.energy_replay_error_J,force_npz:source.force_array_sha256,
                frame_replay:{exact_D:f.original_D===f.current_D,exact_L:f.original_L===f.current_L,
                    control_row_space_error:f.projector_error,full_tangent_sha256:f.response.H_sha256},
                selected_response:step}
        }
        rules[tag]={endpoints,completed_blocks:count,source_coverage:r.source_coverage[tag],
            M9_affine_barrier_J:old.by_rule[tag].delta_U_J}
    }
    return {schema:'q151-measured-a60-M11-two-embedded-M9-root-work-v1',inputs:p,
        h_mm:r.h_mm,angle_deg:60,native_h_mm:h0.reference_h_mm,common_M9_middle:r.common_M9_middle,
        old_physical:3745,old_fixed_CS:3736,physical:4525,fixed_CS:4516,new_directions:780,
        affine_chord_coordinate:chord,separate_chord_motion_resolved_on_original_sources:false,
        coordinate_contract:{identity:id.contract,natural_sha256:c.natural_sha256,coordinate_npz:c.sha256,
            fixed_basis_sha256:r.native.fixed_basis_sha256,lift_sha256:r.native.lift_sha256},
        by_rule:rules,selected_directions:r.selected,M11_equilibrated_barrier_J:null,
        M11_fixed_section_inertia:null,M11_fold_h_mm:null,
        scope:'The two measured 60-degree roots retain their original chord. The current gradients and directional Hessian actions quantify the response of the added modes at each embedded M9 field.'}
}

if(process.argv[1] && import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
    const base=resolve(process.argv[2]??'.')
    const p=JSON.parse(readFileSync(resolve(base,'parameters/a60_M11_measured_virtual_work_at_the_two_affine_M9_roots_4f20805d.json')))
    const docs={}
    for(const s of Object.values(p.sources)){
        let raw
        try{raw=readFileSync(resolve(base,s.path))}catch{raw=execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000})}
        if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256) throw Error(s.path)
        docs[s.path]=s.format==='csv'?raw.toString('utf8'):JSON.parse(raw)
    }
    process.stdout.write(JSON.stringify(receive(p,docs),null,2)+'\n')
}
