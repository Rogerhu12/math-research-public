import { createHash } from 'node:crypto';
import { existsSync, readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const require=(value,message)=>{if(!value)throw Error(message);};
const digest=body=>createHash('sha256').update(body).digest('hex');
const encode=doc=>JSON.stringify(doc,null,2)+'\n';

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



const equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const hashValue=v=>typeof v==='string' && /^[0-9a-f]{64}$/.test(v);
const ratios=v=>Array.isArray(v)?v.map(x=>x.relative_to_fine):[v.relative_to_fine];

export function receive(p,read=readOriginal){
    const mf=checked(p.inputs.manifest,read), data=checked(p.inputs.comparison,read);
    const seen=checked(p.inputs.members,read), plan=checked(p.inputs.reader_plan,read), seg=checked(p.inputs.segment,read);
    require(mf.run_id===String(p.reader_archive.run_id) && mf.source_sha===p.reader_archive.source_commit &&
            mf.job.name===p.reader_job && mf.solver_step==='success' && mf.source_recovery==='success' &&
            mf.job.args.includes(p.inputs.reader_plan.sha256) && plan.inputs.segment[1]===p.inputs.segment.sha256,
            'Different archive reader or physical segment');
    for(const k of ['comparison','members']){
        const ref=p.inputs[k],name=ref.path.split('/output/')[1];
        require(mf.outputs[name].bytes===ref.bytes && mf.outputs[name].sha256===ref.sha256,'Different source output '+name);
    }
    require(equal(plan.archive,data.source) && equal(seg.physical_archive,data.anchor_archive) &&
            data.root_85===seg.coarse_endpoints['17'] && data.coarse90.endpoint===seg.coarse_endpoints['18'] &&
            data.status==='two true half steps with both same-control material and face reads',
            'Different original 85 degree equilibrium or refined comparison');
    const x=data.fine_controls['18'],y=data.fine_controls['19'],c=data.common_90,coarse=data.coarse90.actual;
    require(x.index===18 && y.index===19 && x.theta_deg===87.5 && y.theta_deg===90 &&
            x.source_predecessor===data.root_85 && y.source_predecessor===x.endpoint &&
            c.coarse_endpoint===data.coarse90.endpoint && c.fine_endpoint===y.endpoint && c.preceding_87p5===x.endpoint &&
            y.operator===coarse.operator_identity && y.operator===y.actual.operator_identity &&
            x.selected_seed==='source_predecessor' && y.selected_seed==='source_predecessor','Different refined branch');
    const prefix='held_85_to_90_step_2p5/';
    for(const row of [x,y]){
        const ref=seen[prefix+row.material_gradient.file],state=seen[prefix+row.endpoint];
        require(ref.sha256===row.material_gradient.npz_sha256 && hashValue(row.material_gradient.raw_sha256) &&
                state.sha256===row.endpoint.split('/').at(-1).slice(0,-4) &&
                row.x===row.actual.x_sha256 && row.d===row.actual.d_sha256 && row.actual.source_rule==='g5t512' &&
                row.actual.projected_inf<=2e-5 && row.actual.proper_pose,'Different measured field or gradient');
    }
    require(seen['physical_018.json'].sha256===seg.coarse90_physical_sha256 &&
            c.original_physical_sha256===seg.coarse90_physical_sha256 && seen[prefix+'physical_019.json'].sha256===c.fine_physical_sha256 &&
            equal(c.original_grid,[48,512]) && equal(c.fine_grid,c.original_grid),'Different two material readbacks');
    const qa=c.quantities, physical=['finger_N','finger_travel_mm','finger_area_mm2','amplitude_ratio','C_over_C0',
        'projected_C_mm','membrane_J','bending_J','shell_J','finger_J','contact_J','total_potential_J','min_area_ratio'];
    const passed={};
    for(const key of physical){
        const a=qa[key],fv=y.actual[key],cv=coarse[key],groups=Array.isArray(a)?a:[a];
        for(let i=0;i<groups.length;i++){
            const r=groups[i],fine=Array.isArray(fv)?fv[i]:fv,old=Array.isArray(cv)?cv[i]:cv;
            require(r.fine===fine && r.coarse===old && r.fine_minus_coarse===fine-old &&
                    r.relative_to_fine===Math.abs((fine-old)/fine),'Different adjacent response '+key);
        }
        passed[key]=ratios(a).every(value=>value!==null && value<=0.02);
    }
    const near_zero={};
    for(const key of ['upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','projected_S_mm']){
        const q=qa[key];
        require(q.fine===y.actual[key] && q.coarse===coarse[key],'Different near-zero observable');
        near_zero[key]={coarse:q.coarse,fine:q.fine,absolute_difference:Math.abs(q.fine_minus_coarse),
                       relative_to_fine_as_recorded:q.relative_to_fine};
    }
    const faces={};
    for(const k of ['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain']){
        const r=c.face_comparison[k];
        require(r.fine===c.fine_face[k] && r.coarse===c.original_face[k] &&
                r.absolute_difference===Math.abs(r.fine-r.coarse),'Different common face peak '+k);
        faces[k]={...r,within_two_percent:r.relative_to_fine!==null && r.relative_to_fine<=0.02};
    }
    const axes={};
    for(const k of ['g3t512','g5t256']){
        const coarse=c.coarse_axes[k],fine=c.fine_axes[k];
        axes[k]={coarse_residual_N:coarse.projected_inf,fine_residual_N:fine.projected_inf,
                 stationary_on_coarse_state:coarse.stationary,stationary_on_fine_state:fine.stationary};
    }
    const control=row=>({index:row.index,theta_deg:row.theta_deg,endpoint:row.endpoint,source_predecessor:row.source_predecessor,
        x:row.x,d:row.d,operator:row.operator,shell_gradient:row.material_gradient,source_step_sha256:row.source_step_sha256,
        selection:row.selected_seed,finger_N:row.actual.finger_N,upper_Nm:row.actual.upper_drive_torque_Nm,
        lower_Nm:row.actual.lower_drive_torque_Nm,total_Nm:row.actual.drive_torque_Nm,amplitude_ratio:row.actual.amplitude_ratio,
        projected_inf:row.actual.projected_inf,total_potential_J:row.actual.total_potential_J});
    return {thickness_mm:0.6,waist:'compliant',lower_pole:'synchronous',control_degrees:[85,87.5,90],
        common_parent_85:data.root_85,original_90_endpoint:data.coarse90.endpoint,refined_controls:[control(x),control(y)],
        original_steps_deg:[5],refined_steps_deg:[2.5,2.5],same_coefficients_travels_and_contact_operator:c.same_state_and_contact_operator,
        coefficient_l2_mm:c.coefficient_l2_mm,travel_difference_mm:c.travel_difference_mm,adjacent_responses:qa,
        within_two_percent:passed,small_signed_components:near_zero,material_face_comparison:faces,
        coarse_90_shape:c.coarse_shape,fine_90_shape:c.fine_shape,independent_sources:axes,face_grid:c.fine_grid,
        original_step_residual:coarse.projected_inf,refined_step_residual:y.actual.projected_inf,
        scope:'The two accepted half-steps start at the same measured 85 degree equilibrium. Forces, amplitude, energies and face peaks are compared at 90 degrees. The small torque and sine components are reported with their absolute differences.',
        producer_archive:data.source,source_85_archive:data.anchor_archive,reader_archive:p.reader_archive,
        source_inputs:p.inputs,new_five_degree_nodes:0,new_equilibria_in_receipt:0,new_source_integrations:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
