import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
function receive(p,docs) {
    const ok=(v,m)=>{if(!v)throw Error(m)};
    const [left,right]=docs,[A,B]=p.sources;
    for(const [i,entry] of docs.entries()){
        const m=entry['run.json'], r=p.sources[i];
        ok(m.run_id===r.run_id && m.case===r.case && m.solver_step==='success' && m.source_sha===r.source,'Source producer differs');
        for(const [n,[bytes,sha]] of Object.entries(r.files)){
            ok(m.outputs[n].bytes===bytes && m.outputs[n].sha256===sha,'Different source '+n);
        }
    }
    const well=left['actual_30deg_connected_minimum.json'],saddle=left['actual_30deg_connected_saddle.json'];
    const paired=left['two_original_30_degree_branches.json'];
    ok(well.h_mm===saddle.h_mm && well.degree===saddle.degree && saddle.degree===30 &&
       well.common_middle_state===saddle.common_middle_state && well.common_middle_x===saddle.common_middle_x &&
       paired.roots.saddle.archive_sha256===saddle.archive_sha256 && paired.roots.minimum.archive_sha256===well.archive_sha256 &&
       saddle.source_status==='solved_on_traced_finite_material_branch' && well.qualified_root===null && paired.paired_barrier===null,
       'Different 30-degree branch or source classification');
    const root=saddle.qualified_root, last=saddle.measured_steps.at(-1);
    ok(root && saddle.measured_steps.every(s=>s.accepted && s.orientation>0 && s.correction_ratio<=1) &&
       last.C_mm===root.C_mm && [3,5].every(o=>{const r=root.by_rule['G'+o];return r.fixed_section_positive &&
       r.fixed_section_dimensions===4648 && r.k_N_per_mm<0 && r.C_mm===root.C_mm &&
       r.source_blocks===(o===3?328:556)}),'The stationary saddle or connected material path differs');
    const cur=well.original_cursors,folder='points/section-003/G5/';
    const high=cur[folder+'progress.json'],cover=cur[folder+'states/blocks/full_section/index.json'];
    ok(well.stop['incomplete.json'].record.status==='time_budget' && high.status==='assembling_source_section' &&
       cover.completed===480 && cover.total===556 && well.measured_steps.length===2 && well.measured_steps.every(s=>s.accepted),
       'Different high-amplitude partial section');
    const c=right['actual_minimum_released_chord.json'],geo=c.geometry, src={};
    ok(c.contract===right['identity.json'].contract && c.physical_columns===3745 &&
       c.original_rank.allowed_directions===3736 && c.tested_raw_last_coefficient===1 && geo.six_jet_rank_witness &&
       c.unrestricted_minimum_certified===false,'Different affine minimum or geometric rank result');
    for(const [tag,s] of Object.entries(c.force_sources)){
        ok(s.true_field===c.original_field && s.state.x_sha256===c.original_field && s.current_single_direction_traversed &&
           s.source.completed_blocks===({G3:328,G5:556}[tag]) && Math.max(...s.physical_witness.six_jet_relative)===0 &&
           s.current_scalar_work<0 && s.unit_position_RMS_work===s.current_scalar_work/s.six_jet_area_rms[0],
           'Different virtual work or physical field');
        src[tag]={state:s.state,true_field:s.true_field,full_gradient_sha256:s.full_gradient_sha256,full_H_sha256:s.full_H_sha256,
            area_RMS_position:s.six_jet_area_rms[0],source:s.source,raw_work:s.current_scalar_work,
            absolute_work_summands:s.absolute_work_sum,work_per_position_RMS:s.unit_position_RMS_work,
            scalar_stiffness:s.current_scalar_stiffness,stored_dense_quadratic:s.stored_quadratic,
            reduced_responses:s.direct_original_field_responses};
    }
    return {original_sources:p.sources,
        alpha30:{h_mm:saddle.h_mm,physical_dimension:saddle.physical_dimension,fixed_dimension:saddle.fixed_section_dimension,
            common_middle_state:saddle.common_middle_state,common_middle_x:saddle.common_middle_x,saddle_C_mm:root.C_mm,
            saddle_state:root.state_sha256,saddle_by_rule:root.by_rule,linearized_root_position:root.resolution,
            accepted_saddle_path_C_mm:saddle.measured_steps.map(s=>s.C_mm),accepted_high_path_C_mm:well.measured_steps.map(s=>s.C_mm),
            high_amplitude_bracket_mm:well.bracket_mm,incomplete_high_G5:high,high_G5_source_cursor:cover,
            original_saddle_archive:saddle.archive_sha256,original_minimum_archive:well.archive_sha256,
            measured_pair_barrier_J:paired.paired_barrier,critical_thickness:paired.critical_thickness},
        alpha60:{h_mm:c.h_mm,C_mm:c.C_mm,affine_field:c.original_field,original_chord_coefficient:c.original_final_coefficient,
            tested_raw_coefficient:c.tested_raw_last_coefficient,source_projected_rows:c.direction.feasible_rows,
            position_rank_witness:geo.position_rank_witness,six_jet_rank_witness:geo.six_jet_rank_witness,
            rank_by_jet:geo.rows.map(t=>({jet:t.jet,remaining_norm:t.distance_after_all_retained_high_modes,
                observed_numerical_scale:t.numerical_scale,distinguished_at_sampled_precision:t.distinguished_at_sampled_precision})),
            source_work:src,new_equilibria:c.new_equilibria,full_space_minimum_certified:c.unrestricted_minimum_certified,
            integrated_domain_chord_independence_established:false,robust_unconstrained_energy_descent_established:false,
            scope:"For the sampled finite field the previous stationary minimum holds the last chord coordinate fixed. At the tested field the directly contracted work has a negative floating-point value in both source rules. Its area-RMS position is about 6.1e-14 mm and its normalization differs from that of the stationarity test. The measured G3/G5 cap rules first sample positive radii of approximately 0.00207794 and 0.000432452 in model units. The independent northern material-marker probes with a large radial second derivative lie below 1e-9 in model units. Neither positive-weight source rule samples these probes or the marker support. Their reported rank concerns that sampled six-jet table. Independence and a descent direction for the energy on the integrated domain remain unresolved."}};
}
const base=process.argv[2]||'.';
const read=(file,pair)=>{const raw=fs.readFileSync(path.join(base,file));if(raw.length!==pair[0]||createHash('sha256').update(raw).digest('hex')!==pair[1])throw Error('Source differs '+file);return JSON.parse(raw);};
const p=JSON.parse(fs.readFileSync(path.join(base,'parameters/a30_connected_saddle_and_a60_released_chord_at_affine_minimum_4f20805d.json')));
const docs=p.sources.map(s=>Object.fromEntries([['run.json',read(s.directory+'/run.json',s.manifest)],...Object.entries(s.files).map(([n,r])=>[n,read(s.directory+'/output/'+n,r)])]));
process.stdout.write(JSON.stringify(receive(p,docs),null,2)+'\n');
