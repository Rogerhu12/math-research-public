import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {resolve} from 'node:path';

const require=(test,msg)=>{if(!test)throw Error(msg);};
const hash=body=>createHash('sha256').update(body).digest('hex');
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const validHash=s=>/^[0-9a-f]{64}$/.test(s);
function original(ref) {
    try {
        const bytes=readFileSync(ref.path);
        if(bytes.length===ref.bytes && hash(bytes)===ref.sha256)return bytes;
    } catch(e) {if(e.code!=='ENOENT')throw e;}
    return execFileSync('git',['show',ref.commit+':./'+ref.path],{maxBuffer:100000});
}
function checked(ref,read) {
    const bytes=Buffer.from(read(ref));
    require(bytes.length===ref.bytes && hash(bytes)===ref.sha256,'Different numerical document '+ref.path);
    return JSON.parse(bytes.toString('utf8'));
}
export function receive(p,read=original){
    const data=Object.fromEntries(Object.entries(p.sources).map(([k,v])=>[k,checked(v,read)]));
    const {window,manifest,plan,producer}=data;
    const input=producer.actual_archive;
    const parent=input.requested_window.last_independently_read;
    const archive=window.archive;
    require(manifest.solver_step==='success'&&Number(manifest.run_id)===p.reader_run
        &&manifest.source_sha===p.reader_head&&manifest.job.args.includes(p.sources.plan.sha256)
        &&manifest.outputs[p.sources.window.path.split('/').at(-1)].sha256===p.sources.window.sha256
        &&plan.producer_request[1]===p.sources.producer.sha256 && same(archive,plan.archive)
        &&window.status==='actual window received'&&window.new_equilibria===0&&window.new_source_integrations===0,
        'Different signed original source or readback');
    const rows=window.actual_window,n=window.accepted_count;
    require(input.accepted_count===window.previously_accepted && input.accepted_count===25
        &&[25,26].includes(n) && rows.length===n-22 && window.added_count===n-25
        &&window.completed_requested_window===(n===26) && validHash(window.material_model),
        'Different torque window or number of measured controls');
    for(const [j,row] of rows.entries()){
        require(row.index===j+22 && Math.abs(row.theta_deg-5*row.index)<1e-10&&row.projected_inf<=2e-5
            && [row.x,row.d,row.operator,row.material_gradient,row.source_step_sha256].every(validHash)
            && row.source_step.sha256===row.source_step_sha256 && row.observed.lower_drive_torque_Nm!==undefined
            && Number.isFinite(row.observed.upper_drive_torque_Nm)&&Number.isFinite(row.observed.drive_torque_Nm)
            && row.observed.finger_N.every(Number.isFinite) && (!j||row.source_predecessor===rows[j-1].endpoint),
            'Different measured stationary control or chronological predecessor');
    }
    const old=rows[2];
    require(old.endpoint===parent.endpoint&&old.x===parent.x&&old.d===parent.d&&old.material_gradient===parent.source_gradient,
        'Different previously accepted 120 degree source');
    const last=rows.at(-1),torque=rows.map(v=>v.observed.drive_torque_Nm);
    const summary={scope:'Measured outgoing fixed-gap synchronous path through the accepted control',
        sampled_angles_degrees:rows.map(v=>v.theta_deg),total_torques_Nm:torque,
        upper_torques_Nm:rows.map(v=>v.observed.upper_drive_torque_Nm),
        lower_torques_Nm:rows.map(v=>v.observed.lower_drive_torque_Nm),
        absolute_125_torque_below_120:n===26?Math.abs(torque[3])<Math.abs(torque[2]):null,
        absolute_120_exceeds_115_and_125:n===26?Math.abs(torque[2])>Math.max(Math.abs(torque[1]),Math.abs(torque[3])):null};
    return {original_readback:p.sources.window,original_physical_archive:archive,
        cases:[{thickness_mm:.6,waist:'fixed',lower_pole:'synchronous',previous_count:25,accepted_count:n,
            previous_endpoint:old.endpoint,archive_id:archive.archive_id,sha256:archive.archive_sha256,
            accepted:rows.slice(3),last_accepted:last,actual_window:rows,interval_extrema:window.interval_extrema,
            next_candidates:window.next_candidates,original_stops:window.original_stops}],
        measured_torque_window:summary,original_count_source:window.original_counts,
        added_controls:n-25,new_equilibria:0,new_source_integrations:0};
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(JSON.stringify(receive(p))+'\n');
}
