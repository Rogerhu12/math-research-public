import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
function receive(p, docs) {
    const need=(value,message)=>{ if (!value) throw Error(message); };
    const {report, identity, coordinates, native_index}=docs;
    const pair=docs.pair.a30.connected_pair;
    const parent=pair.common_parent;
    const natural=report.source.natural_reference;
    need(parent.degree===p.angle_deg && p.angle_deg===report.angle_deg && p.angle_deg===30 &&
         parent.h_mm===p.h_mm && report.h_mm===p.h_mm && report.native_K===81 &&
         report.original_physical===4656 && report.original_fixed===4648 &&
         report.physical===5628 && report.fixed===5620 && report.source.added_rank===972 &&
         report.source.old_fixed_rank===report.original_fixed && report.source.new_fixed_rank===report.fixed &&
         natural.retained===4656 && natural.added===972 && natural.old_sha256===report.old_reference &&
         natural.reference_h_mm===.05 && coordinates.contract===identity.contract &&
         coordinates.natural_sha256===natural.new_sha256 &&
         native_index.matrices.direct.matrix_sha256===natural.new_sha256 &&
         report.original_M9_barrier_J===pair.by_rule.G5.delta_U_J && report.M11_root_classification===null &&
         report.barrier_M11_J===null && report.critical_h_mm===null,'Different root pair, source, or material frame');
    const by_rule={};
    for(const [tag,blocks] of [['G3',328],['G5',556]]) {
        const coverage=report.source_coverage[tag];
        for(const [key,name] of [['first_variation','two_endpoints_M10_M11_virtual_work'],
                                 ['selected_HVP','endpoint_selected_current_HVP']]) {
            const id=tag+'_'+key, idx=docs[id];
            need(idx.completed===blocks && idx.total===blocks && idx.phase===name &&
                 coverage[key].completed_blocks===blocks && coverage[key].contract_sha256===idx.contract_sha256 &&
                 coverage[key].index_sha256===p.sources[id].sha256,'Different source block coverage');
        }
        const endpoints={};
        for(const role of ['well','saddle']) {
            const m=report.measurements[tag][role], r=report.responses[tag][role], selected=report.selected[role];
            const old=pair.by_rule[tag][role];
            const state=m.source;
            need((tag!=='G5' || state.state===pair[role+'_state']) && state.observed.energy_J===old.energy_J &&
                 old.energy_J===m.actual_M9_energy_J && state.observed.actual_C_S_mm[0]===old.actual_C_S_mm[0] &&
                 ((role==='well')===(r.old_k_N_per_mm>0)) &&
                 Math.abs(r.old_k_N_per_mm-pair.by_rule[tag][role+'_k_N_per_mm'])<1e-12 &&
                 m.new_raw_work_count===972 && m.retained_force_values===4656 && m.retained_witness_ids.length===7 &&
                 m.minimum_area_ratio>0 && m.fixed_inf===Math.max(m.retained_fixed_inf,m.new_fixed_inf) &&
                 m.new_fixed_l2>=m.new_fixed_inf && selected.source_order===5 &&
                 Math.abs(r.chosen_direction_raw_work)<=m.new_fixed_l2+1e-13 &&
                 (tag!=='G5' || Math.abs(r.chosen_direction_raw_work+m.new_fixed_l2)<1e-13) &&
                 r.relaxed_stiffness>0 && r.quadratic_step===-r.relaxed_work/r.relaxed_stiffness &&
                 r.quadratic_energy_change_J===.5*r.relaxed_work*r.quadratic_step/1000,
                 'Different fixed-amplitude endpoint or selected current-H response');
            endpoints[role]={original_state:state.state,original_x:state.x,actual_C_S_mm:old.actual_C_S_mm,
                original_energy_J:old.energy_J,original_radial_k_N_per_mm:r.old_k_N_per_mm,
                retained_fixed_inf:m.retained_fixed_inf,added_fixed_inf:m.new_fixed_inf,added_fixed_l2:m.new_fixed_l2,
                amplitude_work_N:m.amplitude_work_N,energy_replay_error_J:m.energy_replay_error_J,
                seven_witness_max_error:m.retained_witness_error,force_array_sha256:m.force_array_sha256,
                selected_direction:selected,selected_response:r};
        }
        const delta=endpoints.saddle.selected_response.quadratic_energy_change_J-
                    endpoints.well.selected_response.quadratic_energy_change_J;
        by_rule[tag]={source:coverage,endpoints,selected_quadratic_change_difference_J:delta,
                      selected_difference_over_actual_M9_barrier:delta/pair.by_rule[tag].delta_U_J};
    }
    return {inputs:p,alpha_deg:30,h_mm:p.h_mm,native_K:81,original_common_middle:parent,
            dimensions:{original_physical:4656,original_fixed_C_S:4648,M11_physical:5628,M11_fixed_C_S:5620},
            actual_M11_natural_reference:natural,coordinate_registration:coordinates,
            original_M9_barrier_J:pair.by_rule.G5.delta_U_J,by_rule,barrier_M11_J:null,critical_h_mm:null,
            scope:'The embedded M9 well and saddle were measured at their original fields. The local quadratic changes use the measured work and stiffness in one selected, relaxed direction per endpoint. The M11 barrier requires two equilibrated endpoints on a common branch.'};
}
const base=process.argv[2] || '.';
const spec=JSON.parse(fs.readFileSync(path.join(base,'parameters/a30_measured_K81_M11_added_work_at_the_two_actual_M9_roots_4f20805d.json'),'utf8'));
const docs={};
for(const [key,src] of Object.entries(spec.sources)){
    const file=path.join(base,src.path);
    const bytes=fs.existsSync(file)?fs.readFileSync(file):execFileSync('git',['-C',base,'show',src.ref+':./'+src.path],{maxBuffer:100000});
    if(bytes.length!==src.bytes || createHash('sha256').update(bytes).digest('hex')!==src.sha256)throw Error('Changed input '+src.path);
    docs[key]=JSON.parse(bytes);
}
process.stdout.write(JSON.stringify(receive(spec,docs),null,2)+'\n');
