import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';

function receipt(reg, run, terminal, pointer, spectrumDocument, history) {
    function check(ok, message) {
        if (!ok) throw new Error(message);
    }
    function same(a, b) {
        return JSON.stringify(a) === JSON.stringify(b);
    }
    const f = terminal.final, sp = spectrumDocument.spectrum, contract = pointer.model_contract;
    check(run.run_id === reg.run && run.case === reg.case && run.source_sha === reg.submission &&
        run.script_sha256 === reg.producer && run.solver_step === 'success', 'Different registered run');
    check(terminal.stage === 'complete' && history.stage === 'complete' && same(f, history.final) &&
        same(f, pointer.observed) && f.x_sha256 === pointer.x_sha256 && f.d_sha256 === pointer.d_sha256 &&
        terminal.endpoint === pointer.file && terminal.endpoint_sha256 === pointer.state_sha256 &&
        run.outputs['field/'+pointer.file].sha256 === pointer.state_sha256 &&
        history.terminal_sha256 === reg.members['field/terminal.json'] &&
        terminal.spectrum_sha256 === reg.members['field/spectrum.json'] &&
        same(spectrumDocument.owner, [f.x_sha256, f.d_sha256, f.operator_identity]), 'Different terminal owner');
    check(contract.fixture === 'h080-compliant-sync' && contract.index === 9 && contract.theta_deg === 45 &&
        contract.end === 'sync' && contract.gap === 'compliant' && same(contract.contact,[48,1536,128,1]) &&
        terminal.full_allowed === 634 && sp.dimension === 634 && sp.sorted_eigenvalues.length === 634 &&
        sp.sorted_eigenvalues.every((v,i,a) => Number.isFinite(v) && (!i || a[i-1] <= v)) &&
        sp.sorted_eigenvalues[0] === terminal.spectrum_head.active_side_lowest &&
        sp.classification === terminal.spectrum_head.classification && f.projected_inf <= 2e-5 &&
        pointer.rule === 'g5t512' && same(terminal.face.grid,[48,512]), 'Different physical chart or field');
    const rereads = Object.fromEntries(Object.entries(terminal.source_axes).map(([key, row]) => {
        check(row.actual.source_rule === key && row.actual.x_sha256 === f.x_sha256 &&
            row.actual.d_sha256 === f.d_sha256 && row.actual.operator_identity === f.operator_identity &&
            row.stationary === (row.actual.projected_inf <= 2e-5), 'Different independent source reading');
        return [key,{g_inf:row.actual.projected_inf, g_l2:row.actual.projected_l2, stationary:row.stationary}];
    }));
    const checks = sp.original_contact_gradient_validation;
    const probes = checks.probes.map(p => ({
        direction:p.direction, centered_errors:p.tests.map(v=>({step:v.step, error_l2:v.centered_error_l2,
            floating_floor:v.floating_floor})), coarse_to_half_l2:p.coarse_to_half_l2, tolerance:p.comparison_tolerance,
        passed_original_test:p.half_step_consistent, active_set_unchanged:p.active_set_unchanged_at_both_steps
    }));
    const v = history.actual_finger_vectors;
    check(v.x_sha256 === f.x_sha256 && v.d_sha256 === f.d_sha256 &&
        same(v.fingers.map(s=>s.opening_axis_reaction_N), f.finger_N) &&
        same(terminal.gradient_arrays.projected_total.shape,[634]) &&
        same(terminal.gradient_arrays.shell_gradient.shape,[639]), 'Different force or material derivative');
    const faceAxes = Object.fromEntries(['radial','angular'].map(axis => {
        const r = terminal.face[axis];
        return [axis,{passes:r.passes, failed:r.failed, relative_to_fine:Object.fromEntries(
            Object.entries(r.items).map(([k,e])=>[k,e.relative_to_fine]))}];
    }));
    return {source:reg, stage:'complete within the retained held space',
        held_fixture:contract, actual_origin:terminal.origin, previous_G5_budget:history.previous_state,
        prior_physical_field:contract.source_result.endpoint_sha256, current_endpoint:terminal.endpoint_sha256,
        terminal:f, source_axes:rereads, signed_integral_gradients:terminal.gradient_arrays, fingers:v,
        old_restricted_to_augmented:terminal.initial_to_final, common_read_grid:terminal.face.grid,
        common_peak_envelope:terminal.face.envelope, common_peak_coordinates:terminal.face.coordinates,
        reading_axes:faceAxes, spectrum:{...terminal.spectrum_head, owner:spectrumDocument.owner, probes,
            all_probed_HVPs_consistent:checks.all_probed_HVPs_consistent,
            all_probed_active_sets_unchanged:checks.all_probed_active_sets_unchanged,
            lowest_original_full_gradient:sp.weakest_original_full_gradient},
        scope:'One held outgoing 45-degree state. The native field and the earlier phase-restricted pre-release field are separate parents. Its full spectrum has the reported calibration classification. The earlier two releases and the independent 90-degree state keep their own owners. Displacement-space, finer-pad and chronological convergence remain separate.'};
}

// Run with the registered plan, the original case directory containing run.json and output/, and a result path.
const [registrationPath, caseDir, resultPath] = process.argv.slice(2);
if (!registrationPath || !caseDir || !resultPath) {
    throw new Error('Usage: node contact_H080_held45_phase634_receive_4f20805d.mjs registration.json case_dir result.json');
}
const sha = bytes => createHash('sha256').update(bytes).digest('hex');
const reg = JSON.parse(fs.readFileSync(registrationPath));
function readSigned(file, expected) {
    const data = fs.readFileSync(file);
    if (sha(data) !== expected) throw new Error('Digest differs for '+file);
    return JSON.parse(data);
}
const run = readSigned(path.join(caseDir,'run.json'), reg.run_sha256);
const docs = ['field/terminal.json','field/progress.json','field/spectrum.json','pre_release_progress.json'].map(k=>{
    if (reg.members[k] !== run.outputs[k].sha256) throw new Error('Different member '+k);
    return readSigned(path.join(caseDir,'output',k),reg.members[k]);
});
fs.writeFileSync(resultPath, JSON.stringify(receipt(reg,run,...docs),null,2)+'\n');
