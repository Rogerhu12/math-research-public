import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {fileURLToPath} from 'node:url';

function summarize(q,run,docs){
    function check(ok,msg){if(!ok)throw Error(msg)}
    const s=docs['fingertip_summary.json'],t=docs['field/terminal.json'],p=docs['field/progress.json'],
        sp=docs['field/spectrum.json'],c=s.new_contract;
    const e=sp.spectrum.sorted_eigenvalues,a=t.final,id=t.endpoint_sha256;
    check(run.run_id===q.run && run.case===q.case && run.source_sha===q.source_sha &&
          run.script_sha256===q.producer && run.solver_step==='success','Different fine-pad producer');
    check(s.stage===t.stage && s.stage==='complete' && s.terminal_sha256===q.members['field/terminal.json'] &&
          id===p.state_sha256 && run.outputs['field/'+p.file].sha256===id &&
          t.full_allowed===633 && s.shell_coordinates===639 && s.shell_allowed===633 && s.independent_spring_travels===0 && a.finger_travel_mm.every(x=>x===0) &&
          t.spectrum_sha256===q.members['field/spectrum.json'] && sp.owner.join() === [a.x_sha256,a.d_sha256,a.operator_identity].join() &&
          e.length===633 && e.every((v,i)=>Number.isFinite(v)&&(!i||v>=e[i-1])) &&
          e[0]===sp.spectrum.active_side_lowest && sp.spectrum.classification===t.spectrum_head.classification &&
          a.x_sha256===p.x_sha256 && a.d_sha256===p.d_sha256 && a.projected_inf===p.observed.projected_inf,
          'Different same-state field, spectrum or residual');
    for (const [key,v] of Object.entries(t.gradient_arrays)){
        const rec=run.outputs['field/'+v.path];
        check(rec.sha256===v.npz_sha256 && rec.npy_raw_payload_sha256['values.npy']===v.raw_sha256,'Different derivative '+key);
    }
    const grids={old_weights:{grid:s.original_pad,band_count:c.old_reference_weight_hashes.length,weights:c.old_reference_weight_hashes},
        fine_weights:{grid:s.target_pad,band_count:c.new_reference_weight_hashes.length,weights:c.new_reference_weight_hashes,
        centers_sha256:c.centers,profile:docs['numeric_profile_selection.json']}};
    const refine=sp.spectrum.same_discrete_field_refinement;
    check(refine.original_full_dimension===633 && refine.original_complete_matrix_lambda===e[0] &&
        refine.final_classification==='resolved_positive_by_same_field_common_lower_bound' &&
        refine.lower_bound===refine.common_tangent.direct_full_downdate_lower && refine.lower_bound>sp.spectrum.tolerance &&
        refine.actual_contact.active_set_sha256===s.final_vectors.activity.active_set_sha256,'Different active set or refinement');
    check(grids.old_weights.band_count===13 && grids.fine_weights.band_count===25 && t.face.grid.join()==='48,512' &&
          s.final_vectors.x_sha256===a.x_sha256 && s.final_vectors.d_sha256===a.d_sha256 &&
          s.twice_penalty_same_field.x===a.x_sha256 && s.twice_penalty_same_field.d===a.d_sha256 &&
          s.twice_penalty_same_field.shell_gradient===t.gradient_arrays.shell_gradient.raw_sha256,'Different quadrature or same-field penalty diagnostic');
    return {source:q,stage:t.stage,fixture:{thickness_mm:.8,gap:'fixed',end:'free',index:10,direction:'increasing',
            theta_deg:50,penalty_N_per_mm3:128,fixed_finger_travel_mm:[0,0]}, admitted:{shell_coordinates:639,shape_gauge_rows:6,
            shell_directions:633,independent_finger_travels:0,loaded_directions:633,retained_intermediate_material_directions:12},
            reference_weights:grids,coordinate_frame:s.frame_sha256,held_endpoint:id,terminal_gradients:t.gradient_arrays,
            old_tip_rule:{grid:s.original_pad,actual:s.old,spectrum:s.former_spectrum},actual:a,
            source_axes:Object.fromEntries(Object.entries(t.source_axes).map(([k,v])=>[k,{stationary:v.stationary,
                projected_inf:v.actual.projected_inf,projected_l2:v.actual.projected_l2}])),
            actual_spectrum:t.spectrum_head,same_state_refinement:refine,hand_fit:t.hand.fit,fingers:t.hand.fingers,world_vectors:s.final_vectors,
            adjacent_tip_rules:s.old_to_new,common_face_grid:t.face.grid,common_face:t.face.envelope,
            adjacent_tip_rules_on_common_faces:s.matched_face,terminal_face_axes:{radial:t.face.radial,angular:t.face.angular},
            terminal_peak_locations:t.face.coordinates,same_field_double_penalty:s.twice_penalty_same_field,
            scope:'This outgoing 50-degree equilibrium uses the 633 allowed direct-phase coordinates and zero finger travel. The adjacent tip rules share the same shell coordinates and penalty. The doubled penalty readings use the unchanged physical field. The same-state positive lower estimate applies to the measured discrete contact geometry. A full loading cycle and wider spatial approximations require their own tests.'};
}

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const input=process.argv[2]||path.join(root,'parameters/contact_H080_fixed_free50_phase633_fingertip_receipt_4f20805d.json');
const q=JSON.parse(fs.readFileSync(input,'utf8'));
function read(file,sha){const bytes=fs.readFileSync(file);if(crypto.createHash('sha256').update(bytes).digest('hex')!==sha)throw Error('Changed '+file);return JSON.parse(bytes)}
const rr=read(path.join(root,q.manifest),q.manifest_sha256),docs={};
for(const [n,h] of Object.entries(q.members)){if(rr.outputs[n].sha256!==h)throw Error('Changed member '+n);docs[n]=read(path.join(root,path.dirname(q.manifest),'output',n),h)}
process.stdout.write(JSON.stringify(summarize(q,rr,docs),null,2)+'\n');
