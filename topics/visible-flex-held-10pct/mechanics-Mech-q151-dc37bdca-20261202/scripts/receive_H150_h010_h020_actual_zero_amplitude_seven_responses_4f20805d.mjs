import fs from 'node:fs';
import crypto from 'node:crypto';
function readComparison(p,get){
 const expect=(ok,why)=>{if(!ok)throw Error(why)};
 const fields={U_J:'total_J',Um_J:'membrane_J',Ub_J:'bending_J',mid_abs:'quadrature_mid_abs',exterior_abs:'quadrature_exterior_abs',interior_abs:'quadrature_interior_abs',surface_max_abs:'maximum_surface_abs'};
 return {source_registration:p,source:'Both original G5 angular grids have 128 points.',rows:p.cases.map(c=>{
    const tab=JSON.parse(get(c.original_table_registration)),[header,...rows]=get(c.original_table).trimEnd().split(/\r?\n/),keys=header.split(',');
    const points=rows.map(raw=>Object.fromEntries(raw.split(',').map((v,i)=>[keys[i],v])));
    const last=points.filter(x=>Number(x.i)===24&&Number(x.degree)===p.matched_degree);
    expect(points.length===tab.full_counts&&tab.full_counts===125&&tab.h_mm===c.thickness_mm&&
      tab.source_rule===p.primary_source&&tab.csv_sha256===c.original_table[1]&&last.length===1&&
      Number(last[0].C_over_C0)===0,'Different original 45-degree endpoint');
    const row=last[0],doc=JSON.parse(get(c.canonical_point)),boundary=c.canonical_record_form==='corrected_face';
    expect(doc.degree===45&&doc.h_mm===c.thickness_mm&&(boundary ? doc.processing_complete&&doc.source.G3.face_pass&&doc.source.G5.face_pass :
      doc.source_stationarity_both&&doc.G3.active_C_nonnegative&&doc.G5.active_C_nonnegative),'Different canonical source state');
    const x=boundary?doc.corrected_field:doc.field,hi=boundary?doc.source.G5.fixed:doc.G5;
    expect(x.x_sha256===c.canonical_x_sha256&&Math.max(Math.abs(Number(row.C_mm)),Math.abs(Number(row.S_mm)),Math.abs(hi.C_mm),Math.abs(hi.S_mm))<1e-8,'Different constraints');
    const values=Object.fromEntries(Object.entries(fields).map(([csv,key])=>{
      const a=Number(row[csv]),b=hi[key];expect(Number.isFinite(a)&&b>0,'Undefined physical quantity');
      const delta=Math.abs(a-b),frac=delta/Math.abs(b);
      return [key,{F15:a,canonical_F5:b,absolute_difference:delta,relative_to_abs_canonical_F5:frac,passes_2pct:frac<=p.max_adjacent_relative}];
    }));
    return {h_mm:c.thickness_mm,measured_angle_deg:45,F15_space:tab.displacement_space,F15_source_rule:tab.source_rule,
      F15_field_sha256:row.x_sha256,canonical_field_sha256:x.x_sha256,F15_CS_mm:[Number(row.C_mm),Number(row.S_mm)],
      canonical_CS_mm:[hi.C_mm,hi.S_mm],responses:values,all_seven_within_2pct:Object.values(values).every(q=>q.passes_2pct),
      C_reaction_N:{F15:Number(row.radial_force_N),canonical:hi.C_reaction_N,absolute_difference:Math.abs(Number(row.radial_force_N)-hi.C_reaction_N)},
      existing_45deg_stability:boundary?Object.fromEntries(['G3','G5'].map(k=>[k,{dimension:doc.tangents[k].dimension,classification:doc.tangents[k].classification,lambda_min:doc.tangents[k].lambda_min}])):null};
 }),scope:'The comparison covers seven measured responses at this shared double-zero control. Each thickness uses its independently measured fields. The physical charts change meridional, azimuthal and phase displacement coordinates together. Phase-path stability and positive amplitudes are assessed separately.', new_equilibrium_solves:0,new_source_integrals:0};
}
const [input,output]=process.argv.slice(2);
const data=JSON.parse(fs.readFileSync(input));
const value=readComparison(data,([name,sha])=>{const bytes=fs.readFileSync(name);if(crypto.createHash('sha256').update(bytes).digest('hex')!==sha)throw Error('Different registered file '+name);return bytes.toString('utf8');});
fs.writeFileSync(output,JSON.stringify(value,null,2)+'\n');
