import { readFileSync, writeFileSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';
function receive(reg, raw, hash) {
    function require(value, reason) {
        if (!value) throw Error(reason);
    }
    function read(name, record) {
        const value=raw[name];
        require(typeof value==='string' && new TextEncoder().encode(value).length===record.bytes &&
            hash(value)===record.sha256,'Different registered file '+name);
        return JSON.parse(value);
    }
    const run=read('run.json',reg.manifest);
    require(run.run_id===reg.run && run.source_sha===reg.source_sha && run.case===reg.case &&
        run.solver_step==='success' && run.script_sha256===reg.producer_sha256 &&
        run.job.script===reg.producer && run.job.args[3]===reg.plan_sha256,'Different producer');
    const documents={};
    for (const [name,meta] of Object.entries(reg.members)) {
        require(run.outputs[name].sha256===meta.sha256 && run.outputs[name].bytes===meta.bytes,'Different registered member '+name);
        documents[name]=read(name,meta);
    }
    const s=documents['ritz_summary.json'], p=documents['progress.json'], spec=documents['current_soft_spectrum.json'].spectrum;
    const f=s.final, current=run.outputs[s.endpoint], previous=s.parent;
    require(s.stage==='complete' && s.producer_sha256===reg.producer_sha256 && s.plan_sha256===reg.plan_sha256 &&
        s.old_K===28 && s.target_K===32 && s.fixed_M===8 && s.retained_enrichment===27 &&
        s.old_full_allowed===1451 && s.fine_full_allowed===1655 && s.physical_finger_travels===2 &&
        previous.h_mm===.2 && previous.index===59 && previous.theta_deg===295 && previous.direction==='increasing' &&
        p.model_contract.contact_radial===96 && p.model_contract.contact_angular===3072 &&
        p.model_contract.penalty===128 && p.model_contract.end==='free' && p.model_contract.gap==='compliant',
        'Different K28/K32 states, history, fingers or control');
    require(current.sha256===p.state_sha256 && p.file===s.last_field.file &&
        run.outputs[p.file].sha256===current.sha256 && current.npy_raw_payload_sha256['x.npy']===f.x_sha256 &&
        current.npy_raw_payload_sha256['d.npy']===f.d_sha256 && p.x_sha256===f.x_sha256 &&
        p.d_sha256===f.d_sha256 && p.observed.projected_inf===f.projected_inf &&
        p.observed.total_potential_J===f.total_potential_J && f.proper_pose &&
        JSON.stringify(s.face_comparison_grid)==='[48,512]' && run.outputs['ritz_result.json'].sha256===s.detailed_sha256,
        'Different physical coordinates, pointer or common face grid');
    const e=spec.sorted_eigenvalues, h=s.spectrum_head;
    require(s.spectrum_sha256===reg.members['current_soft_spectrum.json'].sha256 && e.length===1655 &&
        spec.dimension===h.dimension && e.every((v,i)=>Number.isFinite(v) && (!i||e[i-1]<=v)) &&
        h.classification===spec.classification && e[0]===h.active_side_lowest &&
        spec.active_side_lowest===h.active_side_lowest && spec.tolerance===h.tolerance,'Different measured spectrum');
    require(s.world_finger_vectors.checked && s.world_finger_vectors.actual.x_sha256===f.x_sha256 &&
        s.world_finger_vectors.actual.d_sha256===f.d_sha256 &&
        s.current_material_locations.x_sha256===f.x_sha256 && s.parent_material_locations.x_sha256===previous.x_sha256,
        'Different contact or strain location owner');
    return {source:reg,previous,endpoint:{name:s.endpoint,...current},material_coordinates:s.retained_full_gradient_indices,
        original_frame:s.parent_reference,inclusion:s.inclusion,target_frame:s.target_frame_identity,
        initial_added_radial_residual:s.initial.added_shell_residual_inf,
        final:f,spectrum:h,source_axes:s.source_axes,common_face_grid:s.face_comparison_grid,
        adjacent_quantities:s.quantities_adjacent,adjacent_finger_readings:s.hand_adjacent,
        adjacent_face_envelopes:s.face_adjacent,final_face_sampling:s.face_sampling,
        fingers:s.current_hand.fingers,world_finger_vectors:s.world_finger_vectors.actual,fit:s.current_hand.fit,
        parent_pressure_and_signed_strain_positions:s.parent_material_locations,
        current_pressure_and_signed_strain_positions:s.current_material_locations,
        timing_s:s.timing_s,scope:'One actual outgoing 295-degree equilibrium for the soft fingers and free lower polar patch. The independent radial spaces use the same material phase chart, pressure rule and face grid. Each signed extremum has its own material position.'};
}
const root=fileURLToPath(new URL('..',import.meta.url));
const reg=JSON.parse(readFileSync(join(root,'parameters/contact_H020_actual_out295_K32_adjacent_fine_pads_4f20805d.json'),'utf8'));
const directory=process.argv[2]||join(root,reg.run_directory);
const files={'run.json':readFileSync(join(directory,'run.json'),'utf8')};
for(const key of Object.keys(reg.members)) files[key]=readFileSync(join(directory,'output',key),'utf8');
const result=receive(reg,files,s=>createHash('sha256').update(s,'utf8').digest('hex'));
const output=process.argv[3]||join(root,'results/contact_H020_actual_out295_K32_adjacent_fine_pads_4f20805d.json');
writeFileSync(resolve(output),JSON.stringify(result,null,2)+'\n');
