import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function receive(p,d) {
  function check(ok,msg) { if (!ok) throw Error(msg); }
  function comparison(first, second) {
    check(Number.isFinite(first) && Number.isFinite(second),'Missing measured quantity');
    const absolute = Math.abs(first-second), relative = second === 0 ? null : absolute/Math.abs(second);
    return {first,second,absolute,relative_to_second:relative,passes_2pct:relative === null ? null : relative <= .02};
  }
  const pair = d.pair, old = d.previous.a90_M11, data = pair.accepted_pair, mf = d.manifest;
  const reader = p.artifacts.reader, rules = ['G3','G5'], roles = ['minimum','saddle'];
  const energy = ['energy_J','membrane_J','bending_J'];
  const quantities = [...energy,'mid_abs','exterior_abs','interior_abs','C_mm','k_N_per_mm'];
  const reference = old.reference;
  check(Number(mf.run_id) === reader.run_id && mf.source_sha === reader.source_commit &&
    mf.solver_step === 'success' && mf.source_recovery === 'success' &&
    old.degree === 90 && old.physical_coefficients === 4524 && old.fixed_C_S_dimensions === 4516 &&
    pair.angle_deg === old.degree && pair.h_mm === old.h_mm && old.h_mm === .00218 &&
    pair.physical === 5304 && pair.fixed_C_S === 5296 && Object.keys(pair.errors).length === 0 &&
    reference.whole_family_peak_deg === 90, 'Different problem or source owner');
  for (const item of Object.values(p.sources)) {
    if (item.member) {
      const recorded=mf.outputs[item.member];
      check(recorded?.bytes === item.bytes && recorded.sha256 === item.sha256, 'Different member '+item.member);
    }
  }
  function num(source,key) {return ['C_mm','k_N_per_mm'].includes(key) ? source[key] : source.source_observables[key];}
  const roots={}, sections={};
  for (const role of roles) {
    const info=d[role+'/role_source'], art=p.artifacts[role], archive=info.archive, roleEntry=pair.role_sources[role];
    const start=info.interior[0], branch=info.branches[role], root=branch.root, sign=role==='minimum' ? 1 : -1;
    check(Object.entries(art).every(([k,v])=>archive[k]===v) && info.physical===5304 &&
      info.fixed_C_S===5296 && info.h_mm===pair.h_mm && info.role === role &&
      info.original_M11_middle === old.common_middle_G5 && info.status==='measured_connected_root' &&
      roleEntry.sha256===p.sources[role+'/role_source'].sha256 && roleEntry.accepted_root &&
      roleEntry.accepted_sections===3 && branch.steps.length===3 && info.interior.length===1 &&
      start.force_sign===-1 && start.force_interval_N[1]<0 && start.parent===old.common_middle_G5 &&
      branch.common_middle===start.G5_state && start.G5_state===data.common_negative_M13_middle &&
      branch.status==='measured_connected_root','Different branch or common interior');
    const parents = new Set([old.common_middle_G5]), trace=[];
    const nodes = [['same_middle_M13',start.parent,start.G5_state,start.C_mm],...branch.steps.map((s,i)=>{
      check(s.accepted,'Unaccepted section');
      return [role+'-M13-'+String(i+1).padStart(2,'0'),s.parent,s.state,s.C_mm];
    })];
    for (const [name,parent,state,C] of nodes) {
      const key=role+'/'+name, raw=d[key], source=p.sources[key], registration=info.node_sources[name];
      check(parents.has(parent) && !parents.has(state) && source.member===registration.member &&
        source.sha256===registration.sha256 && source.bytes===registration.bytes,'Different source graph '+key);
      const values={};
      for (const rule of rules) {
        const prefix='points/'+name+'/'+rule+'/', stage=raw.latest_states[prefix+'progress.json'];
        const H=raw.source_cursors[prefix+'states/blocks/full_section/index.json'];
        const total=rule==='G3' ? 328 : 556;
        check(stage.status==='solved' && stage.C_mm===C && stage.h_mm===pair.h_mm && stage.order===Number(rule.slice(1)) &&
          H.total===total && H.completed===total && /^[0-9a-f]{64}$/.test(stage.checkpoint_sha256) &&
          /^[0-9a-f]{64}$/.test(H.sha256), 'Incomplete state or tangent '+key+'/'+rule);
        if(rule==='G3') check(stage.parent.state_sha256===parent,'Changed original continuation parent');
        else check(stage.parent.state_sha256===values.G3.state && stage.checkpoint_sha256===state &&
                   stage.x_sha256===values.G3.x,'Changed same-field source');
        values[rule]={state:stage.checkpoint_sha256,x:stage.x_sha256,index:H.sha256,blocks:total};
      }
      trace.push({node:name,parent,C_mm:C,by_rule:values});
      parents.add(state);
    }
    const end=trace[trace.length-1], endRole=role==='minimum' ? 'well' : 'saddle';
    check(root.parent===end.parent && root.G5_state===end.by_rule.G5.state && root.force_sign===0 &&
      root.force_interval_N[0]<=0 && root.force_interval_N[1]>=0 &&
      root.slope_interval_N_per_mm.every(k=>sign*k>0),'Wrong resolved radial sign or force interval');
    for(const rule of rules) {
      const v=root.by_rule[rule], paired=data.by_rule[rule][endRole], src=end.by_rule[rule];
      check(v.C_mm===end.C_mm && v.x_sha256===src.x && v.state_sha256===src.state && v.index===src.index &&
        paired.state_sha256===src.state && paired.x_sha256===src.x && paired.index===src.index &&
        v.fixed_section_positive && v.fixed_lambda_min>0 && v.section_g_inf<=2e-5 &&
        v.k_N_per_mm*sign>0 && quantities.every(k=>num(v,k)===num(paired,k)),'Different assessed root');
    }
    sections[role]=trace;
    roots[endRole]={C_mm:root.C_mm,by_rule:root.by_rule,force_interval_N:root.force_interval_N,
      slope_interval_N_per_mm:root.slope_interval_N_per_mm,sign_bracket_mm:root.sign_bracket_mm,
      local_accuracy:root.accuracy};
  }
  const by_rule={};
  for(const rule of rules) {
    const got=data.by_rule[rule], earlier=old.by_rule[rule], difference={}, endpoint_responses={};
    for (const k of energy) {
      difference[k]=num(roots.saddle.by_rule[rule],k)-num(roots.well.by_rule[rule],k);
      check(difference[k]===got.M13_saddle_minus_well[k], 'Changed energy difference');
    }
    for(const role of roles) {
      const key=role==='minimum'?'well':'saddle';
      endpoint_responses[key]={};
      for(const quantity of quantities) {
        const row=comparison(earlier[key][quantity],num(roots[key].by_rule[rule],quantity));
        const original=got.endpoint_responses[role][quantity];
        check(original.M11===row.first && original.M13===row.second && original.relative_to_M13===row.relative_to_second &&
          original.passes_2pct===row.passes_2pct, 'Different spatial comparison');
        endpoint_responses[key][quantity]=row;
      }
    }
    const barrier=comparison(earlier.delta_U_J,difference.energy_J);
    const denominator=reference.whole_family_J, ratio=difference.energy_J/denominator;
    const derivative=-2*difference.membrane_J/denominator;
    check(difference.energy_J>0 && got.whole_family_bending_J===denominator &&
      got.M11_barrier_J===barrier.first && got.relative_barrier_change_to_M13===barrier.relative_to_second &&
      got.barrier_passes_2pct===barrier.passes_2pct && got.R===ratio &&
      Math.abs(got.dR_dlnh-derivative)<1e-14 && Math.abs(difference.energy_J-difference.membrane_J-difference.bending_J)<1e-22,
      'Different family peak, barrier or envelope derivative');
    by_rule[rule]={saddle_minus_well:difference,whole_family_ratio:ratio,dR_dlnh:derivative,
      adjacent_M11_M13_barrier:barrier,adjacent_M11_M13_endpoints:endpoint_responses};
  }
  const source_rules={barrier:comparison(by_rule.G3.saddle_minus_well.energy_J,by_rule.G5.saddle_minus_well.energy_J)};
  for(const role of ['well','saddle']) {
    const ends=roots[role].by_rule;
    source_rules[role]=Object.fromEntries(quantities.map(k=>[k,comparison(num(ends.G3,k),num(ends.G5,k))]));
  }
  return {degree:90,h_mm:pair.h_mm,physical_coefficients:pair.physical,fixed_C_S_dimensions:pair.fixed_C_S,
    common_middle_G5:data.common_negative_M13_middle,section_graph:sections,roots,by_rule,
    source_rules,whole_family_reference:reference,producer_archives:p.artifacts,
    measured_critical_h_mm:pair.critical_h_mm,number_of_thicknesses_in_this_pair:1,new_physical_evaluations:0};
}

const base = process.argv[2] || '.';
const plan = JSON.parse(fs.readFileSync(path.join(base,'parameters/a90_M13_connected_well_saddle_barrier_and_adjacent_M11_response_4f20805d.json'),'utf8'));
const data = Object.fromEntries(Object.entries(plan.sources).map(([key, source]) => {
  const bytes = fs.readFileSync(path.join(base,source.path));
  if (bytes.length !== source.bytes || createHash('sha256').update(bytes).digest('hex') !== source.sha256)
    throw Error('Changed original source '+source.path);
  return [key,JSON.parse(bytes)];
}));
process.stdout.write(JSON.stringify(receive(plan,data),null,2)+'\n');
