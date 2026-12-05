import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
function receive(p,docs){
    const need=(test,message)=>{if(!test)throw new Error(message);};
    const {report,identity,coordinates,native_index}=docs;
    const pair=docs.pair.a90_M11;
    need(report.angle_deg===pair.degree && pair.degree===90 && report.h_mm===pair.h_mm &&
        report.source_shape[0]===5304 && report.source_shape[1]===5296 &&
        report.native.old_fixed_rank===4516 && report.native.added_rank===780 &&
        report.native.new_fixed_rank===5296 && report.native.natural_reference.retained===4524 &&
        report.native.natural_reference.added===780 && coordinates.contract===identity.contract &&
        native_index.matrices.direct.matrix_sha256===coordinates.natural_sha256 &&
        report.native.natural_reference.new_sha256===coordinates.natural_sha256 &&
        pair.by_rule.G5.delta_U_J===report.original_M11_barrier_J &&
        report.barrier_M13_J===null && report.critical_h_mm===null && report.M13_root_classification===null,
        'Different endpoints, chart, or source status');
    const by_rule={};
    for(const [tag,count] of [['G3',328],['G5',556]]){
        const source=report.source_coverage[tag];
        for(const [phase,name] of [['first_variation','two_endpoints_M12_M13_virtual_work'],
                                   ['selected_HVP','endpoint_selected_current_HVP']]){
            const key=tag+'_'+phase;
            const idx=docs[key];
            need(idx.completed===count && idx.total===count && idx.phase===name &&
                source[phase].completed_blocks===count && source[phase].contract_sha256===idx.contract_sha256 &&
                source[phase].index_sha256===p.sources[key].sha256,'Different complete material source');
        }
        const endpoints={};
        for(const role of ['well','saddle']){
            const m=report.measurements[tag][role],r=report.responses[tag][role],chosen=report.selected[role];
            const old=pair.by_rule[tag][role];
            need(m.source.old_state===old.state && m.source.old_x===old.x && m.actual_M11_energy_J===old.energy_J &&
                old.k_N_per_mm*r.old_k_N_per_mm>0 && Math.abs(old.k_N_per_mm-r.old_k_N_per_mm)<1e-12 &&
                m.new_raw_work_count===780 && m.retained_force_values===4524 && m.retained_witness_ids.length===7 &&
                m.minimum_area_ratio>0 && m.fixed_inf===Math.max(m.new_fixed_inf,m.retained_fixed_inf) &&
                m.new_fixed_l2>=m.new_fixed_inf && Number.isFinite(m.energy_replay_error_J) &&
                chosen.source_order===5 && Math.abs(r.chosen_direction_raw_work)<=m.new_fixed_l2+1e-13 &&
                (tag!=='G5' || Math.abs(r.chosen_direction_raw_work+m.new_fixed_l2)<1e-13) &&
                r.relaxed_stiffness>0 && r.quadratic_energy_change_J===.5*r.relaxed_work*r.quadratic_step/1000 &&
                r.quadratic_step===-r.relaxed_work/r.relaxed_stiffness,'Different endpoint or projected variation');
            endpoints[role]={state_M11:old.state,x_M11:old.x,C_M11_mm:old.C_mm,k_M11_N_per_mm:old.k_N_per_mm,
                embedded_M11_energy_J:m.actual_M11_energy_J,retained_fixed_inf:m.retained_fixed_inf,
                added_fixed_inf:m.new_fixed_inf,added_fixed_l2:m.new_fixed_l2,amplitude_work_N:m.amplitude_work_N,
                energy_replay_error_J:m.energy_replay_error_J,seven_witness_max_error:m.retained_witness_error,
                force_array_sha256:m.force_array_sha256,selected_direction:chosen,selected_response:r};
        }
        const predicted=endpoints.saddle.selected_response.quadratic_energy_change_J-
                        endpoints.well.selected_response.quadratic_energy_change_J;
        by_rule[tag]={source, endpoints,selected_local_quadratic_change_difference_J:predicted,
            selected_difference_over_original_M11_barrier:predicted/pair.by_rule[tag].delta_U_J};
    }
    return {inputs:p,angle_deg:90,h_mm:pair.h_mm,common_M11_middle_G5:pair.common_middle_G5,
        dimensions:{M11_physical:4524,M11_fixed_C_S:4516,M13_physical:5304,M13_fixed_C_S:5296},
        coordinate_contract:coordinates,actual_natural_reference:report.native.natural_reference,
        old_barrier_J:pair.by_rule.G5.delta_U_J,old_M9_to_M11_relative_to_M11:pair.by_rule.G5.adjacent_M9_M11.barrier_J.relative_to_fine,
        by_rule,barrier_M13_J:report.barrier_M13_J,critical_h_mm:report.critical_h_mm,
        scope:'Two embedded M11 roots were evaluated on all added directions at fixed thickness. The curvature and quadratic energy estimates refer to one selected direction per root after eliminating the retained fixed and amplitude variables. Establishing a barrier on the M13 branch requires physically corrected endpoints and branch continuity.'};
}
const base=process.argv[2] || '.';
const spec=JSON.parse(fs.readFileSync(path.join(base,'parameters/a90_M13_two_embedded_M11_endpoints_added_work_and_local_response_4f20805d.json'),'utf8'));
const docs={};
for(const [key,src] of Object.entries(spec.sources)){
    const file=path.join(base,src.path);
    const bytes=fs.existsSync(file)?fs.readFileSync(file):execFileSync('git',['-C',base,'show',src.ref+':./'+src.path],{maxBuffer:100000});
    if(bytes.length!==src.bytes || createHash('sha256').update(bytes).digest('hex')!==src.sha256)throw Error('Changed input '+src.path);
    docs[key]=JSON.parse(bytes);
}
process.stdout.write(JSON.stringify(receive(spec,docs),null,2)+'\n');
