import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

function receive(plan, read, digest, size) {
  const quantities=['C_mm','total_J','membrane_J','bending_J','torque_Nm','membrane_peak_abs','exterior_peak_abs','interior_peak_abs','maximum_surface_abs'];
  function check(value, text) { if(!value) throw Error(text); }
  function original(rec) {
    const raw=read(rec.path);
    check(size(raw)===rec.bytes && digest(raw)===rec.sha256,rec.path);
    return raw;
  }
  const histories=plan.histories.map(source=>{
    const accepted=JSON.parse(original(source.receipt));
    const registered=accepted.history_csv || accepted.phase_history || accepted.source_files.history;
    check((accepted.accepted_rows ?? accepted.accepted_nodes)===73 &&
      registered.sha256===source.csv.sha256,'Incomplete registered history');
    const [header,...lines]=original(source.csv).trimEnd().split(/\r?\n/);
    const columns=header.split(',');
    check(lines.length===73,'Missing source control');
    const rows=lines.map((line,i)=>{
      const fields=line.split(',');
      check(fields.length===columns.length,'CSV column count');
      const row=Object.fromEntries(columns.map((name,j)=>[name,fields[j]]));
      check(Number(row.index)===i && Number(row.degree)===5*Math.min(i,72-i) &&
        row.leg===(i<=36?'out':'return') && row.source_stationarity_both==='True','Source control '+i);
      const result={index:i,degree:Number(row.degree),leg:row.leg,C_over_C0:Number(row.C_over_C0)};
      for(const quantity of quantities) {
        result[quantity]=Number(row[quantity]);
        check(Number.isFinite(result[quantity]),quantity);
      }
      check(Number.isFinite(result.C_over_C0),'Amplitude ratio');
      return result;
    });
    check(rows[0].C_over_C0===1 && rows[0].total_J===0 && rows[0].C_mm>0,'Natural reference');
    for(const row of rows) check(Math.abs(row.C_over_C0-row.C_mm/rows[0].C_mm)<1e-13,'Recorded normalized amplitude');
    const peaks={};
    for(const name of quantities){
      const peak=rows.reduce((a,b)=>Math.abs(b[name])>Math.abs(a[name])?b:a);
      peaks[name]={absolute:Math.abs(peak[name]),signed:peak[name],degree:peak.degree,leg:peak.leg,index:peak.index};
    }
    return {h_mm:source.h_mm,rows,peaks};
  });
  const walls=histories.map(x=>x.h_mm);
  check(JSON.stringify(walls)===JSON.stringify([0.2,0.4,0.6,0.8]),'Distinct H150 wall thicknesses');
  const sameControl=histories[0].rows.map((row,i)=>{
    const ratios=histories.map(h=>h.rows[i].C_over_C0);
    return {index:i,degree:row.degree,leg:row.leg,C_over_C0:ratios,
      span_percentage_points:100*(Math.max(...ratios)-Math.min(...ratios))};
  });
  const largestSpan=sameControl.reduce((a,b)=>a.span_percentage_points>=b.span_percentage_points?a:b);
  function comparison(lo,hi,quantity) {
    const a=histories[lo],b=histories[hi],ratio=b.peaks[quantity].absolute/a.peaks[quantity].absolute;
    return {h_from_mm:a.h_mm,h_to_mm:b.h_mm,peak_ratio:ratio,
      log_secant_slope:Math.log(ratio)/Math.log(b.h_mm/a.h_mm)};
  }
  const thickness_scaling={};
  for(const quantity of ['total_J','torque_Nm']){
    thickness_scaling[quantity]={adjacent:[[0,1],[1,2],[2,3]].map(([i,j])=>comparison(i,j,quantity)),
      endpoints:comparison(0,3,quantity)};
  }
  return {model:plan.model,wall_mm:walls,orientation_step_deg:5,material_phase_spacing_deg:5,
    source_files:plan.histories,accepted_points_per_history:73,matched_outgoing_and_return_controls:sameControl.length,
    measured_global_peak_absolute_and_location:histories.map(({h_mm,peaks})=>({h_mm,peaks})),
    thickness_scaling,maximum_normalized_amplitude_spread:largestSpan,measured_same_control_normalized_amplitudes:sameControl,
    scope:'Four H150 free-orientation histories follow their own preceding fields on the same 5-degree loading schedule. Thickness secants are calculated from observed global sampled peaks in each discrete history. A maximum can occur on either leg; equivalent angles may differ below the source resolution. The comparisons do not extend spatial or angular convergence to these four entire histories.'};
}

const root=dirname(dirname(fileURLToPath(import.meta.url)));
const read=path=>readFileSync(join(root,path),'utf8');
const plan=JSON.parse(read('parameters/H150_four_completed_73_control_thickness_response_4f20805d.json'));
const result=receive(plan,read,s=>createHash('sha256').update(s).digest('hex'),s=>Buffer.byteLength(s,'utf8'));
writeFileSync(join(root,'results/source_receipts/H150_four_completed_73_control_thickness_response_4f20805d.json'),JSON.stringify(result,null,2)+'\n');
