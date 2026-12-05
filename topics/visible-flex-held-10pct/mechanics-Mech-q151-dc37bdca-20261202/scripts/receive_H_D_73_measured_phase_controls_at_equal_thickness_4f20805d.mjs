import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

function compare(plan, read, digest) {
  function checked(source) {
    const raw = read(source.path);
    if (digest(raw) !== source.sha256) throw Error('Changed source '+source.path);
    return raw;
  }
  function rows(source, family) {
    const receipt = JSON.parse(checked(source.original_cycle));
    const manifestCsv = family === 'H150' ? receipt.phase_history : receipt.history_csv;
    if (manifestCsv.sha256 !== source.csv.sha256 || receipt.accepted_rows !== 73) throw Error('Cycle source differs');
    const [head, ...body] = checked(source.csv).trimEnd().split(/\r?\n/);
    const keys = head.split(',');
    if (body.length !== 73) throw Error('Incomplete phase history');
    return body.map((line,i) => {
      const parts=line.split(',');
      if (parts.length !== keys.length) throw Error('Malformed CSV row');
      const row=Object.fromEntries(keys.map((key,j) => [key, ['document','leg','document_sha256','source_stationarity_both'].includes(key) ? parts[j] : Number(parts[j])]));
      if (row.index!==i || row.degree!==5*Math.min(i,72-i) || row.leg!==(i<=36?'out':'return') || row.source_stationarity_both!=='True') throw Error('Different control or unaccepted source at index '+i);
      return row;
    });
  }
  const H=rows(plan.inputs.H150,'H150'), D=rows(plan.inputs.D150,'D150');
  const fields=['total_J','membrane_J','bending_J','torque_Nm','membrane_peak_abs','exterior_peak_abs','interior_peak_abs','maximum_surface_abs'];
  const peaks={};
  for (const key of fields) {
    function peak(points) {
      const p=points.reduce((best,x) => Math.abs(x[key])>Math.abs(best[key]) ? x : best);
      return {signed_value:p[key],absolute:Math.abs(p[key]),index:p.index,leg:p.leg,degrees:p.degree};
    }
    const h=peak(H),d=peak(D);
    peaks[key]={H150:h,D150:d,D_minus_H_relative_to_H:(d.absolute-h.absolute)/h.absolute};
  }
  const amplitudeGap=H.map((h,i)=>({index:i,leg:h.leg,degrees:h.degree,H150:h.C_over_C0,D150:D[i].C_over_C0,D_minus_H_percentage_points:100*(D[i].C_over_C0-h.C_over_C0)})).reduce((a,b)=>Math.abs(a.D_minus_H_percentage_points)>=Math.abs(b.D_minus_H_percentage_points)?a:b);
  function work(points) {
    let out=0,back=0;
    for(let i=1;i<points.length;i++) {
      const a=points[i-1],b=points[i];
      const piece=0.5*(a.torque_Nm+b.torque_Nm)*(b.degree-a.degree)*Math.PI/180;
      if(i<=36) out+=piece; else back+=piece;
    }
    return {out_J:out,return_J:back,cycle_J:out+back};
  }
  return {h_mm:plan.h_mm,step_deg:plan.step_deg,material_phase_spacing_deg:plan.material_phase_spacing_deg,source:plan.inputs,aligned_rows:73,angle_controls:'0 to 180 to 0 at common material orientation. Row alignment includes both the angle and its outgoing or return history.',peak_definition:'Largest absolute measured value across all 73 rows of each independent history. Signed values and attaining row are retained. Near ties on the zero-amplitude plateau can attain their peak on opposite legs.',C0_mm:{H150:H[0].C_mm,D150:D[0].C_mm},peak_measurements:peaks,largest_measured_normalized_amplitude_difference:amplitudeGap,trapezoidal_work:{H150:work(H),D150:work(D)},scope:'Observed geometry response at the same nominal physical thickness, material law, and prescribed orientation. All comparisons are based on the existing separately equilibrated five-degree histories, sampled quadrature-site extrema and source checks.'};
}

const root=dirname(dirname(fileURLToPath(import.meta.url)));
const read=path=>readFileSync(join(root,path),'utf8');
const digest=s=>createHash('sha256').update(s,'utf8').digest('hex');
const plan=JSON.parse(read('parameters/H_D_73_measured_phase_controls_at_equal_thickness_4f20805d.json'));
const result=compare(plan,read,digest);
writeFileSync(join(root,plan.result),JSON.stringify(result,null,2)+'\n');
