import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';

function receive(q, docs) {
    const run=docs['run.json'], terminal=docs['output/field/terminal.json'], spectrum=docs['output/field/spectrum.json'];
    const progress=docs['output/field/progress.json'], phase=docs['output/phase_work_summary.json'];
    const check=(value,message)=>{if(!value)throw Error(message);};
    check(String(run.run_id)===String(q.run)&&run.case===q.case&&run.source_sha===q.source&&run.script_sha256===q.producer&&run.solver_step==='success','Different measured run');
    for(const [key,record] of Object.entries(q.membership)){
        if(key.startsWith('output/'))check(run.outputs[key.slice(7)].sha256===record.sha256&&run.outputs[key.slice(7)].bytes===record.bytes,'Different official member '+key);
    }
    const x=terminal.final.x_sha256,d=terminal.final.d_sha256,owner=terminal.final.operator_identity;
    check(terminal.stage==='complete'&&phase.stage==='complete'&&phase.terminal_sha256===q.membership['output/field/terminal.json'].sha256,'Incomplete or unrelated final phase field');
    check(terminal.origin.index===85&&terminal.origin.theta_deg===295&&terminal.origin.direction==='decreasing'&&terminal.full_allowed===839,'Wrong actual history');
    check(spectrum.owner[0]===x&&spectrum.owner[1]===d&&spectrum.owner[2]===owner&&progress.x_sha256===x&&progress.d_sha256===d,'Different spectrum or field owner');
    check(terminal.endpoint===progress.file&&terminal.endpoint_sha256===progress.state_sha256&&run.outputs['field/'+progress.file].sha256===terminal.endpoint_sha256,'Different archived endpoint');
    check(terminal.spectrum_sha256===q.membership['output/field/spectrum.json'].sha256,'Different returned spectrum');
    const eig=spectrum.spectrum.sorted_eigenvalues,classification=terminal.spectrum_head;
    check(eig.length===839&&eig.every((v,i)=>Number.isFinite(v)&&(i===0||v>=eig[i-1]))&&Math.abs(eig[0]-classification.active_side_lowest)<1e-12&&classification.classification===spectrum.spectrum.classification,'Incomplete measured spectrum');
    for(const [key,rec] of Object.entries(terminal.gradient_arrays))check(run.outputs['field/'+rec.path].sha256===rec.npz_sha256,'Different registered derivative '+key);
    const cmp=phase.comparison_same_control;
    check(cmp.increasing_index===59&&cmp.decreasing_index===85&&cmp.incoming_x===x&&cmp.incoming_d===d&&cmp.outgoing_x!==x,'Different outgoing and return pair');
    const values={};
    for(const key of ['membrane_J','bending_J','shell_J','finger_J','contact_J','total_potential_J','finger_N','finger_travel_mm','finger_area_mm2','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','projected_C_mm','projected_S_mm','amplitude_ratio','projected_inf','projected_l2','proper_pose','constraint_residual'])values[key]=terminal.final[key];
    return {source:q,history:{index:85,direction:'decreasing',angle_deg:295,thickness_mm:0.2,gap:'compliant',lower_end:'free',independent_springs:2,full_allowed:839},field:{x,d,owner,endpoint:terminal.endpoint,sha256:terminal.endpoint_sha256},loading:values,spectrum:classification,independent_source:phase.independent_source_residuals,pressure:terminal.hand.fingers,finger_vectors:terminal.finger_vectors,face_grid:terminal.face.grid,face_envelope:terminal.face.envelope,peak_readback:{radial:terminal.face.radial,angular:terminal.face.angular},return_phase_change:terminal.initial_to_final,return_phase_change_at_common_face_sampling:phase.return_phase_space_faces,same_angle_separate_histories:cmp,registered_derivatives:terminal.gradient_arrays,interpretation:'The two separately solved 295-degree histories nearly coincide in these measured quantities at K16 with twelve additional material-phase directions and the fine fingertip grid. Their coefficient arrays are distinct. The rest of either loading and release path requires its own measured states. Numerical arrays in the official archive are identified here through the hash-registered run member records.'};
}

const [task,registration,out]=process.argv.slice(2);
if(!out)throw Error('Expected task directory, registration JSON and destination JSON');
const q=JSON.parse(readFileSync(registration,'utf8'));
const docs={};
for(const [path,identity] of Object.entries(q.membership)){
    const bytes=readFileSync(resolve(task,q.result_directory,path));
    if(bytes.length!==identity.bytes||createHash('sha256').update(bytes).digest('hex')!==identity.sha256)throw Error('Different registered small member '+path);
    docs[path]=JSON.parse(bytes.toString('utf8'));
}
writeFileSync(out,JSON.stringify(receive(q,docs),null,2)+'\n');
