import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
function receive(p,docs){
    const need=(v,m)=>{if(!v)throw Error(m);};
    const {report,identity,coordinates,native_index,pair}=docs;
    const natural=report.native.natural_reference;
    need(report.h_mm===pair.h_mm && pair.h_mm===.00218 && report.angle_deg===pair.degree && pair.degree===90 &&
         report.contract===coordinates.contract && report.contract===identity.contract &&
         pair.common_middle_G5===report.original_common_M13_middle_G5 &&
         report.source_shape[0]===6084 && report.source_shape[1]===6076 &&
         report.native.old_fixed_rank===5296 && report.native.added_rank===780 && natural.retained===5304 &&
         natural.added===780 && natural.new_sha256===coordinates.natural_sha256 &&
         native_index.matrices.direct.matrix_sha256===coordinates.natural_sha256 &&
         report.original_M13_barrier_J===pair.by_rule.G5.saddle_minus_well.energy_J &&
         report.barrier_M15_J===null && report.M15_root_classification===null,
         'Different wall, angular spaces, connected family or completed source');
    const by_rule={};
    for(const [tag,n] of [['G3',328],['G5',556]]){
        const coverage=report.source_coverage[tag];
        for(const [phase,label] of [['first_variation','two_endpoints_M14_M15_virtual_work'],
                                     ['selected_HVP','endpoint_selected_current_HVP']]){
            const key=tag+'_'+phase, idx=docs[key], claim=coverage[phase];
            need(idx.completed===n && idx.total===n && idx.phase===label && claim.completed_blocks===n &&
                 idx.contract_sha256===claim.contract_sha256 && p.sources[key].sha256===claim.index_sha256,
                 'Different source rule, completed block count or physical calculation');
        }
        const endpoints={};
        for(const role of ['well','saddle']){
            const old=pair.roots[role].by_rule[tag], m=report.measurements[tag][role];
            const r=report.responses[tag][role], s=report.selected[role];
            need(m.source.old_state===old.state_sha256 && m.source.old_x===old.x_sha256 &&
                 m.source.full_section_index===old.index && m.actual_M13_energy_J===old.source_observables.energy_J &&
                 Math.abs(old.k_N_per_mm-r.old_k_N_per_mm)<1e-12 && r.old_k_N_per_mm*old.k_N_per_mm>0 &&
                 m.retained_force_values===5304 && m.new_raw_work_count===780 && m.retained_witness_ids.length===7 &&
                 m.minimum_area_ratio>0 && m.fixed_inf===Math.max(m.retained_fixed_inf,m.new_fixed_inf) &&
                 m.new_fixed_l2>=m.new_fixed_inf && m.source.embedding.new_zero_coordinates===780 &&
                 s.source_order===5 && Math.abs(r.chosen_direction_raw_work)<=m.new_fixed_l2+1e-13 &&
                 (tag!=='G5'||Math.abs(m.new_fixed_l2+r.chosen_direction_raw_work)<1e-13) &&
                 r.relaxed_stiffness>0 && r.quadratic_step===-r.relaxed_work/r.relaxed_stiffness &&
                 r.quadratic_energy_change_J===.5*r.relaxed_work*r.quadratic_step/1000,'Different endpoint or response');
            endpoints[role]={M13_state:old.state_sha256,M13_field:old.x_sha256,M13_C_mm:old.C_mm,M13_k_N_per_mm:old.k_N_per_mm,
                retained_force_source:m.source.old_force,force_array_sha256:m.force_array_sha256,
                retained_fixed_inf:m.retained_fixed_inf,added_fixed_inf:m.new_fixed_inf,added_fixed_l2:m.new_fixed_l2,
                old_witness_max:m.retained_witness_error,old_energy_replay_error_J:m.energy_replay_error_J,
                selected_direction:s,selected_response:r};
        }
        const change=endpoints.saddle.selected_response.quadratic_energy_change_J-
                     endpoints.well.selected_response.quadratic_energy_change_J;
        const oldBarrier=pair.by_rule[tag].saddle_minus_well.energy_J;
        by_rule[tag]={coverage,endpoints,M13_measured_barrier_J:oldBarrier,selected_quadratic_change_difference_J:change,
                      selected_difference_over_M13_measured_barrier:change/oldBarrier,
                      previous_M11_M13_barrier_difference:pair.by_rule[tag].adjacent_M11_M13_barrier};
    }
    return {sources:p.sources,actual_archive:p.archive,h_mm:pair.h_mm,angle_deg:pair.degree,
        common_M13_middle_G5:pair.common_middle_G5,coordinate_contract:coordinates,natural_reference:natural,
        dimensions:{M13:[5304,5296],M15:report.source_shape,added:780},by_rule,M15_rebalanced_barrier_J:null,
        M15_root_classification:null,new_equilibrium_solves:0,
        scope:'Both quadrature rules measured all added virtual works at the two embedded M13 roots. The quadratic response relaxes one selected direction per root with the retained fixed and radial variations. The M15 barrier requires its connected re-equilibrated roots.'};
}
const base=process.argv[2] || '.';
const spec=JSON.parse(fs.readFileSync(path.join(base,'parameters/a90_M15_measured_780_directions_at_the_two_actual_M13_roots_4f20805d.json'),'utf8'));
const docs={};
for(const [key,src] of Object.entries(spec.sources)){
    const file=path.join(base,src.path);
    const bytes=fs.existsSync(file)?fs.readFileSync(file):execFileSync('git',['-C',base,'show',src.ref+':./'+src.path],{maxBuffer:100000});
    if(bytes.length!==src.bytes || createHash('sha256').update(bytes).digest('hex')!==src.sha256)throw Error('Changed input '+src.path);
    docs[key]=JSON.parse(bytes);
}
process.stdout.write(JSON.stringify(receive(spec,docs),null,2)+'\n');
