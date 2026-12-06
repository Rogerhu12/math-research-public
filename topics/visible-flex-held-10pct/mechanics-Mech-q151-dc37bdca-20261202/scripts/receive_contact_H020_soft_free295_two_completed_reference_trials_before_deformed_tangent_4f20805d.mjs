import { createHash } from 'node:crypto';
import { existsSync, readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const require=(value,message)=>{if(!value)throw Error(message);};
const digest=body=>createHash('sha256').update(body).digest('hex');
const encode=doc=>JSON.stringify(doc)+'\n';

function checked(ref,read) {
    const body=Buffer.from(read(ref));
    require(body.length===ref.bytes && digest(body)===ref.sha256,'Different original '+ref.path);
    return JSON.parse(body.toString('utf8'));
}

function readOriginal(ref) {
    if(existsSync(ref.path)) {
        const local=readFileSync(ref.path);
        if(local.length===ref.bytes && digest(local)===ref.sha256)return local;
    }
    return execFileSync('git',['show',ref.publication+':./'+ref.path],{maxBuffer:100000});
}



const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);

export function receive(p,read=readOriginal) {
    const m=checked(p.manifest,read),v=checked(p.report,read),reg=checked(p.registration,read);
    const name='received_295_actual_4096_material_cursor.json';
    require(m.solver_step==='success' && m.run_id.toString()==='47687488868' && m.case===m.job.name &&
        m.job.args.includes(p.registration.sha256) && m.outputs[name].bytes===p.report.bytes &&
        m.outputs[name].sha256===p.report.sha256 && same(v.archive,reg.archive) &&
        v.target_angle_deg===295 && v.shape_coefficients===1935 && v.allowed_shell_directions===1929 &&
        v.spring_coordinates===2 && v.source_rule==='g5t4096' && v.new_equilibria===0 && v.new_source_integrations===0,
        'Different original stopped finite-shell field');
    const obs=v.current,trial=v.source_groups.find(item=>item.member.endsWith('/candidates.npz'));
    const tile=v.source_groups.find(item=>item.member.endsWith('/actual_tiles.npz'));
    require(v.source_groups.length===2 && same(v.initial_4096,obs) && obs.x_sha256===reg.initial_x_sha256 &&
        obs.d_sha256===reg.initial_d_sha256 && obs.operator_identity===reg.operator && obs.projected_inf===reg.initial_projected_inf &&
        obs.projected_inf>2e-5 && v.gradient.raw_sha256===reg.initial_material_gradient &&
        v.original_2048_endpoint===reg.original_endpoint && v.original_stop.details.type==='TimeoutError' &&
        v.original_stop.details.traceback.includes('in _tangent') && v.stage==='original measured 4096 variation restored' &&
        v.resume_incomplete_source===false,'Different accepted source or stop');
    const group=tile.identity.group;
    require(tile.done===tile.total && tile.total===2218 && tile.remaining===0 && same(tile.valid,[true,true]) &&
        same(trial.identity.source_order,[1,.5]) && same(group.indices,[0,1]) &&
        same(trial.fields,tile.fields) && same(tile.fields,tile.identity.state_sha256) &&
        same(group.points,trial.fields.map((x,i)=>[x,trial.travel[i]])) && trial.identity.gradient===v.gradient.raw_sha256 &&
        trial.identity.parent_x===obs.x_sha256 && trial.identity.parent_d===obs.d_sha256 &&
        same(trial.identity.frame,group.frame) && trial.identity.frame.operator===obs.operator_identity &&
        trial.identity.frame.source===v.source_rule && tile.identity.source.order===5 && tile.identity.source.nt===4096 &&
        tile.identity.schedule_length===tile.total,'Different completed reference proposals');
    return {fixture:[.2,'compliant','free'],angle_deg:295,index:59,source:v.source_rule,
        physical_archive:v.archive,original_2048_endpoint:v.original_2048_endpoint,current_state:v.current_state,
        gradient:v.gradient,current:obs,threshold:2e-5,stationary:false,source_schedule_tiles:tile.total,
        reference_proposals:group.points.map(([x,d],i)=>({alpha:trial.identity.source_order[i],x,d,valid:tile.valid[i],
            source_tiles:tile.done})),candidate_array:trial.member,
        candidates_sha256:trial.sha256,candidate_payloads:trial.raw_arrays,sum_array:tile.member,
        sum_sha256:tile.sha256,summed_payloads:tile.raw_arrays,source_frame:trial.identity.frame,
        stopping_operation:'deformed shell tangent',stop_type:v.original_stop.details.type,
        original_failure:v.original_stop.member,original_measurement:p.report,no_incomplete_material_sweep:true,
        new_equilibria:0,new_source_integrations:0,new_held_history_nodes:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
