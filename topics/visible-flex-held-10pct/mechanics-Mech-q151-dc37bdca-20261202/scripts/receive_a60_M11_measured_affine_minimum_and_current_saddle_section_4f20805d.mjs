import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const sha = x => crypto.createHash('sha256').update(x).digest('hex');
const require = (ok, message) => { if (!ok) throw new Error(message); };
const signs = {minimum:1,saddle:-1};
const count = {G3:328,G5:556};

function coverage(node, byRule, entry) {
  for (const tag of Object.keys(count)) {
    const end = byRule[tag];
    const base = 'points/' + node + '/' + tag + '/';
    const source = entry.source_cursors[base + 'states/blocks/full_section/index.json'];
    const field = entry.latest_states?.[base + 'progress.json'];
    require(source.completed === count[tag] && source.total === count[tag] &&
      source.sha256 === end.index && end.state === base + 'states/' + end.state_sha256 + '.npz' &&
      end.state_sha256.length === 64 && end.x_sha256.length === 64,
      'Unmatched measured affine section ' + node + '/' + tag);
    if (field?.checkpoint_sha256 === end.state_sha256) {
      require(field.x_sha256 === end.x_sha256 && field.C_mm === end.C_mm && field.status === 'solved',
        'Different current pointer for the same measured state');
    }
  }
}

function rootsOf(trace, records) {
  const roots = {};
  for (const [role, branch] of Object.entries(trace.branches || {})) {
    require(Object.hasOwn(signs,role), 'Unknown affine branch');
    const interior = trace.interior.at(-1);
    require(interior.force_sign === -1 && interior.G5_state === branch.common_middle,'Different common negative section');
    const states = new Set([branch.common_middle]);
    for (const step of branch.steps) {
      if (!step.accepted) continue;
      require(states.has(step.parent), 'Accepted section has no measured predecessor');
      states.add(step.state);
    }
    const root = branch.root;
    if (!root) continue;
    require(states.has(root.G5_state) && states.has(root.parent) &&
      branch.status === 'measured_connected_root', 'Root lacks its source branch');
    for (const tag of Object.keys(count)) {
      const end = root.by_rule[tag];
      require(end.fixed_section_positive && signs[role]*end.k_N_per_mm > 0, 'Changed original radial classification');
    }
    const node = root.by_rule.G5.state.split('/')[1];
    coverage(node,root.by_rule,records[node]);
    roots[role] = root;
  }
  return roots;
}

function compare(x, before) {
  const absolute = Math.abs(x-before);
  const relative = x === 0 ? null : absolute / Math.abs(x);
  return {M9:before,M11:x,absolute,relative_to_M11:relative,pass_2pct:relative===null?absolute===0:relative<=.02};
}

function pairOf(trace, roots, prior) {
  if (!trace.accepted_pair) return null;
  const accepted = trace.accepted_pair;
  require(roots.minimum && roots.saddle && roots.minimum.C_mm > roots.saddle.C_mm &&
    accepted.common_M11_middle === trace.interior.at(-1).G5_state, 'Unmatched reported root pair');
  const answer = {};
  for (const [tag,row] of Object.entries(accepted.by_rule)) {
    const wel = roots.minimum.by_rule[tag], sad = roots.saddle.by_rule[tag];
    const original = prior.by_rule[tag];
    const delta = Object.fromEntries(['energy_J','membrane_J','bending_J'].map(key =>
      [key, sad.source_observables[key] - wel.source_observables[key]]));
    for (const [key,d] of Object.entries(delta)) {
      require(row.M11_saddle_minus_minimum[key] === d,'Changed signed energy difference');
    }
    const old = original.delta_U_J, fine = delta.energy_J;
    const difference = compare(fine,old);
    require(row.original_M9_barrier_J === old && difference.relative_to_M11 === row.relative_change_to_M11 &&
      (fine === 0 ? row.barrier_within_2pct === null : difference.pass_2pct === row.barrier_within_2pct),
      'Changed neighboring-space barrier comparison');
    for (const [label,data] of [['well',wel],['saddle',sad]]) {
      for (const key of ['C_mm','k_N_per_mm','energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs']) {
        const actual = ['C_mm','k_N_per_mm'].includes(key) ? data[key] : data.source_observables[key];
        const entry = compare(actual,original[label][key]);
        require(Object.entries(entry).every(([k,v])=>row.endpoint_responses[label][key][k]===v),
          'Changed original endpoint comparison ' + label + '/' + key);
      }
    }
    const family = prior.reference.whole_family_J, sameAngle = prior.reference.same_angle_J;
    require(row.whole_family_bending_J === family && row.R_deltaU_over_family_bending === fine/family &&
      row.envelope_dR_dlnh === -2*delta.membrane_J/family, 'Different original bending reference');
    answer[tag] = {M9_barrier_J:old,M11_saddle_minus_minimum:delta,barrier_relative_to_M11:row.relative_change_to_M11,
      barrier_within_2pct:row.barrier_within_2pct,endpoint_responses:row.endpoint_responses,
      retained_membrane_plus_bending_roundoff_J:delta.energy_J-(delta.membrane_J+delta.bending_J),
      family_bending_J:family,angle_bending_J:sameAngle,R_family:fine/family,R_angle:fine/sameAngle,
      local_dR_family_dlnh:row.envelope_dR_dlnh,local_dR_angle_dlnh:-2*delta.membrane_J/sameAngle};
  }
  require(answer.G3 && answer.G5,'Incomplete two-rule pair');
  const a=answer.G3.M11_saddle_minus_minimum.energy_J, b=answer.G5.M11_saddle_minus_minimum.energy_J;
  return {common_M11_middle:accepted.common_M11_middle,by_rule:answer,
    source_barrier_difference_J:Math.abs(a-b),source_barrier_relative_to_G5:b===0?null:Math.abs(a-b)/Math.abs(b)};
}

export function receive(plan,docs) {
  const r=docs.readback, p=docs.reader_registration, prior=docs.retained_pair.a60_affine;
  require(r.archive_sha256 === p.archive_sha256 && r.archive_id === p.archive_id && r.job_id === p.job_id &&
    r.run_id === p.run_id && r.degree === p.degree && r.degree === 60 &&
    prior.h_mm === p.h_mm && prior.affine_chord_coordinate === r.affine_chord_coordinate &&
    r.archive_sha256 === 'ea418265f2fb320a9cefbc7b0ac92a798de3a329fb0f1ea844e1490025d0df78',
    'Different measured 60-degree archive, affine coefficient or wall');
  const records={};
  const cursors={};
  for (const [node,item] of Object.entries(r.source_records)) {
    const key='node_'+node;
    require(plan.sources[key].sha256===item.sha256 && plan.sources[key].bytes===item.bytes &&
      item.member==='M11_original_sections/'+node+'.json','Different original section receipt');
    const entry=docs[key];
    records[node]=entry;
    const progress={};
    for(const tag of Object.keys(count)) {
      const base='points/'+node+'/'+tag+'/';
      const current=entry.latest_states?.[base+'progress.json'];
      const matrix=entry.source_cursors?.[base+'states/blocks/full_section/index.json'];
      if (!current && !matrix) continue;
      if (matrix) require(matrix.total===count[tag] && matrix.completed>=0 && matrix.completed<=count[tag],
        'Different original source extent');
      progress[tag]={state:current?.checkpoint_sha256??null,x:current?.x_sha256??null,
        status:current?.status??null,C_mm:current?.C_mm??null,parent:current?.parent?.state_sha256??null,
        matrix:matrix?{completed:matrix.completed,total:matrix.total,index:matrix.sha256,contract:matrix.contract}:null};
    }
    cursors[node]=progress;
  }
  if(r.status!=='original_pair_report_absent') {
    require(r.h_mm===prior.h_mm && r.physical===4525 && r.fixed_C_S===4516 && prior.physical_coefficients===3745 &&
      prior.fixed_C_S_dimensions===3736 && r.original_M9_middle===prior.common_middle_G5,'Different affine branch space');
    for(const item of r.interior) if(item.by_rule) {
      const node=item.by_rule.G5.state.split('/')[1];
      coverage(node,item.by_rule,records[node]);
    }
  }
  const roots=rootsOf(r,records), measured=pairOf(r,roots,prior);
  return {degree:60,h_mm:p.h_mm,retained_space:{physical:3745,allowed:3736},
    current_space:{physical:4525,allowed:4516,natural_reference_h_mm:.028,affine_chord:r.affine_chord_coordinate},
    original_M9_common_G5:prior.common_middle_G5,original_M9_barrier_J:prior.by_rule.G5.delta_U_J,
    physical_readback:{run:r.run_id,job:r.job_id,archive_id:r.archive_id,archive_sha256:r.archive_sha256,
      report_sha256:r.report_sha256??null,status:r.status??null,incomplete:r.incomplete??null},
    interior:r.interior??[],branches:r.branches??{},source_progress:cursors,
    remaining_original_indices:r.original_cursors??null,roots,endpoint_comparisons:Object.fromEntries(
      Object.entries(roots).map(([role,root])=>[role,Object.fromEntries(Object.keys(count).map(tag=>{
        const old=prior.by_rule[tag][role==='minimum'?'well':'saddle'], src=root.by_rule[tag];
        const values={C_mm:src.C_mm,k_N_per_mm:src.k_N_per_mm,...src.source_observables};
        return [tag,Object.fromEntries(Object.entries(values).map(([k,v])=>[k,compare(v,old[k])]))];
      }))])),connected_pair:measured,critical_thickness_mm:null,
    scope:'Same positive thickness and same retained affine coefficient. Reactions, stiffnesses and energy differences refer to the respective measured branches.'};
}

function main() {
  const [planPath,destination]=process.argv.slice(2);
  const base=process.cwd(), plan=JSON.parse(fs.readFileSync(planPath,'utf8')), docs={};
  for(const [key,item] of Object.entries(plan.sources)) {
    let raw;
    if(fs.existsSync(path.join(base,item.path))) raw=fs.readFileSync(path.join(base,item.path));
    else raw=execFileSync('git',['-C',base,'show',item.ref+':./'+item.path],{maxBuffer:100000});
    require(raw.length===item.bytes && sha(raw)===item.sha256,'Different original document '+key);
    docs[key]=JSON.parse(raw);
  }
  fs.writeFileSync(destination,JSON.stringify(receive(plan,docs),null,2)+'\n');
}
if(process.argv[1] && pathToFileURL(path.resolve(process.argv[1])).href===import.meta.url) main();
