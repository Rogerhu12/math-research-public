import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
function receive(p,docs){
    const {producer,side,center}=docs;
    const check=(v,reason)=>{if(!v)throw Error(reason)};
    const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
    const file=p.sources.side.path.split('/').pop();
    check(producer.run_id===p.run_id && producer.source_sha===p.source_commit && producer.solver_step==='success' &&
        producer.outputs[file].sha256===p.sources.side.sha256 && producer.outputs[file].bytes===p.sources.side.bytes,'Different original wall readback');
    const controls=side.controls, prior=center.centers.G5, m=side.measured_minimum;
    check(prior.x_sha256===side.original_center.x_sha256 && prior.npz_sha256===side.original_center.state_sha256 &&
        prior.h_mm===center.local_fold_h_mm && side.original_center.C_mm===prior.C_mm && controls.ratio===1.01 &&
        controls.h_mm===controls.ratio*prior.h_mm && controls.degree===center.degree &&
        controls.physical_columns===3744 && controls.fixed_C_and_S_directions===center.fixed_section_dimension &&
        side.status==='positive_measured_local_minimum' && Object.keys(side.flanks).length===0,'Changed physical center or wall');
    const row=side.local_sections.find(t=>t.status==='local_minimum_measured' && t.h_mm===m.h_mm && t.C_mm===m.C_mm);
    check(row && row.parent_state_sha256===prior.npz_sha256,'Different fixed-wall minimum');
    const sources=Object.values(row.by_rule),relaxedDiff=Math.abs(row.by_rule.G3.relaxed_force_N-row.by_rule.G5.relaxed_force_N);
    const interval=[Math.min(...sources.map(v=>Math.min(v.force_N,v.relaxed_force_N)-v.linear_force_uncertainty_N))-relaxedDiff,
        Math.max(...sources.map(v=>Math.max(v.force_N,v.relaxed_force_N)+v.linear_force_uncertainty_N))+relaxedDiff];
    check(eq(interval,m.measured_force_interval_N) && interval[0]>0 && row.measured_reaction_sign===1 &&
        relaxedDiff===row.G3_G5_relaxed_force_difference_N,'Different physical reaction or error propagation');
    const rules={};
    for(const [tag,v] of Object.entries(row.by_rule)){
        const kc=v.dk_dC_N_per_mm2;
        check(v.original_F15_plus_24_source && v.fixed_section_positive && v.section_g_inf<=2e-5 &&
            v.source_blocks===(tag==='G3'?328:556) && Math.min(kc.coarse,kc.half,kc.richardson)>0 &&
            v.source_observables.actual_C_S_mm[0]===m.C_mm && Math.abs(v.source_observables.actual_C_S_mm[1])<1e-8,
            'Different controls, inertia or derivative source');
        const dc=-v.k_N_per_mm/kc.richardson,dr=-.5*v.k_N_per_mm**2/kc.richardson;
        const reported=m.linear_position_and_quadratic_force_offsets[tag];
        check(Math.abs(dc-reported[0])<1e-16 && Math.abs(dr-reported[1])<1e-25,'Different local point correction');
        rules[tag]={state_sha256:v.state_sha256,x_sha256:v.x_sha256,source_blocks:v.source_blocks,
            full_H_index_sha256:v.source_index_sha256,derivative_index_sha256:kc.source_index_sha256,
            fixed_gradient_inf:v.section_g_inf,minimum_fixed_eigenvalue:v.minimum_fixed_eigenvalue,
            force_N:v.force_N,relaxed_force_N:v.relaxed_force_N,linear_force_uncertainty_N:v.linear_force_uncertainty_N,
            stiffness_N_per_mm:v.k_N_per_mm,dk_dC_N_per_mm2:kc.richardson,estimated_local_C_offset_mm:dc,
            estimated_local_r_offset_N:dr};
    }
    const response=row.physical_response;
    for(const [k,v] of Object.entries(response)){
        const a=row.by_rule.G3.source_observables[k],b=row.by_rule.G5.source_observables[k];
        check(v.G3===a && v.G5===b && v.absolute_difference===Math.abs(a-b) &&
            v.relative_to_G5===Math.abs(a-b)/Math.abs(b) && v.passes_2pct===(v.relative_to_G5<=.02),'Changed source comparison '+k);
    }
    return {readback:p,physical_producer:side.producer,original_documents:side.original_documents,center:side.original_center,
        controls,h_above_center_mm:controls.h_mm-prior.h_mm,C_at_local_reaction_minimum_mm:m.C_mm,
        local_reaction_interval_N:interval,G3_G5_relaxed_force_difference_N:relaxedDiff,
        original_eight_row_projector_error:side.original_eight_row_projector_error,by_rule:rules,
        physical_response:response,status:side.status,independent_displacement_space_qualified:side.displacement_space_qualified,
        scope:'Positive radial force at the local minimum on the traced high-amplitude branch, one percent above its M9 plus 24-direction coupled fold. The force interval incorporates the two rules and linearized residuals. The local point corrections estimate the sensitivity to the sampling position. A second thickness side and adjacent displacement-space closure remain separate.'};
}
const base=process.argv[2]||'.';
const spec=JSON.parse(fs.readFileSync(path.join(base,'parameters/a90_actual_positive_reaction_minimum_above_local_fold_4f20805d.json'),'utf8'));
const docs=Object.fromEntries(Object.entries(spec.sources).map(([name,s])=>{
    const bytes=fs.readFileSync(path.join(base,s.path));
    if(bytes.length!==s.bytes || createHash('sha256').update(bytes).digest('hex')!==s.sha256)throw Error('Changed input '+s.path);
    return [name,JSON.parse(bytes)];
}));
process.stdout.write(JSON.stringify(receive(spec,docs),null,2)+'\n');
