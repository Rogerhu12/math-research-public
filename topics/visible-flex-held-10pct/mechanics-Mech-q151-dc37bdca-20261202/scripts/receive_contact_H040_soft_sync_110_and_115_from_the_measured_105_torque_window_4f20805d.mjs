import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
const base=path.dirname(path.dirname(fileURLToPath(import.meta.url)));
function receive(p,compact,pack,counts) {
    const need=(ok,why)=>{if(!ok)throw Error(why)};
    const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
    const c=counts.H040_soft_sync, old=compact.old_published_last, last=compact.last_accepted;
    need(c.accepted===24&&c.previously_published===22&&compact.previously_published_controls===22&&compact.accepted_count===24&&
        compact.new_accepted_count===2&&compact.first_return_reached===false&&c.endpoint===last.endpoint&&
        compact.physical_archive.archive_id===p.physical_archive_id&&same(compact.physical_archive,pack.original_archive)&&
        c.chronological_pointer.sha256===compact.original_pointer.sha256&&c.incoming_registration.checked_endpoint===old.endpoint&&
        pack.new_source_integrations===0&&compact.new_source_integrations===0,'Different chronological source');
    const rows=pack.received, start=pack.prior_bound;
    need(start.thickness_mm===.4&&start.waist==='compliant'&&start.lower_pole==='synchronous'&&
         start.accepted_controls===22&&start.current_endpoint===old.endpoint&&old.index===21&&rows.length===3&&
         same(compact.added_controls.map(v=>v[0]),[22,23]),'Different incoming grip or angle history');
    const added=compact.added_controls.map(a=>Object.fromEntries(a.map((v,i)=>[compact.added_columns[i],v])));
    const result=rows.map((r,j)=>{
        const o=r.observation, idx=21+j, next=j===0?null:added[j-1];
        need(r.index===idx&&Math.abs(r.theta_deg-5*idx)<1e-10&&r.selected_seed==='source_predecessor'&&
             r.signed_node.selected===r.selected_seed&&r.signed_node.summary===r.step.sha256+'.json'&&
             r.step.member==='source_step_'+String(idx).padStart(3,'0')+'.json'&&o.source_rule==='g5t512'&&
             o.proper_pose&&o.constraint_residual<1e-7&&o.projected_inf<=2e-5,'Different stationary source');
        if(next)need(next.index===idx&&next.theta_deg===r.theta_deg&&
            same([next.opening_0_N,next.opening_1_N],o.finger_N)&&
            same([next.upper_Nm,next.lower_Nm,next.total_Nm],[o.upper_drive_torque_Nm,o.lower_drive_torque_Nm,o.drive_torque_Nm])&&
            same([next.membrane_J,next.bending_J,next.total_potential_J,next.amplitude_ratio],
                 [o.membrane_J,o.bending_J,o.total_potential_J,o.amplitude_ratio]),'Different measured forces or energies');
        else need(o.x_sha256===old.x&&o.d_sha256===old.d,'Different 105-degree material field');
        return {index:idx,theta_deg:r.theta_deg,endpoint:next?'path_objects/'+next.endpoint_sha256+'.npz':old.endpoint,
            x:o.x_sha256,d:o.d_sha256,operator:o.operator_identity,source_step:r.step,source_rule:o.source_rule,
            projected_inf:o.projected_inf,proper_pose:o.proper_pose,opening_N:o.finger_N,travel_mm:o.finger_travel_mm,
            upper_Nm:o.upper_drive_torque_Nm,lower_Nm:o.lower_drive_torque_Nm,total_Nm:o.drive_torque_Nm,
            amplitude_ratio:o.amplitude_ratio,membrane_J:o.membrane_J,bending_J:o.bending_J,total_potential_J:o.total_potential_J,
            source_quadrature_peaks:o.quadrature_strain_extrema};
    });
    need(last.endpoint===result[2].endpoint&&last.source_predecessor===result[1].endpoint&&last.x===result[2].x&&last.d===result[2].d
        &&last.source_step_sha256===result[2].source_step.sha256&&same(last.observed.finger_N,result[2].opening_N),
        'Different two new chronological nodes');
    return {case:{thickness_mm:.4,waist:'compliant',lower_pole:'synchronous',physical_shell:639,allowed_shell:632,spring_coordinates:2},
        numerical_archive:compact.physical_archive,source_members:p.members,previous_count:22,accepted_count:24,added_indices:[22,23],
        original_pointer:compact.original_pointer,old_endpoint:old.endpoint,measured_105_110_115:result,last_accepted:last,
        five_load_extrema:Object.fromEntries(['finger1_N','finger2_N','upper_Nm','lower_Nm','total_Nm'].map(k=>[k,compact.interval_extrema[k]])),
        change_in_abs_total_torque_from_positive_65_to_115:Math.abs(result[2].total_Nm)-Math.abs(compact.interval_extrema.total_Nm.signed),
        new_source_integrations:0,new_equilibria:0};
}
const p=JSON.parse(fs.readFileSync(path.join(base,'parameters/contact_H040_soft_sync_110_and_115_from_the_measured_105_torque_window_4f20805d.json'),'utf8'));
const originals=p.members.map(r=>{const b=fs.readFileSync(path.join(base,r.path));if(b.length!==r.bytes||createHash('sha256').update(b).digest('hex')!==r.sha256)throw Error('Different original '+r.path);return JSON.parse(b)});
const result=receive(p,...originals);
fs.writeFileSync(path.join(base,'results/source_receipts/contact_H040_soft_sync_110_and_115_from_the_measured_105_torque_window_4f20805d.json'),JSON.stringify(result)+'\n');
