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
  const evidence = inputs.formal, extensions = [];
  check(evidence.new_equilibria === 0 && evidence.new_source_integrations === 0 &&
    evidence.previous_accepted_controls === plan.previous_total && evidence.combined_accepted_controls === plan.measured_total &&
    evidence[plan.added_count_field] === plan.measured_total-plan.previous_total && evidence.cases.length === plan.histories.length, 'Different source receipt');
  for (const item of plan.histories) {
    const d = inputs[item.key], c = byKey.get(item.case), source = plan.sources[item.key];
    const bounded = evidence.cases.find(x => keyOf(x) === item.case);
    check(bounded && bounded.compact_source.sha256 === source.sha256 && bounded.compact_source.bytes === source.bytes &&
      bounded.compact_source.path === source.path && bounded.compact_source.publication === source.ref &&
      JSON.stringify(bounded.added_controls) === JSON.stringify(d.added_controls) && bounded.added === d.added_controls.length &&
      bounded.previous_count === c.accepted_controls && bounded.previous_endpoint === c.current_endpoint &&
      bounded.current_endpoint === d.last_accepted.endpoint && bounded.accepted_count === d.accepted_count &&
      bounded.first_return_reached === d.first_return_reached && d.new_equilibria === 0 && d.new_source_integrations === 0 &&
      d.previously_published_controls === c.accepted_controls && d.old_published_last.index === c.accepted_controls-1 &&
      d.old_published_last.endpoint === c.current_endpoint && d.accepted_count === c.accepted_controls+d.added_controls.length &&
      d.new_accepted_count === d.added_controls.length && d.first_return_reached === (d.accepted_count === 145) &&
      JSON.stringify(d.added_columns) === JSON.stringify(originalColumns),'Different signed path '+item.key);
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


function replay(plan, read, until) {
  let previous;
  for (const stage of plan.stages) {
    const inputs = {};
    for (const [key, source] of Object.entries(stage.sources)) {
      const raw = key === 'prior' && previous !== undefined ? previous : read(source.path);
      const body = Buffer.isBuffer(raw) ? raw : Buffer.from(raw, 'utf8');
      if (body.length !== source.bytes || createHash('sha256').update(body).digest('hex') !== source.sha256) {
        throw Error('Changed measured source ' + source.path);
      }
      inputs[key] = JSON.parse(body);
    }
    const result = build(stage, inputs);
    previous = JSON.stringify(result) + '\n';
    if (result.accepted_case_control_pairs === until) return previous;
  }
  throw Error('Unknown registered control count: ' + until);
}

const [base = '.', wanted = '590'] = process.argv.slice(2);
const plan = JSON.parse(fs.readFileSync(path.join(base, 'parameters/sixteen_grip_load_bounds_with_actual_590_controls_4f20805d.json'), 'utf8'));
process.stdout.write(replay(plan, name => fs.readFileSync(path.join(base, name)), Number(wanted)));
