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
    if(existsSync(ref.path))return readFileSync(ref.path);
    return execFileSync('git',['show',ref.publication+':./'+ref.path],{maxBuffer:100000});
}


export function receive(p,read=readOriginal) {
    const docs=Object.fromEntries(Object.entries(p.inputs).map(([k,v])=>[k,checked(v,read)]));
    const {manifest,segment,coarse}=docs;
    const root=coarse.accepted[14],rows=segment.measured;
    require(manifest.job.name===p.case && manifest.source_sha===p.reader_source &&
        manifest.outputs['fine/angle_step_segment.json'].sha256===p.inputs.segment.sha256 &&
        segment.status==='eight real half steps completed' && rows.length===8 &&
        segment.degrees.join(',')==='72.5,75,77.5,80,82.5,85,87.5,90' &&
        [14,70].every((k,i)=>[root.index,root.theta_deg][i]===k),'Different actual fine-step interval');
    require(segment.accepted_root.endpoint===root.endpoint && segment.accepted_root.x===root.x &&
        segment.accepted_root.d===root.d,'Different original 70-degree field');
    let parent=root.endpoint;
    const shared=[],fine=[];
    for(const [j,row] of rows.entries()) {
        const d=docs['i'+row.index],angle=72.5+2.5*j;
        require(row.index===15+j && row.degree===angle && row.parent===parent &&
            row.selected==='source_predecessor' && row.projected_inf<=2e-5 &&
            d.actual_parent===parent && d.fine_field===row.endpoint &&
            d.source.x_sha256===row.x && d.source.d_sha256===row.d &&
            d.source.source_rule==='g5t512' && /^[0-9a-f]{64}$/.test(row.material_gradient) &&
            manifest.outputs['fine/'+row.comparison_member].sha256===p.inputs['i'+row.index].sha256,
            'Different actual chronological fine control');
        parent=row.endpoint;
        fine.push({index:row.index,theta_deg:angle,parent:row.parent,endpoint:row.endpoint,x:row.x,d:row.d,
            signed_G5:row.material_gradient,material_member_sha256:row.material_gradient_npz,
            true_residual:row.projected_inf,amplitude_ratio:row.amplitude_ratio,each_open_N:row.finger_N,
            upper_Nm:row.upper_Nm,lower_Nm:row.lower_Nm,total_Nm:row.total_Nm});
        if(Number.isInteger(angle/5)) {
            const prior=coarse.accepted[angle/5];
            require(d.coarse_field===prior.endpoint && d.quantities.amplitude_ratio.fine===row.amplitude_ratio &&
                    d.quantities.amplitude_ratio.coarse===prior.amplitude_ratio,'Different adjacent coarse control');
            shared.push({theta_deg:angle,coarse_endpoint:prior.endpoint,fine_endpoint:row.endpoint,
                relative_and_absolute_errors:d.quantities});
        }
    }
    require(shared.length===4 && fine.some(row=>row.endpoint===segment.largest_actual_drop.endpoint &&
        row.theta_deg===segment.largest_actual_drop.degree),'Different event field');
    return {source:p.inputs.segment,coarse_source:p.inputs.coarse,physical_model:coarse.physical_model,
      source_archive:segment.archive,origin:{index:14,theta_deg:70,endpoint:root.endpoint},
      fine_segment:fine,same_angle_comparisons:shared,extrema:segment.observed_extrema,
      largest_observed_amplitude_drop:segment.largest_actual_drop,new_equilibria:0,new_source_integrations:0,new_five_degree_history_nodes:0};
}

if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
    const input=JSON.parse(readFileSync(process.argv[2] || 'parameters/contact_H080_soft_sync_measured_half_steps_on_70_to_90_4f20805d.json','utf8'));
    process.stdout.write(encode(receive(input)));
}
