import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function summarize(reg,run,root,failure,t,sp,ptr,common) {
    const ok=(a,m)=>{if(!a)throw new Error(m);};
    const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
    const near=(a,b)=>Math.abs(a-b)<2e-8;
    const f=t.final, p=ptr.observed, force=root.fields.force_candidate, surface=root.fields.surface_candidate;
    ok(run.run_id===reg.run && run.case===reg.case && run.source_sha===reg.source_sha &&
       run.script_sha256===reg.producer_sha256 && root.plan===reg.prior_plan_sha256 &&
       root.producer===reg.producer_sha256 && failure.type==='TimeoutError', 'Different actual budget producer');
    ok(t.origin.index===59 && t.origin.theta_deg===295 && t.origin.direction==='increasing' &&
       ptr.origin.index===89 && ptr.origin.theta_deg===275 && ptr.origin.direction==='decreasing' &&
       same(force.origin,t.origin) && same(surface.origin,ptr.origin) &&
       force.actual_prior.x_sha256!==surface.actual_prior.x_sha256, 'Different two physical parents');
    ok(t.stage==='complete' && same(f,force.final) && f.x_sha256===reg.complete.x && f.d_sha256===reg.complete.d &&
       t.endpoint_sha256===reg.complete.endpoint_sha256 && run.outputs['fields/force_candidate/'+t.endpoint].sha256===t.endpoint_sha256 &&
       t.spectrum_sha256===reg.complete.spectrum && same(sp.owner,[f.x_sha256,f.d_sha256,f.operator_identity]) &&
       sp.spectrum.sorted_eigenvalues.length===635 && sp.spectrum.dimension===635 &&
       sp.spectrum.sorted_eigenvalues[0]===t.spectrum_head.active_side_lowest &&
       sp.spectrum.classification===t.spectrum_head.classification && f.projected_inf<=2e-5 &&
       common.old_x===force.actual_prior.x_sha256 && common.new_x===f.x_sha256 && common.new_d===f.d_sha256 &&
       same(common.grid,[96,512]) && same(t.face.grid,[48,512]), 'Different outgoing field or read grids');
    ok(ptr.state_sha256===reg.next.endpoint_sha256 && p.x_sha256===ptr.x_sha256 && p.d_sha256===ptr.d_sha256 &&
       p.x_sha256===reg.next.x && p.d_sha256===reg.next.d && p.projected_inf===reg.next.full_projected_inf &&
       p.projected_inf>2e-5 && run.outputs['fields/surface_candidate/'+ptr.file].sha256===ptr.state_sha256 &&
       ptr.rule==='g5t512' && ptr.model_contract.direction==='decreasing' &&
       !run.outputs['fields/surface_candidate/terminal.json'] &&
       !run.outputs['fields/surface_candidate/reference_arrays/shell_gradient.npz'], 'Different returning iterate');
    ok(root.shared_work.computed_tiles===reg.shared_work.complete &&
       root.shared_work.source.tile_count===reg.shared_work.complete && common.per_finger_force_vectors.checked &&
       common.per_finger_force_vectors.actual.fingers.every((v,i)=>near(v.opening_axis_reaction_N,f.finger_N[i])),
       'Different work bank or endpoint force decomposition');
    return {source:reg, dimensions:{shell:639,allowed_shell:633,springs:2,total_allowed:635},
        source_work:{tiles:reg.shared_work.complete,outgoing295_new_work_inf:force.new_material_work_inf,
                     returning275_new_work_inf:surface.new_material_work_inf},
        outgoing295:{origin:t.origin,previous:force.actual_prior,final:f,five_gradients:t.gradient_arrays,
            independent_source:force.independent_source,spectrum:t.spectrum_head,
            HVP_probes:sp.spectrum.original_contact_gradient_validation.probes.map(d=>({
              direction:d.direction,active_set_unchanged:d.active_set_unchanged_at_both_steps,consistent:d.half_step_consistent})),
            actual_finger_vectors:common.per_finger_force_vectors.actual,common_grid:common.grid,
            actual_common_peak_envelope:common.actual,phase_comparison_at_96_by_512:common.adjacent,
            final_48_to_96_radial_sampling:common.current_48_to_96},
        returning275:{origin:ptr.origin,previous:surface.actual_prior,same_field_with_extra_phase:surface.same_field,
            last_accepted:p,state_sha256:ptr.state_sha256,terminal_pending:true},
        scope:'The outgoing and returning labels select two different history points from the original loop. The outgoing enlarged-space equilibrium has unresolved contact switching in its curvature probes. The returning budget field remains unstationary and requires its own new shell gradient.'};
}

const [registry,dir,out]=process.argv.slice(2);
if(!registry||!dir||!out) throw new Error('Use registration.json, the official case directory and an output JSON path.');
const reg=JSON.parse(fs.readFileSync(registry));
function read(file,expected) {
    const b=fs.readFileSync(file);
    if(createHash('sha256').update(b).digest('hex')!==expected) throw new Error('Different source '+file);
    return JSON.parse(b);
}
const run=read(path.join(dir,'run.json'),reg.receipt_sha256);
const names=['summary.json','failure_small.json','fields/force_candidate/terminal.json',
    'fields/force_candidate/spectrum.json','fields/surface_candidate/progress.json','fields/force_candidate/same_grid_peaks.json'];
const docs=names.map(k=>read(path.join(dir,'output',k),run.outputs[k].sha256));
fs.writeFileSync(out,JSON.stringify(summarize(reg,run,...docs),null,2)+'\n');
