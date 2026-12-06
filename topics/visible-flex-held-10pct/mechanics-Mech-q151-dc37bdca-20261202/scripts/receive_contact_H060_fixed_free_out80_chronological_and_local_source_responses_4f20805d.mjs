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



export function receive(plan,read=readOriginal) {
    const docs=Object.fromEntries(Object.entries(plan.inputs).map(([k,v])=>[k,checked(v,read)]));
    const {physical_history:base,path_receipt:formal,path,refined}=docs;
    const current=formal.cases.find(c=>c.thickness_mm===.6 && c.waist==='fixed' && c.lower_pole==='free_yaw');
    const a=path.last_accepted,b=refined.final;
    const row=current.added_controls.find(r=>r[0]===16),cols=current.added_columns;
    const old=Object.fromEntries(cols.map((key,i)=>[key,row[i]]));
    require(base.h_mm===.6 && base.fixture==='fixed-free' && base.coordinates.shell===4131 &&
        base.coordinates.allowed_shell===4125 && base.coordinates.equatorial_finger_travel===0 &&
        base.coordinates.material_rule==='g5t512' && base.accepted.at(-1).endpoint===path.old_published_last.endpoint &&
        current.compact_source.sha256===plan.inputs.path.sha256 && a.index===16 && a.theta_deg===80 &&
        current.current_endpoint===a.endpoint && current.material_gradient===a.material_gradient &&
        a.endpoint==='path_objects/'+old.endpoint_sha256+'.npz' && a.d===refined.travel &&
        refined.fixture==='H150, h=0.6 mm, fixed gap, free lower pole, outgoing 80 degrees' &&
        refined.physical_frame.coordinates[1]===4203 && refined.physical_frame.allowed[1]===4197 &&
        refined.physical_x===b.x_sha256 && refined.physical_owner===b.operator_identity &&
        b.source_rule==='g5t4096' && refined.source_G3_4096.stationary && a.projected_inf<=2e-5 && b.projected_inf<=2e-5,
        'Different grip, angle or measured source fields');
    function maximum(q,name) {return Math.max(Math.abs(q[name+'_max']),Math.abs(q[name+'_min']));}
    function item(key,from,to,units) {
        require(old[key]===from && [from,to].every(Number.isFinite),'Different original '+key);
        const difference=Math.abs(from-to),relative=to!==0?difference/Math.abs(to):null;
        return {unit:units,chronological:from,local:to,absolute_difference:difference,
            relative_to_local:relative,numerical_difference_within_two_percent:relative===null?null:relative<=.02};
    }
    const loads={};
    for(const [k,a0,b0,units] of [
        ['opening_0_N',a.observed.finger_N[0],b.finger_N[0],'N'],
        ['opening_1_N',a.observed.finger_N[1],b.finger_N[1],'N'],
        ['upper_Nm',a.observed.upper_drive_torque_Nm,b.upper_drive_torque_Nm,'N m'],
        ['lower_Nm',a.observed.lower_drive_torque_Nm,b.lower_drive_torque_Nm,'N m'],
        ['total_Nm',a.observed.drive_torque_Nm,b.drive_torque_Nm,'N m']])loads[k]=item(k,a0,b0,units);
    const strain={};
    for(const name of ['middle','exterior','interior'])strain[name]=item(name+'_abs',maximum(a.source_quadrature_peaks,name),
        maximum(b.quadrature_strain_extrema,name),'strain fraction');
    const adjacent=refined.common_source_4185_to_4197;
    require(adjacent.middle_max_abs_strain.expanded===strain.middle.local &&
        adjacent.exterior_max_abs_strain.expanded===strain.exterior.local &&
        adjacent.interior_max_abs_strain.expanded===strain.interior.local,'Different adjacent displacement comparison');
    return {h_mm:.6,waist:'fixed',lower_pole:'free_yaw',outgoing_degree:80,
        chronological:{index:16,x:a.x,d:a.d,endpoint:a.endpoint,source_predecessor:a.source_predecessor,
            operator:a.operator,material_gradient:a.material_gradient,source_step_sha256:a.source_step_sha256,
            coordinates:base.coordinates,projected_inf:a.projected_inf,source:plan.inputs.path},
        local:{x:refined.physical_x,d:refined.travel,endpoint_sha256:refined.endpoint,operator:refined.physical_owner,
            coordinates:4203,allowed:4197,source_rule:b.source_rule,projected_inf:b.projected_inf,
            independent_source_rule:refined.source_G3_4096.actual.source_rule,source:plan.inputs.refined},
        same_control_responses:{loads,source_quadrature_strains:strain},
        common_G5_4096_adjacent_4185_to_4197:{source:plan.inputs.refined,items:adjacent},
        source_inputs:plan.inputs,new_equilibria:0,new_source_integrations:0,new_control_points:0,
        scope:'The chronological field uses G5 with 512 angles. The independently corrected local field uses G5 with 4096 angles and a larger displacement space. Each strain is the envelope at that field’s own force quadrature. The separately recorded 4185-to-4197 comparison uses the common 4096-angle rule.'};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
    const input=JSON.parse(readFileSync(process.argv[2] || 'parameters/contact_H060_fixed_free_out80_chronological_and_local_source_responses_4f20805d.json','utf8'));
    process.stdout.write(encode(receive(input)));
}
