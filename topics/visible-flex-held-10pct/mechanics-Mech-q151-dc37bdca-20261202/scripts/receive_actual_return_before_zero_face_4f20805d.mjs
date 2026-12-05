import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

function requireEvidence(value, message) {
  if (!value) throw new Error(message);
}

function collect(p, docs, csv) {
  const lines = csv.trim().split(/\r?\n/);
  const keys = lines.shift().split(',');
  const rows = lines.map(line => Object.fromEntries(line.split(',').map((v,i) => [keys[i],v])));
  requireEvidence(rows.length === p.stopped_index && rows.every((r,i) =>
    Number(r.index) === i && r.source_stationarity_both === 'True'), 'Different accepted prefix');
  const metrics = ['C_mm','total_J','membrane_J','bending_J','torque_Nm','membrane_peak_abs',
    'exterior_peak_abs','interior_peak_abs','maximum_surface_abs'];
  const sourceKeys = ['C_mm','total_J','membrane_J','bending_J','torque_Nm','quadrature_mid_abs',
    'quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  const startsAt = p.first_new_index;
  const get = index => docs['points/cycle_' + String(index).padStart(3,'0') + '/point_result.json'];
  const evidence = [], pairs = [];
  for (let i=startsAt; i<=p.stopped_index; i++) {
    const x=get(i), parent=get(i-1), previous=x.actual_previous_parent;
    requireEvidence(x.h_mm === p.h_mm && x.contract === p.contract && x.index === i &&
      parent.source_stationarity_both && previous.field.x_sha256 === parent.field.x_sha256 &&
      previous.node_contract === parent.node_contract && previous.document_sha256 ===
      p.members['points/cycle_'+String(i-1).padStart(3,'0')+'/point_result.json'][1],
      'Different measured parent');
    for (const label of ['G3','G5']) {
      const force=x[label+'_force'];
      requireEvidence(force.x_sha256 === x.field.x_sha256 && force.contract === x.node_contract &&
        x[label].stationarity_gate === 2e-5, 'Different physical source field');
    }
    if (i===p.stopped_index) {
      requireEvidence(!x.source_stationarity_both && x.G3_status==='G3_line_search_stalled',
        'Different stopping condition');
      break;
    }
    requireEvidence(x.source_stationarity_both && Number(rows[i].degree)===x.degree &&
      sourceKeys.every((k,j)=>x.G5[k]===Number(rows[i][metrics[j]])), 'Different published response');
    const outgoing=rows.find(r=>r.leg==='out' && Number(r.degree)===x.degree);
    requireEvidence(outgoing && rows[i].leg==='return','Missing original same-angle pair');
    for (const name of metrics) {
      const v=Number(rows[i][name]),u=Number(outgoing[name]);
      pairs.push({index:i,degree:x.degree,quantity:name,outgoing:u,returning:v,
        relative_to_returning:v===0?null:Math.abs(u-v)/Math.abs(v)});
    }
    evidence.push({index:i,degree:x.degree,field:x.field.x_sha256,parent:previous.field.x_sha256,
      iteration:x.field.iteration,G3_projected_inf:x.G3.projected_inf,G5_projected_inf:x.G5.projected_inf,
      G3_gradient_payload:x.G3_force.g_payload_sha256,G5_gradient_payload:x.G5_force.g_payload_sha256});
  }
  const x=get(p.stopped_index), candidate=get(p.original_same_control_index);
  requireEvidence(candidate.degree === x.degree && candidate.h_mm === x.h_mm &&
    candidate.contract === x.contract && candidate.source_stationarity_both, 'Different same-control candidate');
  const paired=pairs.filter(row=>row.relative_to_returning!==null).sort((a,b)=>b.relative_to_returning-a.relative_to_returning);
  const source = v => ({projected_inf:v.projected_inf,retained_projected_inf:v.old_L1_reference_projected_inf,
    projected_l2:v.projected_l2, C_mm:v.C_mm,S_mm:v.S_mm,radial_reaction_N:v.C_reaction_N,
    angular_row_reaction_N:v.S_constraint_reaction_N,total_J:v.total_J});
  return {producer:p.producer,source_commit:p.source_commit,job_id:p.job_id,archive_bytes:p.archive_bytes,
    original_manifest:p.manifest,history_contract:p.contract,wall_mm:p.h_mm,
    qualified_prefix_nodes:rows.length,planned_nodes:docs['history_identity.json'].expected_degrees.length,
    newly_measured_nodes:evidence,paired_quantities:pairs.length,maximum_relative_difference:paired[0],pairs,
    stopped:{index:x.index,degree:x.degree,method:x.G3_status,field:x.field,actual_parent:x.actual_previous_parent,
      G3:source(x.G3),G5:source(x.G5),G3_gradient:x.G3_force,G5_gradient:x.G5_force},
    original_same_control:{index:candidate.index,degree:candidate.degree,field:candidate.field,
      G3:source(candidate.G3),G5:source(candidate.G5),
      candidate_minus_stopped_energy_J:{G3:candidate.G3.total_J-x.G3.total_J,G5:candidate.G5.total_J-x.G5.total_J}},
    scope:'Measured prefix at this wall and phase step. The outgoing field at the unresolved return angle is a candidate for the actual returning state.'};
}

const base=fileURLToPath(new URL('../',import.meta.url));
const plan=JSON.parse(readFileSync(resolve(base,process.argv[2])));
const raw=readFileSync(resolve(base,plan.case_directory,'run.json'));
const git=createHash('sha1').update('blob '+raw.length+String.fromCharCode(0)).update(raw).digest('hex');
requireEvidence(raw.length===plan.manifest.bytes && git===plan.manifest.git_blob_sha1,
  'Different producer manifest');
const manifest=JSON.parse(raw);
requireEvidence(manifest.source_sha===plan.source_commit && manifest.solver_step==='success','Different producer');
const docs={};
for (const [name,[bytes,sha]] of Object.entries(plan.members)) {
  const body=readFileSync(resolve(base,plan.case_directory,'output',name));
  requireEvidence(body.length===bytes && createHash('sha256').update(body).digest('hex')===sha &&
    manifest.outputs[name].sha256===sha,'Different archived member '+name);
  docs[name]=name.endsWith('.json')?JSON.parse(body):body.toString('utf8');
}
writeFileSync(resolve(base,plan.output),JSON.stringify(collect(plan,docs,docs['phase_history.csv']),null,2)+'\n');
