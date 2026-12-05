/** Read a source-stationary phase history at 5 degree steps and compare each return to its outgoing field. */
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

function receive(plan, read, hash) {
  function require(ok, text) { if (!ok) throw new Error(text); }
  function verified(path, sha) {
    const raw = read(path);
    require(hash(raw) === sha, 'Source changed: ' + path);
    return raw;
  }
  const member = key => verified(plan.root + plan.members[key].path, plan.members[key].sha256);
  const history = member('csv'), previous = verified(plan.prior_csv.path, plan.prior_csv.sha256);
  const prior = previous.trimEnd().split(/\r?\n/).length - 1;
  require(history.startsWith(previous) && prior === 42, 'Changed 42-row incoming history');
  const [header, ...lines] = history.trimEnd().split(/\r?\n/);
  const names = header.split(',');
  const rows = lines.map(line => {
    const cols = line.split(',');
    require(cols.length === names.length, 'Incomplete row');
    return Object.fromEntries(names.map((k,i) => [k, ['leg','document','document_sha256','source_stationarity_both'].includes(k) ? cols[i] : Number(cols[i])]));
  });
  const keys = {C_mm:'C_mm',total_J:'total_J',membrane_J:'membrane_J',bending_J:'bending_J',torque_Nm:'torque_Nm',
    membrane_peak_abs:'quadrature_mid_abs',exterior_peak_abs:'quadrature_exterior_abs',interior_peak_abs:'quadrature_interior_abs',maximum_surface_abs:'maximum_surface_abs'};
  const identity = JSON.parse(member('identity')), progress = JSON.parse(member('progress'));
  require(identity.size === 'D150' && identity.scale === plan.scale && identity.h_mm === plan.h_mm && rows.length === 73 && identity.expected_degrees.length === 73, 'Changed history frame');
  const tail = [], exceptions = [];
  for (const [i,row] of rows.entries()) {
    require(row.index === i && row.leg === (i<=36?'out':'return') && row.degree === Math.min(i,72-i)*5
      && row.degree === identity.expected_degrees[i] && row.source_stationarity_both === 'True', 'Control, order or source stationarity changed');
    if (i < prior-1) continue;
    const p = JSON.parse(verified(plan.root+row.document, row.document_sha256));
    require(p.index===i && p.degree===row.degree && p.h_mm===plan.h_mm && p.size==='D150' && p.scale===plan.scale && p.n_coeff===3009
      && p.actual_previous_parent.index===i-1 && p.actual_previous_parent.document_sha256===rows[i-1].document_sha256
      && p.same_fixed_material_dictionary_for_every_control && p.source_stationarity_both, 'Changed field or predecessor');
    for (const s of ['G3','G5']) {
      require(p[s].stationarity_pass && p[s].constraint_pose_pass && p[s+'_force'].x_sha256===p.field.x_sha256
        && p[s+'_force'].contract===p.node_contract, 'Source-force mismatch');
    }
    require(Object.entries(keys).every(([k,v])=>p.G5[v]===row[k]), 'CSV and G5 differ');
    if (i===72) require(progress.field.x_sha256===p.field.x_sha256,'Terminal progress mismatch');
    if (i < prior) continue;
    tail.push({index:i,degree:row.degree,x_sha256:p.field.x_sha256,G3_inf:p.G3.projected_inf,G5_inf:p.G5.projected_inf});
    for (const [k,c] of Object.entries(p.source_quadrature.all_observables))
      if (!c.passes_fine_2pct) exceptions.push({index:i,degree:row.degree,observable:k,coarse:c.coarse,fine:c.fine,absolute_difference:c.absolute_difference,relative_to_abs_fine:c.relative_to_abs_fine});
  }
  const by = {}, comparison = ['degree,observable,outgoing,return,absolute_difference,relative_to_abs_outgoing,passes_2pct'];
  for (const k of Object.keys(keys)) {
    const maximum = rows.reduce((a,r)=>Math.abs(r[k])>Math.abs(a[k])?r:a);
    const entry = {pairs:36,passed_2pct:0,max_abs_observed:{leg:maximum.leg,degree:maximum.degree,value:maximum[k]},
      max_absolute_difference:{absolute:-1},max_relative_passing:null,outside_2pct:[]};
    for (const r of rows.slice(37)) {
      const o = rows[72-r.index], delta = Math.abs(o[k]-r[k]), rel = o[k]===0 ? null : delta/Math.abs(o[k]);
      const pass = rel===null ? delta===0 : rel<=0.02;
      const detail={degree:r.degree,outgoing:o[k],return:r[k],absolute:delta,relative_to_abs_outgoing:rel};
      if (delta>entry.max_absolute_difference.absolute) entry.max_absolute_difference=detail;
      if (pass) {
        entry.passed_2pct++;
        if (rel!==null && (entry.max_relative_passing===null || rel>entry.max_relative_passing.relative_to_abs_outgoing)) entry.max_relative_passing=detail;
      } else entry.outside_2pct.push(detail);
      comparison.push([r.degree,k,o[k],r[k],delta,rel??'',pass].join(','));
    }
    by[k]=entry;
  }
  function work(start,end) {
    let w=0;
    for (let i=start;i<end;i++) w+=0.5*(rows[i].torque_Nm+rows[i+1].torque_Nm)*(rows[i+1].degree-rows[i].degree)*Math.PI/180;
    return w;
  }
  const out=work(0,36),back=work(36,72),peak=by.total_J.max_abs_observed.value;
  return {json:{schema:'q151-actual-f5-closed-phase-cycle-v1',h_mm:plan.h_mm,producer:plan.producer,source_commit:plan.source_commit,receipt_commit:plan.receipt_commit,
    zip_bytes:plan.zip_bytes,manifest:plan.manifest,history_csv:plan.members.csv,previous_csv:plan.prior_csv,
    previously_received:prior,accepted_rows:rows.length,closure:{initial:rows[0],terminal:rows.at(-1),terminal_G3_inf:tail.at(-1).G3_inf,terminal_G5_inf:tail.at(-1).G5_inf},
    newly_verified_fields:tail,source_quadrature_exceptions_on_new_fields:exceptions,outgoing_reference_same_control:by,
    trapezoidal_work_J:{outgoing:out,return:back,cycle:out+back,terminal_minus_initial:rows[72].total_J-rows[0].total_J,peak_elastic:peak,cycle_to_peak:(out+back)/peak},
    scope:'One D150 F5 cycle, with two source quadratures at every accepted control. The torque integral uses the measured 5 degree grid. Geometric registration of the two endpoints is not evaluated here.'},
    csv:comparison.join('\n')+'\n'};
}

const base=dirname(dirname(fileURLToPath(import.meta.url)));
const read=path=>readFileSync(join(base,path),'utf8');
const hash=s=>createHash('sha256').update(s).digest('hex');
const stem='D150_actual_step5_complete_return_to_zero_4f20805d';
const plan=JSON.parse(read('parameters/'+stem+'.json'));
const manifest=readFileSync(join(base,plan.root,'..','run.json'));
const oid=createHash('sha1').update('blob '+manifest.length+'\0').update(manifest).digest('hex');
if(manifest.length!==plan.manifest.bytes || oid!==plan.manifest.git_sha1)throw Error('Original source manifest changed');
const result=receive(plan,read,hash);
writeFileSync(join(base,'results/source_receipts/'+stem+'.json'),JSON.stringify(result.json,null,2)+'\n');
writeFileSync(join(base,'results/source_receipts/'+stem+'.csv'),result.csv);
