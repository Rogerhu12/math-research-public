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

export function receive(plan, docs) {
  const r = docs.readback, old = docs.measured_minimum, prior = docs.retained_pair.a60_affine;
  const run = docs.original_run, request = docs.reader_registration;
  for (const key of ['archive_bytes','archive_sha256','archive_id','job_id','run_id','source_commit'])
    require(r[key] === request[key], 'Different physical archive or job ' + key);
  const execution = r.actual_saddle_execution['execution.json'];
  require(run.solver_step === 'success' && run.source_recovery === 'success' &&
    run.run_id === String(plan.reader.run_id) && run.source_sha === plan.reader.head &&
    run.job.args.includes(plan.sources.reader_registration.sha256) &&
    run.outputs['actual_affine_saddle_completion_and_measured_M11_pair.json'].sha256 === plan.sources.readback.sha256 &&
    execution.physical_contract === r.contract && execution.request_sha256 === request.producer_request[1] &&
    r.previously_accepted_minimum[1] === plan.sources.measured_minimum.sha256 &&
    execution.prior_minimum[1] === r.previously_accepted_minimum[1], 'Different physical parent or reader');
  require(r.status === 'two_measured_connected_M11_affine_roots' && r.degree === old.degree && r.degree === 60 &&
    prior.h_mm === r.h_mm && r.h_mm === old.h_mm && r.fixed_C_S === old.current_space.allowed &&
    r.physical === old.current_space.physical && prior.affine_chord_coordinate === r.affine_chord_coordinate &&
    r.affine_chord_coordinate === old.current_space.affine_chord && prior.common_middle_G5 === r.original_M9_middle &&
    r.interior.length === 1 && r.interior[0].G5_state === old.interior.at(-1).G5_state &&
    old.branches.minimum.common_middle === r.interior[0].G5_state, 'Different affine control or branch');
  const sources = {}, provenance = {};
  for (const [node, record] of Object.entries(r.source_records)) {
    const source = plan.sources['node_' + node], item = docs['node_' + node];
    require(record.sha256 === source.sha256 && record.bytes === source.bytes &&
      run.outputs[record.member].sha256 === source.sha256 && run.outputs[record.member].bytes === source.bytes,
      'Different original section receipt ' + node);
    const fields = {};
    for (const [tag, total] of Object.entries(count)) {
      const base = 'points/' + node + '/' + tag + '/';
      const state = item.latest_states[base + 'progress.json'], matrix = item.source_cursors[base + 'states/blocks/full_section/index.json'];
      require(matrix.completed === total && matrix.total === total && state.status === 'solved' &&
        state.h_mm === r.h_mm && state.order === Number(tag.slice(1)) && state.x_sha256.length === 64 &&
        state.member === base + 'states/' + state.checkpoint_sha256 + '.npz', 'Incomplete original field or matrix');
      fields[tag] = {state_sha256:state.checkpoint_sha256, x_sha256:state.x_sha256, parent:state.parent.state_sha256,
        C_mm:state.C_mm, source_index_sha256:matrix.sha256, source_contract:matrix.contract, blocks:total};
    }
    require(fields.G5.parent === fields.G3.state_sha256 && fields.G5.C_mm === fields.G3.C_mm,
      'Unmatched source ordering');
    sources[node] = item;
    provenance[node] = fields;
  }
  const saddle = rootsOf(r, sources).saddle, minimum = old.roots.minimum;
  const parents = new Set([r.interior[0].G5_state]);
  require(provenance.same_middle_M11.G3.parent === prior.common_middle_G5, 'Different mapped M9 predecessor');
  coverage('same_middle_M11', r.interior[0].by_rule, sources.same_middle_M11);
  require(r.branches.saddle.steps.length === 3, 'Different connected saddle sections');
  for (const [i, step] of r.branches.saddle.steps.entries()) {
    const section = provenance['saddle-M11-0' + (i + 1)];
    require(step.accepted && parents.has(step.parent) && step.parent === section.G3.parent &&
      step.state === section.G5.state_sha256 && step.C_mm === section.G5.C_mm, 'Changed saddle bracket predecessor');
    parents.add(step.state);
  }
  require(old.branches.minimum.status === 'measured_connected_root' && parents.has(saddle.G5_state) &&
    saddle.G5_state === provenance['saddle-M11-03'].G5.state_sha256 &&
    old.branches.minimum.root.G5_state === minimum.G5_state &&
    Object.keys(count).every(tag => minimum.by_rule[tag].fixed_section_positive && minimum.by_rule[tag].k_N_per_mm > 0),
    'Missing connected well or saddle');
  const measured = pairOf(r,{minimum,saddle},prior);
  const comparisons = {};
  for (const [tag,detail] of Object.entries(measured.by_rule)) {
    comparisons[tag] = {};
    for (const [role, rows] of Object.entries(detail.endpoint_responses)) {
      const failed = Object.keys(rows).filter(key => !rows[key].pass_2pct);
      comparisons[tag][role] = {assessed:Object.keys(rows).length,passed:Object.keys(rows).length-failed.length,
        outside_2pct:failed};
    }
  }
  return {degree:r.degree,h_mm:r.h_mm,retained_space:old.retained_space,current_space:old.current_space,
    branch:{original_M9_middle:r.original_M9_middle,common_M11_middle:measured.common_M11_middle,
      affine_chord_coordinate:r.affine_chord_coordinate,minimum_steps:old.branches.minimum.steps,saddle_steps:r.branches.saddle.steps},
    physical_archive:request,reader:plan.reader,source_sections:provenance,roots:{minimum,saddle},
    barrier_and_endpoint_comparisons:measured,endpoint_2pct_counts:comparisons,
    scope:'Both roots and both source rules use the registered 60-degree branch and its fixed affine coefficient at this positive thickness.'};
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
