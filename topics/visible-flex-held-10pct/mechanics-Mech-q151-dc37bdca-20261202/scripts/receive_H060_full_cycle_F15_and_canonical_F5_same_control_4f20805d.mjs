/** Compare the measured five-degree histories, with full-phase values in the denominator. */
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

function compare(plan, read, hash) {
  const columns=['C_mm','total_J','membrane_J','bending_J','torque_Nm','membrane_peak_abs',
    'exterior_peak_abs','interior_peak_abs','maximum_surface_abs'];
  const legacyKeys=['C_mm','total_J','membrane_J','bending_J','torque_Nm','quadrature_mid_abs',
    'quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  function checked(ok, reason) {if (!ok) throw new Error(reason);}
  function rows(spec) {
    const src=read(spec.path);
    checked(hash(src)===spec.sha256,'Changed path '+spec.path);
    const lines=src.trimEnd().split(/\r?\n/);
    const keys=lines.shift().split(',');
    return lines.map(line=>{
      const row=line.split(',');
      checked(row.length===keys.length,'Invalid CSV');
      return Object.fromEntries(keys.map((k,i)=>[k,row[i]]));
    });
  }
  const old=rows(plan.legacy), fine=rows(plan.canonical);
  checked(old.length===74 && fine.length===73,'Incomplete cycle');
  const turnOut=old[36],turnBack=old[37];
  checked(turnOut.degree==='180' && turnBack.degree==='180' && turnOut.x_sha256===turnBack.x_sha256
    && legacyKeys.every(key=>Number(turnOut[key])===Number(turnBack[key])),'Old turn is not the same field');
  const categories={}, counts={}, detailed=['leg,degree,observable,F15,F5,absolute_difference,relative_to_abs_F5,passes_2pct'];
  for (const [i,f] of fine.entries()) {
    const angle=Number(f.degree),leg=i<=36?'out':'return', o=old[i<=36?i:i+1];
    checked(Number(f.index)===i && f.leg===leg && f.source_stationarity_both==='True'
      && angle===(i<=36?i:72-i)*5 && Number(o.degree)===angle && o.direction===(leg==='out'?'outgoing':'returning'),
    'Degree, leg, stationarity or order changed');
    const cat=angle===0||angle===180?'natural_controls':angle>=45&&angle<=135?'nearly_zero_amplitude':
      (angle>=25&&angle<=40)||(angle>=140&&angle<=155)?'other_positive_amplitude':'positive_near_natural_control';
    counts[cat]=(counts[cat]??0)+1;
    const stats=categories[cat]??={};
    for (const [j,k] of columns.entries()) {
      const x=Number(o[legacyKeys[j]]), y=Number(f[k]), diff=Math.abs(x-y), rel=y===0?null:diff/Math.abs(y);
      checked(Number.isFinite(x)&&Number.isFinite(y),'Missing ordinate');
      const pass=rel===null?x===y:rel<=.02;
      const a=stats[k]??={passed:0,total:0,undefined_relative:0,maximum_absolute:0,maximum_relative:null};
      a.total++;a.passed+=Number(pass);a.undefined_relative+=Number(rel===null);
      a.maximum_absolute=Math.max(a.maximum_absolute,diff);
      if(rel!==null && (a.maximum_relative===null || rel>a.maximum_relative)) {
        a.maximum_relative=rel; a.maximum_relative_at={degree:angle,leg,F15:x,F5:y};
      }
      detailed.push([leg,angle,k,x,y,diff,rel??'',pass].join(','));
    }
  }
  function peak(series, key) {
    const row=series.reduce((a,b)=>Math.abs(Number(a[key]))>=Math.abs(Number(b[key]))?a:b);
    return {leg:row.leg??row.direction,degree:Number(row.degree),signed_value:Number(row[key]),
      absolute_peak:Math.abs(Number(row[key]))};
  }
  function peakDifference(seriesA, keysA, seriesB, keysB) {
    return Object.fromEntries(columns.map((name,i)=>{
      const compared=peak(seriesA,keysA[i]), reference=peak(seriesB,keysB[i]);
      const relative=Math.abs(compared.absolute_peak-reference.absolute_peak)/reference.absolute_peak;
      return [name,{compared,reference,relative_to_abs_reference:relative,passes_2pct:relative<=.02}];
    }));
  }
  const half=rows(plan.fine_prefix).filter(x=>x.leg==='out');
  checked(half.length===73&&half.every((v,i)=>Number(v.index)===i&&Number(v.degree)===2.5*i
    &&v.source_stationarity_both==='True'),'Incomplete 2.5-degree outgoing leg');
  const peaks={five_degree_entire_cycle_legacy_vs_canonical:peakDifference(old,legacyKeys,fine,columns),
    canonical_loading_only_five_vs_2p5_degrees:peakDifference(fine.filter(v=>v.leg==='out'),columns,half,columns),
    fine_loading_source:plan.fine_prefix,
    definition:'Each maximum uses the absolute response across the measured set. Equal maxima may occur at more than one control on the zero-amplitude plateau.'};
  return {summary:{peaks,schema:'q151-H060-5deg-entire-cycle-legacy-versus-canonical-material-dictionaries',
    controls:73,quantities_per_control:9,comparisons:657,classification_by_original_controls:counts,statistics:categories,
    canonical_source:plan.canonical,legacy_source:plan.legacy,
    scope:'Same body, thickness, material control, 5-degree step and leg; compares the two relaxed states in their respective dictionaries. The duplicated original 180-degree turning state is counted once.'},
    csv:detailed.join('\n')+'\n'};
}

const base=dirname(dirname(fileURLToPath(import.meta.url))), read=p=>readFileSync(join(base,p),'utf8');
const hash=s=>createHash('sha256').update(s).digest('hex');
const p=JSON.parse(read('parameters/H060_full_cycle_F15_and_canonical_F5_same_control_4f20805d.json')), out=compare(p,read,hash);
writeFileSync(join(base,'results/source_receipts/H060_full_cycle_F15_and_canonical_F5_same_control_4f20805d.json'),JSON.stringify(out.summary,null,2)+'\n');
writeFileSync(join(base,'results/source_receipts/H060_full_cycle_F15_and_canonical_F5_same_control_4f20805d.csv'),out.csv);
