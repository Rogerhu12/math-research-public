import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function build(plan, inputs) {
  const prior = inputs.prior, cases = JSON.parse(JSON.stringify(prior.cases));
  const keyOf = c => [c.thickness_mm,c.waist,c.lower_pole].join('/');
  const byKey = new Map(cases.map(c=>[keyOf(c),c]));
  const channels = ['plus_open_N','minus_open_N','upper_torque_Nm','lower_torque_Nm','total_torque_Nm'];
  const originalColumns = ['index','theta_deg','endpoint_sha256','opening_0_N','opening_1_N','upper_Nm','lower_Nm','total_Nm',
    'amplitude_ratio','membrane_J','bending_J','total_potential_J','middle_abs','exterior_abs','interior_abs'];
  const check = (ok,message) => {if (!ok) throw Error(message);};
  check(prior.accepted_case_control_pairs===plan.previous_total && byKey.size===16 && cases.reduce((n,c)=>n+c.accepted_controls,0)===plan.previous_total,
    'Different parent control inventory');
  const manifest=inputs.manifest, extensions=[];
  check(manifest.run_id===String(plan.reader_archive.run_id) && manifest.source_sha===plan.reader_archive.source_commit &&
    manifest.source_recovery==='success' && manifest.solver_step==='success' && manifest.script_sha256===plan.script_sha256,
    'Different readback or original input');
  for (const item of plan.histories) {
    const d=inputs[item.key], c=byKey.get(item.case), source=plan.sources[item.key], member=manifest.outputs[item.member];
    check(member?.bytes===source.bytes && member.sha256===source.sha256 && d.new_equilibria===0 && d.new_source_integrations===0 &&
      d.previously_published_controls===c.accepted_controls && d.old_published_last.index===c.accepted_controls-1 &&
      d.old_published_last.endpoint===c.current_endpoint && d.accepted_count===c.accepted_controls+d.added_controls.length &&
      d.new_accepted_count===d.added_controls.length && d.first_return_reached===(d.accepted_count===145) &&
      JSON.stringify(d.added_columns)===JSON.stringify(originalColumns),'Different signed path '+item.key);
    const ix=inputs.end_index, ixSource=plan.sources.end_index, ixMember=manifest.outputs['accepted_controls_and_first_return.json'];
    check(ixMember?.bytes===ixSource.bytes && ixMember.sha256===ixSource.sha256 &&
      ix.accepted===d.accepted_count && ix.previously_published===d.previously_published_controls &&
      ix.first_return===d.first_return_reached && ix.endpoint===d.last_accepted.endpoint &&
      ix.index===d.last_accepted.index && ix.theta_deg===d.last_accepted.theta_deg &&
      ix.chronological_pointer.sha256===d.original_pointer.sha256 && ix.chronological_pointer.bytes===d.original_pointer.bytes && d.last_accepted.comparison_to_first_coefficients.identical,
      'Different original terminal field or returned control');
    let partStop=0;
    for(const part of d.checked_original_parts) {
      check(part.first===partStop && part.stop>part.first && /^[a-f0-9]{64}$/.test(part.sha256) && part.bytes>0,
        'Different accepted original part '+item.key);
      partStop=part.stop;
    }
    check(partStop===d.accepted_count,'Incomplete original chronology');
    let count=c.accepted_controls, last=c.current_endpoint;
    for (const row of d.added_controls) {
      const [index,angle,digest]=row, values=row.slice(3,8);
      check(index===count && Math.abs(angle-Math.min(index,144-index)*5)<1e-8 && /^[a-f0-9]{64}$/.test(digest) &&
        row.length===originalColumns.length && values.every(Number.isFinite) && Math.abs(values[2]+values[3]-values[4])<1e-12,
        'Different measured angle, endpoint or loads');
      last='path_objects/'+digest+'.npz';
      for(const [k,name] of channels.entries()){
        const bound=c.absolute_load_bounds[name], v=values[k], abs=Math.abs(v);
        if(abs>bound.absolute_load)c.absolute_load_bounds[name]={absolute_load:abs,signed_first_value:v,first_index:index,
          first_angle_deg:angle,first_endpoint:last,sampled_ties:1};
        else if(abs===bound.absolute_load)bound.sampled_ties++;
      }
      count++;
    }
    check(d.last_accepted.index===count-1 && d.last_accepted.endpoint===last &&
      (d.added_controls.length===0 || d.last_accepted.source_predecessor===(d.added_controls.length===1 ?
        c.current_endpoint:'path_objects/'+d.added_controls.at(-2)[2]+'.npz')),'Different final accepted endpoint');
    const originalLabels=['finger1_N','finger2_N','upper_Nm','lower_Nm','total_Nm'];
    for (const [k,name] of channels.entries()) {
      const actual=d.interval_extrema[originalLabels[k]], bound=c.absolute_load_bounds[name];
      check(actual.index===bound.first_index && actual.endpoint===bound.first_endpoint &&
        actual.signed===bound.signed_first_value && Math.abs(actual.signed)===bound.absolute_load,
        'Different original whole-prefix maximum '+item.key+'/'+name);
    }
    extensions.push({case:item.case,previous_controls:c.accepted_controls,additional_controls:count-c.accepted_controls,
      current_controls:count,previous_terminal:c.current_endpoint,current_terminal:last,source:source.path,
      archive_id:d.physical_archive.archive_id,archive_sha256:d.physical_archive.archive_sha256});
    c.accepted_controls=count; c.current_endpoint=last;
    c.through_outgoing_deg=Math.min(count-1,72)*5;
    if(count>73){ c.last_leg='return'; c.last_control_deg=d.last_accepted.theta_deg; }
  }
  const total=cases.reduce((n,c)=>n+c.accepted_controls,0), maxima={};
  check(total===plan.measured_total,'Different total number of controls');
  for(const name of channels){
    const absolute_load=Math.max(...cases.map(c=>c.absolute_load_bounds[name].absolute_load));
    maxima[name]={absolute_load,attained_on:cases.filter(c=>c.absolute_load_bounds[name].absolute_load===absolute_load)
      .map(c=>({case:keyOf(c),...c.absolute_load_bounds[name]}))};
  }
  return {schema:plan.schema,scope:prior.scope,previous_receipt:plan.sources.prior.path,previous_accepted_case_control_pairs:plan.previous_total,
    accepted_case_control_pairs:total,complete_first_return_paths:cases.filter(c=>c.accepted_controls===145).length,
    units:prior.units,extensions,observed_maxima_across_cases:maxima,cases};
}

const [base='.'] = process.argv.slice(2);
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/sixteen_grip_load_bounds_with_actual_509_controls_4f20805d.json'),'utf8'));
const data={};
for(const [key,src] of Object.entries(plan.sources)){
  const body=fs.readFileSync(path.join(base,src.path));
  if(body.length!==src.bytes || createHash('sha256').update(body).digest('hex')!==src.sha256) throw Error('Changed original source '+src.path);
  data[key]=JSON.parse(body);
}
process.stdout.write(JSON.stringify(build(plan,data),null,2)+'\n');
