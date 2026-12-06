import {readFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'

export function receive(p,docs){
    const source=k=>p.sources[k]
    const get=k=>docs[source(k).path]
    const check=(v,label)=>{if(!v)throw Error(label)}
    const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b)
    const matches=(item,s)=>item.path===s.path && item.ref===s.ref && item.bytes===s.bytes && item.sha256===s.sha256
    const [data,manifest,input,physical,rank,grid,mechanics]=['actual','manifest','read','physical','direction','original_geometry','mechanics'].map(get)
    const name=source('actual').path.split('/').pop()
    check(manifest.run_id===String(p.archive.run) && manifest.solver_step==='success' &&
        manifest.source_sha===source('read').ref && manifest.outputs[name].sha256===source('actual').sha256 &&
        manifest.outputs[name].bytes===source('actual').bytes && manifest.job.args.includes(source('read').sha256),'Original reader publication')
    check(input.operators['scripts/'+manifest.job.script]===manifest.script_sha256 && matches(input.plan,source('physical')) &&
        input.archive_bytes===13971971 && matches(physical.direction,source('direction')) &&
        matches(physical.original_geometry,source('original_geometry')),'Original measurement and archive')
    check(data.angle_deg===60 && data.material_force_or_H_evaluations===0 && data.new_equilibria===0 &&
        data.physical_field===grid.physical_x_sha256 && data.physical_field===rank.original_field &&
        data.physical_field===mechanics.earlier_measured_well.G5.x && data.reference_chord_norm===rank.direction.chord_norm &&
        physical.affine_coefficient===mechanics.affine_chord_coordinate && rank.h_mm===mechanics.h_mm,'Same displacement and retained chord')
    check(same(data.coordinate_identity.raw_row_replay,rank.direction.raw_rows) &&
        same(data.coordinate_identity.feasible_rows,rank.direction.feasible_rows) &&
        data.coordinate_identity.saved_correction_l2===rank.direction.correction_coefficient_l2 &&
        grid.physical_length_scale===data.physical_length_scale && grid.native_angular_count===256 &&
        data.cap_spectral_degree===128 && grid.original_source===source('direction').path,'Source geometry and feasible direction')
    const jet=['X','Xq','Xu','Xqq','Xqu','Xuu']
    const labels=['north_marker_1','north_marker_2','north_marker_3','south_central_marker','G3_shoulder','G3_cap','G5_shoulder','G5_cap']
    const a='separate_legacy_F60_minus_exact_F60', b='position_Fourier_derivatives_minus_separate_jets'
    check(same(jet,data.jet_order) && same(Object.keys(data.probes).sort(),[...labels].sort()) && Object.keys(data.originals).length===9,'Eight original sampled locations')
    const summaries={}
    for(const label of labels){
        const row=data.probes[label]
        const detail=data.originals['a60_precision_source_probes/'+label+'.json']
        check(detail.bytes===row.archived_detail.bytes && detail.sha256===row.archived_detail.sha256,'Original nine geometry files')
        const ideal=row.maxima.analytic_grid, binary=row.maxima.binary64_angles
        for(const [k,values] of Object.entries({ideal:ideal[a],measured:binary[a],position_derivative:binary[b],precision:row.precision_change_by_jet.binary64_angles[a],corrected:row.high_precision_plus_old_space_correction})){
            check(values.length===6 && values.every(v=>Number.isFinite(v)&&v>=0),label+' '+k)
        }
        if(label.startsWith('G')){
            const [rule,chart]=label.split('_')
            check(row.region==='positive_weight_material' && row.source_radial_index>=0 && row.source_angular_index>=0 &&
                row.chart===chart && row.q_model>grid.flat_marker_outer_chart_radius_model,'Original Gauss source nodes')
            if(chart==='cap')check(row.q_model===grid.rules[rule].q_and_reference_area.cap_north.minimum_q_model,'Actual first cap node')
        }else{
            check(row.region==='polar_marker_probe' && row.q_model<grid.flat_marker_outer_chart_radius_model,'Actual marker sites')
        }
        summaries[label]={region:row.region,q:row.q_model,u_radians:row.u_radians,
            source_grid_indices:[row.source_radial_index,row.source_angular_index],
            ideal_grid_separate_minus_analytic_by_jet:ideal[a],
            binary_angles_separate_minus_analytic_by_jet:binary[a],
            ideal_grid_position_derivative_minus_separate_by_jet:ideal[b],
            binary_angles_position_derivative_minus_separate_by_jet:binary[b],
            binary_angles_50_to_90_digit_change_by_jet:row.precision_change_by_jet.binary64_angles[a],
            binary_angles_high_precision_plus_old_feasibility_correction_by_jet:row.high_precision_plus_old_space_correction}
    }
    const area_weighted={},responses={}
    for(const rule of ['G3','G5']){
        const prior=grid.rules[rule]
        area_weighted[rule]=Object.fromEntries(Object.entries(prior.angle60_by_chart).map(([chart,levels])=>[chart,{
            q_min:prior.q_and_reference_area[chart].minimum_q_model,
            reference_area_mm2:prior.q_and_reference_area[chart].reference_area_mm2,
            position_RMS_mm:levels['256'].separately_interpolated_minus_exact_six_jets.reference_area_RMS[0],
            Xu_Xqu_Xuu_position_derivative_minus_separate_RMS:levels['256'].displacement_derivatives_minus_separately_interpolated.reference_area_RMS
        }]))
        responses[rule]={}
        for(const role of ['middle','saddle']){
            const s=mechanics.wall_by_role[role][rule]
            check(s.source_blocks===(rule==='G3'?328:556) && s.eight_constraints_singular_values.length===8,'Original two source response '+role)
            responses[rule][role]={field:s.x,raw_coefficient_work_after_relaxed_fixed_CS:s.reduced_work_C_chord[1],
                work_summation_scale:s.work_cancellation_scales[1],work_above_summation_scale:s.reduced_chord_work_above_dense_arithmetic_scale,
                raw_coefficient_stiffness_after_relaxed_fixed_CS:s.reduced_H_C_chord[1][1],
                stiffness_summation_scale:s.H_cancellation_scales[1][1],stiffness_above_summation_scale:s.reduced_chord_stiffness_above_dense_arithmetic_scale,
                original_C_force_replay_difference:s.original_affine_C_force_replay_difference,
                original_C_stiffness_replay_difference:s.original_affine_C_stiffness_replay_difference}
        }
    }
    return {angle_deg:data.angle_deg,h_mm:mechanics.h_mm,field:data.physical_field,coordinate_identity:data.coordinate_identity,
        source_displacement_units:rank.direction.field_units,formula:rank.direction.formula,physical_length_scale:data.physical_length_scale,
        raw_chord_normalization:data.reference_chord_norm,final_affine_coefficient:mechanics.affine_chord_coordinate,
        fixed_CS_original_and_released_coordinate_counts:[mechanics.affine_fixed_CS,mechanics.algebraic_released_fixed_CS],
        jets:jet,measure:'Entrywise maximum absolute Cartesian component at each point; chart coordinates q and u in the source units. Original area-weighted RMS values are separate.',
        source_grid:data.angular_source_inputs,decimal_precisions:[50,90],source_marker_outer_radius:grid.flat_marker_outer_chart_radius_model,
        probes:summaries,original_binary64_positive_quadrature_by_chart:area_weighted,original_rank:rank.original_rank,
        original_well:mechanics.earlier_measured_well,original_middle_and_saddle:responses,
        original_affine_pair_G5_barrier_J:mechanics.original_affine_pair_G5_barrier_J,
        engineering_interpretation:{
            marker:'The three northern marker sites retain a radial second derivative under increasing arithmetic precision. Both original positive cap rules begin beyond the marker support.',
            source_mechanics:'The original reduced work at the middle and saddle has a measured sign above the dense first-order summation scale. The measured chord stiffness lies inside the separate second-order cancellation scale. The original well displacement is at binary64 source resolution.',
            phase_derivatives:'On the measured shoulder nodes the angular derivatives of one position interpolant differ from independent angular interpolation of the six jets. The magnitude depends on using ideal angular nodes or the actual binary64 source angles.',
            resolution:'The available positive-weight rules and response matrices do not resolve a change to the tracked branch or its fold from the extra chord. They establish neither a separate stable/unstable direction nor exact dependence throughout the material domain.'},
        unrestricted_equilibrium_or_fold_certified:false,new_equilibria:0,new_material_evaluations:0,
        archives:{physical:{run:input.run_id,job:input.job_id,id:input.archive_id,bytes:input.archive_bytes,sha256:input.archive_sha256},reader:p.archive}}
}
if(process.argv[1] && import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
    const base=resolve(process.argv[2]??'.')
    const p=JSON.parse(readFileSync(resolve(base,'parameters/a60_actual_high_precision_polar_and_positive_weight_chord_response_4f20805d.json')))
    const docs={}
    for(const s of Object.values(p.sources)){
        let raw
        try{raw=readFileSync(resolve(base,s.path));if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256)throw Error(s.path)}catch{raw=execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000})}
        if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256) throw Error(s.path)
        docs[s.path]=JSON.parse(raw)
    }
    process.stdout.write(JSON.stringify(receive(p,docs),null,2)+'\n')
}
