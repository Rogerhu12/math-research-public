import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
function receive(p, docs) {
    const check=(value,reason)=>{if(!value)throw Error(reason)};
    const fold=docs['connected_fold.json'], frame=docs['material_registration.json'];
    check(fold.contract===docs['identity.json'].contract && fold.status==='two_source_local_fold_candidates' &&
          fold.source_G3_G5_at_same_h_C && frame.natural_h_mm===.034 && frame.added_physical_labels.length===24,
          'Different 45-degree material frame or coupled source result');
    const centers={};
    for(const [tag,cur] of Object.entries(fold.measured_centers)) {
        const order=Number(tag.slice(1)), blocks={3:328,5:556}[order];
        const folder=cur.state.split('/states/')[0]+'/', index=folder+'states/blocks/full_section/index.json';
        const m=docs[folder+'progress.json'], t=docs[index], obs=m.latest_observation;
        check(blocks && m.order===order && m.angle_deg===45 && m.K===65 && m.M===9 &&
              m.h_mm===cur.h_mm && m.C_mm===cur.C_mm && m.x_sha256===cur.x_sha256 &&
              m.checkpoint_sha256===cur.npz_sha256 && m.status==='solved' && m.profile_contract===fold.contract &&
              t.completed===blocks && t.total===blocks && t.phase==='full_section' &&
              [t.members.H,t.members.force,t.members.force_bend].every(a=>a.length>0 && a.every(b=>b.file===b.sha256+'.npz')),
              'Different 45-degree material section for '+tag);
        check(obs.physical_coefficients===3744 && obs.all_fixed_coefficients===3736 &&
              obs.fixed_section_minimum_resolved && cur.physical_rank.fold_rank_resolved &&
              cur.directional_blocks.directional_derivatives.completed_blocks===blocks &&
              obs.projected_inf===cur.section_g_inf && obs.energy_J===cur.energy_J && obs.force_N===cur.r_N &&
              obs.k_N_per_mm===cur.k_N_per_mm && obs.dr_dh_N_per_mm===cur.dr_dh_N_per_mm,
              'Different force, spectrum, or source coverage for '+tag);
        centers[tag]={...cur, source:p.files[index].sha256, source_blocks:blocks,
            fixed_section_D_sha256:m.fixed_section_D_sha256,radial_lift_sha256:m.one_mm_radial_lift_sha256,
            minimum_fixed_section_resolved:obs.fixed_section_minimum_resolved};
    }
    check(centers.G3.h_mm===centers.G5.h_mm && centers.G3.C_mm===centers.G5.C_mm &&
          centers.G5.h_mm===fold.local_fold_h_mm,'Source centers differ');
    return {angle_deg:45,producer:{run_id:p.run_id,job_id:p.job_id,case:p.case,source_commit:p.source_commit,
        publication:p.publication,archive_id:p.archive_id,archive_name:p.archive_name,archive_bytes:p.archive_bytes,
        archive_sha256:p.archive_sha256},contract:fold.contract,status:fold.status,centers,
        local_fold_h_mm:fold.local_fold_h_mm,local_source_linear_h_envelope_mm:fold.local_source_linear_h_envelope_mm,
        displacement_space_convergence_verified:fold.displacement_space_convergence_verified,
        side_validation_complete:fold.side_validation_complete,converged_critical_h_mm:fold.converged_critical_h_mm,
        measured_trials:fold.trials.map(x=>({order:x.order,h_mm:x.h_mm,C_mm:x.C_mm,r_N:x.r_N,k_N_per_mm:x.k_N_per_mm})),
        frame:{natural_h_mm:frame.natural_h_mm,reference_sha256:frame.reference_sha256,
          retained:frame.retained,new_columns:frame.added_physical_labels.length,old_labels:frame.old_seed_labels.length,
          independent_labels:frame.independent_true_35_reconstruction_by_jet.length,
          maximum_relative_reconstruction_by_jet:frame.independent_true_35_reconstruction_by_jet.reduce(
             (acc,row)=>row.map((v,i)=>Math.max(v,acc[i])),[0,0,0,0,0,0]),
          all_35_pass:frame.all_35_pass_on_native_and_independent_samples},
        source_files:p.files};
}
const base=process.argv[2]||'.';
const p=JSON.parse(fs.readFileSync(path.join(base,'parameters/a45_measured_coupled_finite_space_fold_center_4f20805d.json')));
const docs={};
for(const [n,reg] of Object.entries(p.files)){
    const contents=fs.readFileSync(path.join(base,p.directory,n));
    if(contents.length!==reg.bytes||createHash('sha256').update(contents).digest('hex')!==reg.sha256)throw Error('Source mismatch '+n);
    docs[n]=JSON.parse(contents);
}
process.stdout.write(JSON.stringify(receive(p,docs),null,2)+'\n');
