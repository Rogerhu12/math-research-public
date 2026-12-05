import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {existsSync, readFileSync, writeFileSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {fileURLToPath} from 'node:url';

function receive(plan,data) {
  const {report,manifest,registration,physical_plan,original_G3_manifest}=data;
  const check=(ok,reason)=>{if(!ok) throw Error(reason);};
  const same=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const keys=['total_J','membrane_J','bending_J','C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm',
              'quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  const name=plan.sources.report.path.split('/output/')[1];
  check(Number(manifest.run_id)===plan.run_id && manifest.solver_step==='success' &&
    manifest.outputs[name].sha256===plan.sources.report.sha256 && manifest.outputs[name].bytes===plan.sources.report.bytes &&
    manifest.job.args.includes(plan.sources.registration.sha256) && registration.physical_plan[1]===plan.sources.physical_plan.sha256 &&
    physical_plan.h_mm===.1 && report.physical_dimension===3009 && report.fixed_amplitude_directions===3001 &&
    report.all_five_stationary && !report.deformed_stability_spectrum && report.additional_source_integrations===0 &&
    same(report.archive,registration.archive) && same(report.physical_plan,registration.physical_plan) &&
    report.joint_contract===registration.joint_contract && Object.keys(report.pending).length===0 && Object.keys(report.pending_reasons).length===0,
    'Different source archives, wall, or completed fields');
  const degrees=[0,30,45,60,90],rows=[],exceptions=[];
  let source_pass=0,space_pass=0;
  function compared(values,first,second) {
    const absolute=Math.abs(second-first);
    const relative=second===0?null:absolute/Math.abs(second);
    const pass=relative===null?absolute===0:relative<=.02;
    check(Number.isFinite(first)&&Number.isFinite(second)&&values.first===first&&values.second===second&&
      values.abs_difference===absolute&&values.relative_to_second===relative&&values.zero_denominator===(second===0)&&
      values.passes_2pct===pass,'Different two-source or spatial response comparison');
    return {first,second,absolute,relative_to_second:relative,passes_2pct:pass};
  }
  for(const angle of degrees){
    const f=report.fields[angle],old=registration.starting_members[angle],x=f.field.x_sha256;
    check(same(f.field,old.field)&&f.target.degree===angle&&f.target.target_mm===4.488711102974449&&
      same(f.parent,old.initial)&&old.witness.x_sha256===x&&f.source_stationarity&&
      f.G5_started_at_registered_cursor===true&&report.old_G5_cursors[angle]===old.G5_completed&&
      f.G5_recovered_blocks===old.G5_completed && f.source.G5.archive.previous_blocks===old.G5_completed&&original_G3_manifest.outputs[f.field.member].sha256===f.field.npz_sha256&&
      original_G3_manifest.outputs[old.G3_checkpoint].sha256===old.G3_checkpoint_sha256&&
      original_G3_manifest.outputs[old.G5_checkpoint].sha256===old.G5_partial_sha256,'Different original field or saved force');
    const source={};
    for(const [tag,blocks] of [['G3',328],['G5',556]]){
      const g=f.source[tag],a=g.archive;
      check(a.blocks===blocks && a.field_sha256===x && g.allowed &&
            Math.max(...Object.values(g.projections))<=2e-5 &&
            (tag!=='G3'||(old.G3_checkpoint_sha256===a.sha256&&old.G3_gradient_sha256===a.joined_gradient_sha256)),
            'Different material rule, original coordinates or projected force');
      source[tag]={blocks,force_sha256:a.joined_gradient_sha256,rule_sha256:a.source_sha256,projections:g.projections};
    }
    const responses={};
    for(const key of keys){
      const G3=f.response_by_rule.G3[key],G5=f.response_by_rule.G5[key],first=f.material_comparison[key].first;
      const rules=compared(f.source_comparison[key],G3,G5),space=compared(f.material_comparison[key],first,G5);
      source_pass+=Number(rules.passes_2pct);space_pass+=Number(space.passes_2pct);
      responses[key]={G3,G5,retained_G5:first,source_relative:rules.relative_to_second,
        spatial_absolute:space.absolute,spatial_relative:space.relative_to_second,spatial_pass:space.passes_2pct};
      if(!space.passes_2pct) exceptions.push({angle,quantity:key,absolute:space.absolute,relative:space.relative_to_second});
    }
    rows.push({angle,amplitude_mm:f.target.target_mm,iteration:f.field.iteration,field:x,retained_parent:old.initial.field.x_sha256,
               G5_recovered_from:old.G5_completed,source,responses});
  }
  return {h_mm:.1,dimensions:[2985,3009],fixed_directions:3001,accepted_fields:rows.length,comparisons:keys.length*rows.length,
    source_passing:source_pass,space_passing:space_pass,source_archive:report.archive,read_archive:plan.archive,publication:plan.publication,
    source_files:plan.sources,rows,spatial_exceptions:exceptions,
    scope:'Five fixed half-amplitude controls. Target S and the near-zero torques are reported with absolute differences. Each angle has its own corrected displacement. Deformed stability was not evaluated.'};
}
const base=dirname(dirname(fileURLToPath(import.meta.url)));
const plan=JSON.parse(readFileSync(join(base,'parameters/H010_five_fixed_half_fields_joint_source_and_spatial_responses_4f20805d.json'),'utf8'));
const data=Object.fromEntries(Object.entries(plan.sources).map(([key,s])=>{
  const path=join(base,s.path);
  const bytes=existsSync(path)?readFileSync(path):execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000});
  if(bytes.length!==s.bytes||createHash('sha256').update(bytes).digest('hex')!==s.sha256) throw Error(s.path);
  return [key,JSON.parse(bytes)];
}));
writeFileSync(join(base,'results/source_receipts/H010_five_fixed_half_fields_joint_source_and_spatial_responses_4f20805d.json'),JSON.stringify(receive(plan,data),null,2)+'\n');
