import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {dirname,join} from 'node:path';
import {fileURLToPath} from 'node:url';

function compare(p, read, hash) {
  function requireValue(ok,message) {if(!ok) throw new Error(message);}
  function history(source) {
    const data=read(source.csv);
    requireValue(hash(data)===source.sha256,'Changed phase history '+source.csv);
    const lines=data.trimEnd().split(/\r?\n/), names=lines.shift().split(',');
    const rows=lines.map((line,index)=>{
      const fields=line.split(',');
      requireValue(fields.length===names.length,'Different phase table layout');
      const row=Object.fromEntries(names.map((key,i)=>[key,fields[i]]));
      requireValue(Number(row.index)===index && row.source_stationarity_both==='True','Unqualified source row');
      return row;
    });
    requireValue(rows.length===source.rows,'Changed measured prefix');
    return rows;
  }
  const quantities=['C_mm','total_J','membrane_J','bending_J','torque_Nm','membrane_peak_abs','exterior_peak_abs',
    'interior_peak_abs','maximum_surface_abs'];
  const H=history(p.H), D=history(p.D), number=(s,k)=>{
    const x=Number(s[k]);requireValue(s[k]!=='' && Number.isFinite(x),'Invalid numerical field '+k);return x;
  };
  const labels=['index','leg','degree','H_normalized_amplitude','D_normalized_amplitude','D_minus_H_percentage_points'];
  for(const k of quantities) labels.push('H_'+k,'D_'+k);
  const out=[labels.join(',')], intervals={}, Dreturn=[];
  const groups=['out_5_to_40','out_45_to_135','out_140_to_175','return_175_to_155'];
  for(const group of groups) intervals[group]={};
  const n=p.common_slots;
  requireValue(n===D.length && H.length>=n,'Incomplete paired history');
  for(let i=0;i<n;i++) {
    const a=H[i],b=D[i],deg=number(a,'degree');
    requireValue(a.leg===b.leg && deg===number(b,'degree') && deg===(i<=36?5*i:360-5*i)
      && a.leg===(i<=36?'out':'return'), 'Different chronological controls at '+i);
    const ha=number(a,'C_over_C0'),da=number(b,'C_over_C0'),dpp=100*(da-ha);
    const row=[i,a.leg,deg,ha,da,dpp];
    for(const k of quantities) row.push(number(a,k),number(b,k));
    out.push(row.join(','));
    const group=i===0||i===36?null:i<=8?groups[0]:i<=27?groups[1]:i<=35?groups[2]:groups[3];
    if(group) {
      const record=intervals[group], deltas={normalized_amplitude_percentage_points:dpp};
      for(const k of ['total_J','membrane_J','bending_J','maximum_surface_abs']) {
        const ref=number(a,k);requireValue(ref>0,'Nonpositive size-comparison reference');
        deltas[k+'_D_minus_H_pct']=100*(number(b,k)-ref)/ref;
      }
      for(const [k,delta] of Object.entries(deltas)) {
        if(!record[k]) record[k]={min:delta,max:delta};
        else {record[k].min=Math.min(record[k].min,delta);record[k].max=Math.max(record[k].max,delta);}
      }
    }
    if(b.leg==='return') {
      const same=D[deg/5];requireValue(same.leg==='out' && number(same,'degree')===deg,'Different return control');
      for(const k of quantities) {
        const ref=number(b,k), absolute=Math.abs(number(same,k)-ref);
        Dreturn.push({degree:deg,quantity:k,absolute_difference:absolute,
          relative_to_abs_return:ref===0?null:absolute/Math.abs(ref),passes:absolute<=.02*Math.abs(ref)});
      }
    }
  }
  const worst=Dreturn.filter(q=>q.relative_to_abs_return!==null)
    .sort((a,b)=>b.relative_to_abs_return-a.relative_to_abs_return)[0];
  const turn=Object.fromEntries([['H',H[36]],['D',D[36]]].map(([key,row])=>[key,
    Object.fromEntries(['C_mm','C_over_C0','total_J','membrane_J','bending_J','torque_Nm','maximum_surface_abs']
      .map(k=>[k,number(row,k)]))]));
  return {summary:{geometry:p.geometry,step_deg:p.step_deg,source_H:p.H,source_D:p.D,
    common_control_count:n,intervals,turnaround_180:turn,
    D_same_angle_retracing:{paired_controls:Dreturn.length/quantities.length,quantity_pairs:Dreturn.length,
      pass_count:Dreturn.filter(q=>q.passes).length,largest_finite_relative:worst},
    units:'Amplitude difference in percentage points of own natural amplitudes; D minus H percentages use H as denominator.',
    scope:'Body size is a physical variable. The two-percent comparison here applies only to D retracing its own loaded controls. At natural and near-natural turns raw quantities are given.'},
    csv:out.join('\n')+'\n'};
}

const root=dirname(dirname(fileURLToPath(import.meta.url)));
const read=path=>readFileSync(join(root,path),'utf8');
const hash=s=>createHash('sha256').update(s).digest('hex');
const plan=JSON.parse(read('parameters/receive_H_D_actual_phase5_same_thickness_shared_out180_return155_4f20805d.json'));
const result=compare(plan,read,hash);
const base=join(root,'results/source_receipts/H_D_actual_phase5_same_thickness_shared_out180_return155_4f20805d');
writeFileSync(base+'.csv',result.csv);
writeFileSync(base+'.json',JSON.stringify(result.summary,null,2)+'\n');
