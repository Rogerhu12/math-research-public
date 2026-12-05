/** Read the measured canonical F5 5-degree closed cycle, including all outgoing and returning controls. */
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
  const spec = plan, root = plan.root;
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

    const last = rows.at(-1), end = JSON.parse(verified(root+last.document,last.document_sha256));
    const progress = JSON.parse(member('progress')), identity = JSON.parse(member('identity'));
    require(last.index === 72 && last.degree === 0 && progress.field.x_sha256 === end.field.x_sha256
      && identity.h_mm === .6 && identity.expected_degrees.length === rows.length
      && rows.every((q,i)=>q.degree === identity.expected_degrees[i]), 'Changed terminal control or actual field');
    let csvRows = ['degree,observable,return,outgoing,absolute_difference,relative_to_abs_outgoing,passes_2pct'];
    const failed = {}, byObservable = {}, largestPhysical = {};
    for (const q of rows.filter(s=>s.leg==='return')) {
      const before = rows.find(s=>s.leg==='out' && s.degree===q.degree);
      for (const key of fields) {
        const x=q[key], y=before[key], delta=Math.abs(x-y);
        const relative=y===0 ? null : delta/Math.abs(y);
        const pass=relative===null ? x===y : relative<=.02;
        csvRows.push([q.degree,key,x,y,delta,relative??'',pass].join(','));
        const bucket=byObservable[key]??={compared:0,passed:0,outgoing_exact_zero:0};
        bucket.compared++; bucket.passed+=Number(pass); bucket.outgoing_exact_zero+=Number(y===0);
        if (!pass) (failed[key]??=[]).push({degree:q.degree,absolute_difference:delta});
        if (relative!==null && pass && (!(key in largestPhysical)||relative>largestPhysical[key].relative))
          largestPhysical[key]={degree:q.degree,relative,absolute:delta};
      }
    }
    const work = (lo,hi) => rows.slice(lo,hi).reduce((w,q,k)=>{
      const next=rows[lo+k+1];
      return w+.5*(q.torque_Nm+next.torque_Nm)*(next.degree-q.degree)*Math.PI/180;
    },0);
    const out=work(0,36),back=work(36,72),peak=rows.reduce((x,q)=>q.total_J>x.total_J?q:x,rows[0]);
    return {json:{schema:'q151-h060-step5-measured-closed-cycle-v1',producer:spec.producer,source_commit:spec.source_commit,
      receipt_commit:spec.receipt_commit,manifest:spec.manifest,phase_history:spec.members.csv,prior_csv:spec.prior_csv,
      accepted_rows:rows.length,previously_received_rows:prior,phase_dictionary_size:3009,source_stationarity_both_count:rows.length,
      return_fields_newly_verified:accepted,source_quadrature_comparison_exceptions_on_new_fields:sourceExceptions,
      same_control_comparison:{outgoing_reference:true,control_pairs:36,by_observable:byObservable,
      outside_2pct:failed,largest_relative_passing_2pct:largestPhysical},
      final_at_zero:{x:end.field,G3_projected_inf:end.G3.projected_inf,G5_projected_inf:end.G5.projected_inf,
      initial:rows[0],terminal:last,B_registered_rms_mm:end.G5.B_registered_rms_mm,
      geometry_reference_for_this_rms:'natural B surface at the same material coordinates'},
      five_degree_trapezoidal_work_J:{out_to_180:out,return_to_zero:back,cycle:out+back,
      final_minus_initial_elastic_energy_J:last.total_J-rows[0].total_J,peak_elastic_energy_J:peak.total_J,
      cycle_to_peak_elastic_energy:(out+back)/peak.total_J,
      interpretation:'Signed quadrature of the measured torque with angle in radians. The discrete loop integral alone does not identify dissipated energy.'}},
      csv:csvRows.join('\n')+'\n'};
}

const base=dirname(dirname(fileURLToPath(import.meta.url)));
const read=path=>readFileSync(join(base,path),'utf8');
const hash=s=>createHash('sha256').update(s).digest('hex');
const plan=JSON.parse(read('parameters/H060_actual_step5_complete_return_to_zero_4f20805d.json'));
const raw=readFileSync(join(base,plan.root,'..','run.json'));
const oid=createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
if (raw.length!==plan.manifest.bytes || oid!==plan.manifest.git_sha1) throw Error('Source manifest identity changed');
const result=receive(plan,read,hash);
writeFileSync(join(base,'results/source_receipts/H060_actual_step5_complete_return_to_zero_4f20805d.json'),JSON.stringify(result.json,null,2)+'\n');
writeFileSync(join(base,'results/source_receipts/H060_actual_step5_complete_return_to_zero_4f20805d.csv'),result.csv);
