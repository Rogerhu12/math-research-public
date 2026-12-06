import {readFileSync,existsSync,writeFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';

function check(x,message){if(!x) throw new Error(message);}
const metrics=['total_J','membrane_J','bending_J','C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm',
               'quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];

function comparison(record,a,b) {
    const d=Math.abs(a-b),ratio=b===0?null:d/Math.abs(b);
    check(record.first===a&&record.second===b&&record.abs_difference===d&&
          record.relative_to_second===ratio&&record.passes_2pct===(ratio===null?d===0:ratio<=.02),'Changed measured comparison');
    return {original:a,comparison:b,absolute_difference:d,relative_to_comparison:ratio,passes_2pct:record.passes_2pct};
}

export function receive(p,src){
    const {manifest,identity,projections,material,summary,previous}=src;
    const arch=p.archive,old=previous.D150,family=identity.single_natural_reference;
    check(Number(manifest.run_id)===arch.run_id&&manifest.source_sha===arch.source_commit&&
          manifest.solver_step==='success'&&manifest.job.name===arch.archive_name.split('-1-')[1]&&
          summary.contract===identity.contract&&summary.contract===projections.contract&&
          identity.h_mm===old.h_mm&&old.h_mm===.6&&family.scale===.8268001397202&&
          summary.complete_natural_action_relative<=2e-8&&summary.natural_chart.fixed_C_S.rank===36&&
          projections.fixed_directions===summary.fixed_directions&&summary.fixed_directions===3037,
          'Changed physical model or material space');
    for(const key of ['identity','projections','material','summary']){
        const spec=p.sources[key],member=spec.path.split('/output/')[1];
        check(manifest.outputs[member].sha256===spec.sha256&&manifest.outputs[member].bytes===spec.bytes,'Changed measured source publication');
    }
    check(material.original_G3_numerical_layout||(material.original_complete_G3_natural_action_gate&&
          Object.values(material.complete_G3_reference_action_residuals).some(x=>x.length===3&&
              x.every(v=>Number.isFinite(v)&&v<=2e-8))),'Different natural reference witnesses');
    const degrees={},counts={between_rules:0,adjacent_G5:0};
    for(const degree of ['0','90']){
        const x=summary.responses[degree],prior=old.by_degree[degree];
        check(x.full_3037_source_stationarity&&x.measured_fixed_directions===3037&&x.physical_coefficients===3045&&
              x.original_field_reused&&x.correction_iterations===0&&x.actual_field.iteration===0&&
              projections.original_fields[degree]===prior.field.x_sha256,'Different parent or fixed section');
        const rules={},spatial={};
        for(const [tag,blocks] of [['G3',328],['G5',556]]){
            const at=x.measured_sources[tag],pr=prior.source[tag],sweep=projections.source_blocks[tag];
            check(pr.x_sha256===prior.field.x_sha256&&at.archive.field_sha256===pr.x_sha256&&
                  at.archive.joined_gradient_sha256===pr.force_sha256&&sweep.block_count===blocks&&
                  sweep.sha256===manifest.outputs[sweep.member].sha256&&at.current_force_provenance.shared_sweep.sha256===sweep.sha256&&
                  at.qualified&&at.stationarity_pass&&at.constraint_pose_pass&&at.projected_inf<=at.stationarity_gate,
                  'Different angle, field, numerical force or current source');
            const v={},w={};
            for(const k of metrics){
                check(at[k]===projections.by_angle[degree][tag][k],'Different projected endpoint source');
                v[k]=at[k];w[k]=comparison(x.held_and_midpoint_comparison[tag][k],pr.values[k],at[k]);
            }
            rules[tag]={blocks,old_gradient:pr.force_sha256,midpoint_source:sweep.sha256,
                        projected_inf:at.projected_inf,gate:at.stationarity_gate,values:v,peak:at.current_force_provenance.achieved_sources};
            spatial[tag]=w;
        }
        const integration={};
        for(const k of metrics){
            integration[k]=comparison(x.between_two_integrations[k],rules.G3.values[k],rules.G5.values[k]);
            counts.between_rules+=Number(integration[k].passes_2pct);
            counts.adjacent_G5+=Number(spatial.G5[k].passes_2pct);
        }
        degrees[degree]={target_C_mm:x.target_C_mm,previous_3009:prior.field,current_3045:x.actual_field,
            fixed_directions:x.measured_fixed_directions,actual_corrections:x.correction_iterations,
            rules,between_rules:integration,adjacent_material:spatial,previous_material_comparison:prior.displacement_comparison};
    }
    const member='shared_sources/G3.npz',chart='D150_material_midpoints/native_chart.npz';
    return {archive:arch,sources:p.sources,diameter_mm:150,h_mm:.6,scale:family.scale,
        material_dimensions:[3009,3045],fixed_C_S_dimensions:[3001,3037],counts:{...counts,comparisons_per_axis:24},
        natural_reference:{prior_3009_H0:family.old_matrix_sha256,source_G3:manifest.outputs[member],
                           chart:manifest.outputs[chart],complete_3045_action_relative:summary.complete_natural_action_relative},
        degree:degrees,scope:'Two original fixed half-amplitude controls in the D150 material frame at 0.6 mm.',
        new_physical_evaluations:0};
}

if(process.argv[1]&&import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
    const [plan,out,base='.']=process.argv.slice(2);
    const p=JSON.parse(readFileSync(plan)),data={};
    for(const [k,s] of Object.entries(p.sources)){
        const fn=resolve(base,s.path);
        let raw=existsSync(fn)?readFileSync(fn):null;
        if(!raw||raw.length!==s.bytes||createHash('sha256').update(raw).digest('hex')!==s.sha256){
            raw=execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000});
        }
        check(raw.length===s.bytes&&createHash('sha256').update(raw).digest('hex')===s.sha256,'Different measured source '+k);
        data[k]=JSON.parse(raw);
    }
    writeFileSync(out,JSON.stringify(receive(p,data),null,2)+'\n');
}
