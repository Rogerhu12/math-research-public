/** Reproduce the two original return histories from their CSVs and immutable point documents. */
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

function receive(plan, read, hash) {
  const fields = ['C_mm', 'total_J', 'membrane_J', 'bending_J', 'torque_Nm',
    'membrane_peak_abs', 'exterior_peak_abs', 'interior_peak_abs', 'maximum_surface_abs'];
  const keys = ['C_mm','total_J','membrane_J','bending_J','torque_Nm','quadrature_mid_abs',
    'quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  function require(ok, text) { if (!ok) throw new Error(text); }
  function verified(path, digest) {
    const value = read(path);
    require(hash(value) === digest, 'Changed source ' + path);
    return value;
  }
  function parse(s) {
    const lines = s.trimEnd().split(/\r?\n/);
    const header = lines.shift().split(',');
    return lines.map(line => {
      const parts = line.split(',');
      require(parts.length === header.length, 'Incomplete history row');
      return Object.fromEntries(header.map((k, i) => [k, ['leg','document','document_sha256',
        'source_stationarity_both'].includes(k) ? parts[i] : Number(parts[i])]));
    });
  }
  function history(tag) {
    const spec = plan[tag], root = spec.root;
    const member = k => verified(root + spec.members[k].path, spec.members[k].sha256);
    const csv = member('csv'), rows = parse(csv);
    const old = verified(spec.prior_csv.path, spec.prior_csv.sha256), prior = parse(old).length;
    require(csv.startsWith(old) && rows.length === spec.accepted_rows, 'Changed accepted prefix');
    const sourceExceptions = [], accepted = [];
    for (const [i, row] of rows.entries()) {
      const a = i * spec.step_deg;
      require(row.index === i && row.leg === (a <= 180 ? 'out' : 'return')
        && row.degree === (a <= 180 ? a : 360 - a) && row.source_stationarity_both === 'True',
      'Changed historical order or stationarity flag');
      if (i < prior - 1) continue;
      const doc = JSON.parse(verified(root + row.document, row.document_sha256));
      require(doc.actual_previous_parent.document_sha256 === rows[i-1].document_sha256
        && doc.actual_previous_parent.index === i-1 && doc.source_stationarity_both
        && doc.h_mm === .6 && doc.n_coeff === 3009 && doc.size === 'H150'
        && doc.index === i && doc.degree === row.degree && doc.same_fixed_material_dictionary_for_every_control,
      'Changed field, physical frame or predecessor');
      for (const source of ['G3','G5']) {
        const state = doc[source], force = doc[source+'_force'];
        require(state.stationarity_pass && state.constraint_pose_pass && doc.field.x_sha256 === force.x_sha256
          && doc.node_contract === force.contract, 'Changed source force identity');
      }
      require(fields.every((k,j) => row[k] === doc.G5[keys[j]]), 'CSV differs from G5 point');
      if (i < prior) continue;
      accepted.push({index:i, degree:row.degree, leg:row.leg,
        x_sha256:doc.field.x_sha256, G3_inf:doc.G3.projected_inf, G5_inf:doc.G5.projected_inf});
      for (const [name, check] of Object.entries(doc.source_quadrature.all_observables))
        if (!check.passes_fine_2pct)
          sourceExceptions.push({index:i, degree:doc.degree, name, coarse:check.coarse,
            fine:check.fine, absolute:check.absolute_difference, relative_to_abs_fine:check.relative_to_abs_fine});
    }
    const stop = JSON.parse(member('incomplete')), progress = JSON.parse(member('progress'));
    const cache = JSON.parse(member('cache')), last = rows.at(-1), parent = progress.actual_previous_parent;
    require(stop.status === 'time_budget' && progress.status === 'correcting'
      && parent.document_sha256 === last.document_sha256 && parent.index === last.index
      && cache.owner.node_contract === progress.contract && cache.owner.physical_state_sha256 === progress.field.x_sha256
      && cache.iteration === progress.field.iteration && cache.has_BFGS_inverse && cache.owner.reduced_dimension === 3002
      && cache.owner.actual_previous_parent.document_sha256 === parent.document_sha256, 'Changed return checkpoint');
    const cursor = {degree:cache.owner.original.physical_degree, iteration:cache.iteration, field:progress.field,
      last_evaluated:progress.history.at(-1), cache:cache.array, reason:stop.reason};
    const work = range => range.slice(1).reduce((sum,r,i) =>
      sum+(range[i].torque_Nm+r.torque_Nm)*.5*(r.degree-range[i].degree)*Math.PI/180,0);
    const turn = rows.findIndex(q => q.degree === 180 && q.leg === 'out');
    return {rows, summary:{producer:spec.producer, manifest_git:spec.manifest,
      csv_sha256:spec.members.csv.sha256, step_deg:spec.step_deg, original_accepted_rows:prior,
      accepted_rows:rows.length, last_accepted:last, newly_verified:accepted,
      original_G3_G5_observable_exceptions_on_new_points:sourceExceptions, pending:cursor,
      trapezoidal_work_J:{out_to_180:work(rows.slice(0,turn+1)), return_from_180:work(rows.slice(turn)),
        signed_total_over_measured_prefix:work(rows), endpoint_minus_initial_potential:last.total_J-rows[0].total_J}}};
  }
  const coarse=history('coarse'), fine=history('fine');
  const columns=['comparison','leg','degree','observable','compared','reference','abs_difference','relative_to_abs_reference','passes_2pct'];
  const csv=[columns.join(',')];
  const summaries={};
  function pairs(tag, list) {
    const summary = {control_pairs:list.length, observables:fields.length, undefined_relative:0,
      outside_2pct:0, largest_absolute_difference_outside_2pct:{}, first_control:list[0][0].degree,
      last_control:list.at(-1)[0].degree};
    for (const [c,f] of list) {
      for (const key of fields) {
        const x=c[key], y=f[key], d=Math.abs(x-y), rel=y === 0 ? null : d/Math.abs(y);
        const pass=rel===null ? x===y : rel<=.02;
        if (rel===null) ++summary.undefined_relative;
        if (!pass) {
          ++summary.outside_2pct;
          const old = summary.largest_absolute_difference_outside_2pct[key];
          if (!old || d>old.abs_difference)
            summary.largest_absolute_difference_outside_2pct[key]={degree:c.degree,leg:c.leg,compared:x,reference:y,abs_difference:d};
        }
        if(tag==='step5_vs_2p5') csv.push([tag,c.leg,c.degree,key,x,y,d,rel??'',pass].join(','));
      }
    }
    summaries[tag]=summary;
  }
  function match(x, rows, leg) {return rows.find(y=>y.degree===x.degree && y.leg===leg);}
  pairs('step5_vs_2p5',coarse.rows.map(x=>[x,match(x,fine.rows,x.leg)]).filter(p=>p[1]));
  for (const [tag,v] of [['step5',coarse],['step2p5',fine]])
    pairs(tag+'_return_vs_loading',v.rows.filter(x=>x.leg==='return').map(x=>[x,match(x,v.rows,'out')]));
  return {json:{schema:'q151-measured-return-prefix-source-comparison-v1', coarse:coarse.summary, fine:fine.summary,
    comparisons:summaries, sampled_fields:fields, relative_reference:'finer angular step or outgoing branch at the identical control',
    zero_reference:'Report absolute difference and an undefined relative value. Equal zero pairs have zero absolute difference.',
    work_scope:'Signed trapezoidal integration of the G5 control torque over only the measured segments; neither history has returned to zero control.',
    displacement_space:'H150 0.6 mm, canonical F5 dictionary. These comparisons measure control-step and branch differences at the same control.'},
    csv:csv.join('\n')+'\n'};
}

const base = dirname(dirname(fileURLToPath(import.meta.url)));
const read = path => readFileSync(join(base,path),'utf8');
const hash = s => createHash('sha256').update(s).digest('hex');
const plan = JSON.parse(read('parameters/receive_H060_actual_coarse_return25_and_fine_return145_4f20805d.json'));
for (const spec of [plan.coarse, plan.fine]) {
  const manifest = readFileSync(join(base,spec.root,'..','run.json'));
  const oid = createHash('sha1').update('blob '+manifest.length+'\0').update(manifest).digest('hex');
  if (oid !== spec.manifest.git_sha1 || manifest.length !== spec.manifest.bytes)
    throw new Error('Original history manifest size or Git identity changed');
}
const result = receive(plan, read, hash);
writeFileSync(join(base,'results/source_receipts/H060_actual_coarse_return25_and_fine_return145_4f20805d.json'),JSON.stringify(result.json,null,2)+'\n');
writeFileSync(join(base,'results/source_receipts/H060_actual_coarse_return25_and_fine_return145_4f20805d.csv'),result.csv);
