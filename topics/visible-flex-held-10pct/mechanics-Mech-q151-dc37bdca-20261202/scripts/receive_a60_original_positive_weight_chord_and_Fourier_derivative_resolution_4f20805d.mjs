import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
function receive(p,docs) {
    const {producer,geometry,affine}=docs;
    const check=(value,label)=>{if(!value)throw Error(label)};
    check(producer.run_id===p.run_id && producer.solver_step==='success' && producer.source_sha===p.source_commit,'Geometry producer changed');
    check(geometry.original_source===p.files.affine.path && geometry.physical_x_sha256===affine.original_field &&
        geometry.native_angular_count===256 && geometry.diagnostic_angular_count===512 &&
        geometry.cap_domain_lower_radius_model===0 && geometry.new_equilibria===0 && geometry.new_Hessians===0,'Different material field or sampling');
    check(affine.physical_columns===3745 && affine.original_rank.allowed_directions===3736 &&
        affine.unrestricted_minimum_certified===false,'Different original affine section');
    const rules={};
    for(const tag of ['G3','G5']){
        const rule=geometry.rules[tag],old=affine.force_sources[tag],table=docs[tag];
        const filename=rule.angular_table.file;
        check(rule.original_axes_replay.original_nodes_and_weights &&
            old.true_field===affine.original_field && old.source.contract_sha256===geometry.original_source_contracts[tag] &&
            old.current_single_direction_traversed && old.source.completed_blocks===(tag==='G3'?328:556),'Different integration rule or affine force');
        check(rule.angular_table.sha256===p.files[tag].sha256 && producer.outputs[filename].sha256===p.files[tag].sha256 &&
            producer.outputs[filename].bytes===p.files[tag].bytes && producer.outputs['phase_sampling_derivative.json'].sha256===p.files.geometry.sha256,
            'Independent angular table differs');
        const charts=Object.keys(rule.q_and_reference_area);
        const area=charts.reduce((sum,k)=>sum+rule.q_and_reference_area[k].reference_area_mm2,0);
        check(charts.length===4 && area>0,'Incorrect material charts');
        const byCount={};
        for(const n of [256,512]){
            const entries=charts.map(k=>{
                const a=rule.q_and_reference_area[k], row=table[k][n]['60'];
                check(a.minimum_q_model>geometry.flat_marker_outer_chart_radius_model && a.reference_area_mm2>0 &&
                    JSON.stringify(row)===JSON.stringify(rule.angle60_by_chart[k][n]),'Different angular row or material nodes');
                return {weight:a.reference_area_mm2/area,row};
            });
            function rms(group) {
                return entries[0].row[group].reference_area_RMS.map((_,i)=>
                    Math.sqrt(entries.reduce((sum,{weight,row})=>sum+weight*row[group].reference_area_RMS[i]**2,0)));
            }
            byCount[n]={separate_Fourier_jets_minus_analytic_RMS:rms('separately_interpolated_minus_exact_six_jets'),
                position_Fourier_derivatives_minus_separate_Fourier_jets_RMS:rms('displacement_derivatives_minus_separately_interpolated'),
                normal_derivative_differences_per_tangent_lengths_RMS:rms('normal_components_per_reference_tangent_lengths'),
                normal_Xuu_difference_per_tangent_lengths_max:Math.max(...entries.map(({row})=>row.normal_components_per_reference_tangent_lengths.maximum[2]))};
        }
        rules[tag]={contract:old.source.contract_sha256,positive_reference_area_mm2:area,charts:rule.q_and_reference_area,
            affine_chord_RMS:old.six_jet_area_rms,raw_chord_work_Nmm:old.current_scalar_work,
            Fourier_geometry:byCount,normalization:'Each chart mean square is weighted by its reference area, then the sum is square rooted.'};
    }
    return {source:p,angle_deg:60,affine_h_mm:affine.h_mm,affine_C_mm:affine.C_mm,physical_x_sha256:affine.original_field,
        last_affine_coefficient:affine.original_final_coefficient,raw_chord_normalization:geometry.raw_chord_norm,
        coordinate_units:geometry.coordinate_units,six_jet_order:geometry.six_jet_order,angular_derivative_order:geometry.derivative_order,
        cap_domain_lower_radius_model:geometry.cap_domain_lower_radius_model,marker_outer_radius_model:geometry.flat_marker_outer_chart_radius_model,
        rules,finite_affine_minimum_retained:true,integrated_rule_chord_independence_established:false,continuous_exact_dependency_established:false,
        scope:'The cap includes its pole. Its positive-weight Gauss nodes lie beyond the material marker support in both rules. The angular interpolation and differentiation errors at those nodes are comparable to the residual of the last chord. The available six-jet and virtual-work readings resolve a minimum in the retained affine space. Independence of the extra direction and unrestricted local stability remain unresolved.'};
}
const base=process.argv[2]||'.';
const spec=JSON.parse(fs.readFileSync(path.join(base,'parameters/a60_original_positive_weight_chord_and_Fourier_derivative_resolution_4f20805d.json'),'utf8'));
const docs=Object.fromEntries(Object.entries(spec.files).map(([key,f])=>{
    const body=fs.readFileSync(path.join(base,f.path));
    if(body.byteLength!==f.bytes || createHash('sha256').update(body).digest('hex')!==f.sha256)throw Error('Source differs '+f.path);
    return [key,JSON.parse(body)];
}));
process.stdout.write(JSON.stringify(receive(spec,docs),null,2)+'\n');
