import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
function summarize(p,summary,docs) {
  const expect=(c,m)=>{if(!c)throw Error(m)};
  const get=name=>summary.states[name];
  const rows=[],last=[];
  for(const angle of p.angles) for(let i=9;i<=23;i++){
    const name='H150_h040-a'+angle+'-i'+String(i).padStart(2,'0'),v=get(name);
    expect(v&&v.field.member.startsWith('points/'+name+'/states/')&&v.G3_status==='G3_assessed'&&v.field.x_sha256.length===64,'Missing registered state '+name);
    rows.push(v);
    if(i!==23)continue;
    const b=docs[name],previous=get(name.replace('i23','i22'));
    expect(b.h_mm===.4&&b.degree===angle&&b.index===23&&b.n_coeff===2985&&
       b.chain_source_qualified&&b.source_stationarity_both&&b.G5_source_blocks===556&&
       b.field.x_sha256===v.field.x_sha256&&b.actual_previous_parent.field.x_sha256===previous.field.x_sha256&&
       Math.abs(b.control.target_mm-b.C0_mm/24)<1e-11,'Different physical terminal predecessor');
    const g=b.G5;
    last.push({degree:angle,C_mm:g.C_mm,total_J:g.total_J,membrane_J:g.membrane_J,bending_J:g.bending_J,
       C_reaction_N:g.C_reaction_N,torque_Nm:g.torque_Nm,mid_abs:g.quadrature_mid_abs,outer_abs:g.quadrature_exterior_abs,
       inner_abs:g.quadrature_interior_abs,registration_rms_B_mm:g.B_registered_rms_mm,complete_source_gradient_inf:g.projected_inf,
       source_result:v.result,source_sha256:v.result_sha256,field:b.field,node_contract:b.node_contract,i22_x_sha256:previous.field.x_sha256});
  }
  expect(summary.complete&&summary.requested===45&&Object.keys(summary.states).length===45&&rows.length===45,'Wrong roster');
  return {source:p.source,job:p.job,archive_bytes:p.archive_bytes,manifest_bytes:p.manifest_bytes,manifest_git_blob_sha1:p.manifest_git_blob_sha1,
      original_summary_sha256:p.summary_sha256,field_space:'H150 h=.4 original 48-ring L2/M5/F15',actual_positive_controls:45,
      consecutive_source_qualified:rows.filter(v=>v.chain_source_qualified).length,
      source_energy_and_force_2pct:rows.filter(v=>v.rule_2pct).length,source_mid_and_both_surface_2pct:rows.filter(v=>v.mid_and_both_2pct).length,
      source_each_physical_face_2pct:rows.filter(v=>Object.values(v.each_surface_2pct).every(Boolean)).length,
      terminal_positive_fields:last,connection_to_C_zero_measured:false,adjacent_displacement_spaces_measured:false,
      independent_theta256_source_variation_measured:false,coefficient_NPZ_independently_reopened:false};
}
const [base,plan,out]=process.argv.slice(2);
const p=JSON.parse(fs.readFileSync(plan));
const read=(name,sha)=>{const data=fs.readFileSync(path.join(base,p.folder,name));if(crypto.createHash('sha256').update(data).digest('hex')!==sha)throw Error(name);return JSON.parse(data)};
const m=read('path_summary.json',p.summary_sha256),docs={};
for(const a of p.angles){const k='H150_h040-a'+a+'-i23',r=m.states[k];docs[k]=read(r.result,r.result_sha256)}
fs.writeFileSync(out,JSON.stringify(summarize(p,m,docs),null,2)+'\n');
