import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
function receive(p,docs){
    const {side,center,identity,replay}=docs;
    const insist=(ok,s)=>{if(!ok)throw Error(s)};
    const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
    const prior=center.centers.G5, m=side.minimum;
    insist(side.status==='positive_measured_local_minimum' && side.side==='thicker' && 
        side.relative_wall===1.01 && m.h_mm===side.target_h_mm && m.h_mm===prior.h_mm*side.relative_wall &&
        side.local_fold_h_mm===center.local_fold_h_mm && side.parent===replay.actual_parent && side.parent===prior.npz_sha256 &&
        side.parent_source.archive_sha256===replay.original_source && prior.x_sha256===side.original_reference_and_seed.original_field.x_sha256 &&
        side.measured_fold_source[1]===p.sources.center.sha256 && side.source.study===identity.contract &&
        side.source.angle_deg===center.angle_deg && center.angle_deg===45 && side.source.K===65 && side.source.M===9 &&
        replay.archived_row_rank===8 && replay.recovered_row_rank===8 &&
        Object.values(side.flank_steps).every(s=>s.length===0),'Different measured center, model or thickness side');
    const row=side.local_minimum_steps.find(t=>t.status==='local_minimum_measured' && t.C_mm===m.C_mm && t.h_mm===m.h_mm);
    insist(row && row.parent.checkpoint===prior.npz_sha256 && row.parent.x_sha256===prior.x_sha256,'Different physical predecessor');
    const rd=Math.abs(row.by_rule.G3.relaxed_force_N-row.by_rule.G5.relaxed_force_N), src=Object.values(row.by_rule);
    const interval=[Math.min(...src.map(q=>Math.min(q.force_N,q.relaxed_force_N)-q.linear_force_uncertainty_N))-rd,
        Math.max(...src.map(q=>Math.max(q.force_N,q.relaxed_force_N)+q.linear_force_uncertainty_N))+rd];
    insist(eq(interval,m.measured_force_interval_N) && interval[0]>0 && rd===row.G3_G5_relaxed_force_difference_N &&
        row.measured_reaction_sign===1 && m.measured_reaction_sign===1,'Changed source force interval');
    const byRule={};
    for(const tag of ['G3','G5']){
        const v=row.by_rule[tag],n=docs[tag],audit=docs[tag+'source'].indexes.full_section;
        const parent=tag==='G3'?prior.npz_sha256:docs.G3.checkpoint_sha256;
        const total=tag==='G3'?328:556;
        insist(n.status==='solved' && n.mode==='section' && n.angle_deg===45 && n.K===65 && n.M===9 &&
            n.profile_contract===identity.contract && n.checkpoint_sha256===v.state_sha256 && n.x_sha256===v.x_sha256 &&
            n.parent.state_sha256===parent && eq(n.parent,row.parent[tag]) && n.C_mm===m.C_mm && n.h_mm===m.h_mm &&
            n.latest_observation.force_N===v.force_N && n.latest_observation.k_N_per_mm===v.k_N_per_mm &&
            n.latest_observation.relaxed_radial_force_N===v.relaxed_force_N && v.section_g_inf<=2e-5 && v.fixed_section_positive &&
            v.fixed_section_dimensions===3736 && n.source_block_coverage.full_section.index_sha256===audit.sha256 &&
            v.source_blocks===total && audit.completed===total && audit.total===total,'Different true section '+tag);
        const dt=row.local_curvature[tag].k_C;
        insist(dt.x_sha256===v.x_sha256 && Math.min(dt.coarse,dt.half,dt.richardson)>0 &&
            Math.abs(dt.richardson-(4*dt.half-dt.coarse)/3)<1e-20 &&
            dt.source_blocks.fixed_wall_k_C.completed_blocks===total,'Different curvature sources');
        const dc=-v.k_N_per_mm/dt.richardson, dr=-.5*v.k_N_per_mm**2/dt.richardson;
        const reported=m.linear_position_and_quadratic_force_offsets[tag];
        insist(Math.abs(dc-reported[0])<1e-16 && Math.abs(dr-reported[1])<1e-25,'Different minimum correction');
        byRule[tag]={state:v.state_sha256,x:v.x_sha256,parent,source_blocks:total,H_index:audit.sha256,
            curvature_index:dt.source_blocks.fixed_wall_k_C.index_sha256,C_mm:m.C_mm,fixed_gradient_inf:v.section_g_inf,
            minimum_fixed_eigenvalue:v.minimum_fixed_eigenvalue,r_N:v.force_N,relaxed_r_N:v.relaxed_force_N,
            linear_force_uncertainty_N:v.linear_force_uncertainty_N,k_N_per_mm:v.k_N_per_mm,dk_dC_N_per_mm2:dt.richardson,
            local_C_offset_mm:dc,local_force_offset_N:dr};
    }
    for(const [key,item] of Object.entries(row.physical_response)){
        const a=row.by_rule.G3.source_observables[key],b=row.by_rule.G5.source_observables[key];
        insist(item.G3===a && item.G5===b && item.absolute_difference===Math.abs(a-b) &&
            item.relative_to_G5===Math.abs(a-b)/Math.abs(b) && item.passes_2pct===(item.relative_to_G5<=.02),'Changed source comparison');
    }
    return {source:p,degree:45,source_center_h_mm:prior.h_mm,h_mm:m.h_mm,thickness_ratio:side.relative_wall,
        C_mm:m.C_mm,source_center_state:prior.npz_sha256,source_center_x:prior.x_sha256,
        current_constraint_rank:replay.recovered_row_rank,old_to_current_projector_error:replay.old_to_current_projector_error,
        measured_force_interval_N:interval,G3_G5_relaxed_force_difference_N:rd,by_rule:byRule,
        physical_response:row.physical_response,qualified_source_result:side.status,side_verified:'thicker',
        adjacent_displacement_space_qualified:false,scope:'The local minimum of radial force is positive on this high-amplitude K65/M9 plus 24 branch at the measured wall. The reported position and force offsets are local estimates.'};
}
const base=process.argv[2]||'.';
const spec=JSON.parse(fs.readFileSync(path.join(base,'parameters/a45_actual_positive_reaction_minimum_above_local_fold_4f20805d.json'),'utf8'));
const docs=Object.fromEntries(Object.entries(spec.sources).map(([name,s])=>{
    const bytes=fs.readFileSync(path.join(base,s.path));
    if(bytes.length!==s.bytes || createHash('sha256').update(bytes).digest('hex')!==s.sha256)throw Error('Changed original '+s.path);
    return [name,JSON.parse(bytes)];
}));
process.stdout.write(JSON.stringify(receive(spec,docs),null,2)+'\n');
