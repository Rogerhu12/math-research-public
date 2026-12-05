/** Reproduce the physical 0.4 mm chronological return and the same-field radial measurements. */
import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

function collect(p, read, hash) {
  function need(test, reason) { if (!test) throw new Error(reason); }
  function text(path, sha) {const s=read(path);need(hash(s)===sha,'Different member '+path);return s;}
  function member(key) {const [path, digest]=p.members[key];return text(p.root+path,digest);}
  function parseCSV(s) {
    const lines=s.trimEnd().split(/\r?\n/),head=lines.shift().split(',');
    return lines.map(l=>Object.fromEntries(l.split(',').map((v,i)=>[head[i],v])));
  }
  const csv=member('csv'), old=text(p.prior_csv.p,p.prior_csv.sha);
  const rows=parseCSV(csv), prior=parseCSV(old).length;
  need(csv.startsWith(old)&&prior===9&&rows.length===42,'Different measured historical prefix');
  const physical=[], zero=[], sourceExceptions=[], perAngle=[];
  const pairs=['G3','G5'], quantity=['C_mm','total_J','membrane_J','bending_J',
    'torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  const columns=['C_mm','total_J','membrane_J','bending_J','torque_Nm',
    'membrane_peak_abs','exterior_peak_abs','interior_peak_abs','maximum_surface_abs'];
  for (let i=prior-1;i<rows.length;i++) {
    const row=rows[i], doc=JSON.parse(text(p.root+row.document,row.document_sha256));
    need(Number(row.index)===i&&doc.index===i&&doc.degree===(i<=36?5*i:360-5*i)
      && row.leg===(i<=36?'out':'return') && Number(row.degree)===doc.degree && doc.h_mm===.6
      && doc.size==='D150'&&doc.n_coeff===3009&&doc.same_fixed_material_dictionary_for_every_control
      && doc.source_stationarity_both&&row.source_stationarity_both==='True'
      &&doc.actual_previous_parent.document_sha256===rows[i-1].document_sha256,'Different field history');
    for(const label of pairs) need(doc[label].stationarity_pass&&doc[label].constraint_pose_pass
      &&doc[label+'_force'].x_sha256===doc.field.x_sha256&&doc[label+'_force'].contract===doc.node_contract,
      'Changed physical source or constraints');
    need(quantity.every((k,j)=>doc.G5[k]===Number(row[columns[j]])),'Different G5 observation');
    if(i<prior)continue;
    physical.push({index:i,degree:doc.degree,leg:row.leg,field:doc.field.x_sha256,
      G3_inf:doc.G3.projected_inf,G5_inf:doc.G5.projected_inf,C_mm:doc.G5.C_mm,U_J:doc.G5.total_J});
    for(const [k,q] of Object.entries(doc.source_quadrature.all_observables))
      if(!q.passes_fine_2pct)sourceExceptions.push({index:i,degree:doc.degree,quantity:k,
        coarse:q.coarse,fine:q.fine,absolute_difference:q.absolute_difference,relative:q.relative_to_abs_fine});
    if(doc.actual_boundary_reuse) {
      const replay=doc.actual_boundary_reuse;
      need(replay.current_original_KKT_evaluated&&replay.actual_source_coefficients_sha256===doc.field.x_sha256,
        'Replayed boundary field or KKT do not belong to this point');
      zero.push({index:i,degree:doc.degree,field:doc.field.x_sha256,
        G3_g:doc.G3_force.g_payload_sha256,G5_g:doc.G5_force.g_payload_sha256});
      if([60,90,120].includes(doc.degree))perAngle.push({degree:doc.degree,sources:Object.fromEntries(
        pairs.map(k=>[k,replay.source_and_tangent_evidence[k].radial]))});
    }
  }
  need(zero.length===19&&zero[0].degree===45&&zero.at(-1).degree===135
    && zero.every(x=>x.field===zero[0].field&&x.G3_g===zero[0].G3_g&&x.G5_g===zero[0].G5_g)
    &&perAngle.length===3,'Cannot identify the common measured zero field');
  const progress=JSON.parse(member('progress')), cache=JSON.parse(member('cache')),stop=JSON.parse(member('stop'));
  need(stop.status==='time_budget'&&cache.iteration===progress.field.iteration&&cache.iteration===11
    &&cache.owner.physical_state_sha256===progress.field.x_sha256&&cache.owner.original.physical_degree===150
    &&cache.owner.reduced_dimension===3002&&cache.has_BFGS_inverse
    &&progress.actual_previous_parent.document_sha256===rows.at(-1).document_sha256,'Changed live return point');
  return {schema:'q151-d150-source-measured-return155-zero45-135',producer:p.producer,manifest:p.run,
    csv_sha256:p.members.csv[1],accepted_rows:rows.length,prior_rows:prior,physical_points_after_prior_prefix:physical,
    source_quantity_exceptions_on_new_points:sourceExceptions,zero_from_45_to_135:zero[0],
    zero_replayed_count:zero.length,measured_positive_radial_at_same_field:perAngle,
    scope:'Only the stored normalized radial lifts are listed. The 90 degree rotation reverses the dual reactions and feasible unit-amplitude direction at the same zero field.',
    return_pending:{status:progress.status,field:progress.field,previous_parent:progress.actual_previous_parent,
    last_evaluated:progress.history.at(-1),registered_numeric_cache:cache.array,reason:stop.reason}};
}

const base=dirname(dirname(fileURLToPath(import.meta.url)));
const read=path=>readFileSync(join(base,path),'utf8');
const hash=data=>createHash('sha256').update(data).digest('hex');
const p=JSON.parse(read('parameters/receive_D150_actual_outgoing180_return155_and_boundary_lifts_4f20805d.json'));
const manifest=readFileSync(join(base,p.root,'..','run.json'));
if(manifest.length!==p.run.bytes || createHash('sha1').update('blob '+manifest.length+'\0').update(manifest).digest('hex')!==p.run.git)
  throw new Error('Different actual history manifest');
writeFileSync(join(base,'results/source_receipts/D150_actual_outgoing180_return155_and_boundary_lifts_4f20805d.json'),JSON.stringify(collect(p,read,hash),null,2)+'\n');
