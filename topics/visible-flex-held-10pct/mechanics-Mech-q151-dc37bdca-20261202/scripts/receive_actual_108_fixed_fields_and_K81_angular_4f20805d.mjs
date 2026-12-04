#!/usr/bin/env node
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';

function aggregate(sources, read) {
  const result = {};
  for (const source of sources) {
    if (source.accepted) {
      const old=JSON.parse(read(source.accepted)), obs=old.observation;
      if (!old.source.producer.endsWith('/'+source.archive_id+'/'+source.archive_sha256) ||
          old.source.source_commit!==source.source_sha || obs.fields!==obs.points.length) throw Error('Earlier signed determination');
      result[source.label]={accepted_receipt:source.accepted.path, fields:obs.fields,
        stationary:obs.passing_full_256_stationarity, signed_csv_sha256:obs.signed_field_csv_sha256,
        displacement_space_or_stability_verified:obs.displacement_space_or_deformed_stability_verified};
      continue;
    }
    if (source.result) {
      const d = JSON.parse(read(source.result));
      if (d.K!==81 || d.M!==5 || d.h_mm!==.01 || d.angle_deg!==90 || !d.held_pair_difference) throw Error('Wrong fixed wall');
      result[source.label] = {h_mm:d.h_mm, K:d.K, M:d.M,
        barrier:d.held_pair_difference, physical_fields:Object.fromEntries(Object.entries(d.points).map(([name,v])=>[name,{
          x_sha256:v.actual_x_sha256, complete_first_order:v.composite256.fixed_section_and_released_C_first_order,
          even_projected_inf:v.even128.section_inf, combined_projected_inf:v.composite256.section_inf,
          combined_C_force_N:v.composite256.signed_C_force_N, angular_changes:v.observable_changes
        }])), new_equilibria:d.new_equilibria, new_spectra:d.new_spectra};
      continue;
    }
    const d=JSON.parse(read(source.summary)), csv=read(source.csv);
    if (source.csv.sha256!==d.fields_csv_sha256 || csv.includes('"')) throw Error('Different numeric path table');
    const lines=csv.trim().split(/\r?\n/).map(line=>line.split(','));
    const names=lines.shift();
    if (lines.length!==d.points || lines.some(row=>row.length!==names.length)) throw Error('Incomplete path table');
    const rows=lines.map(row=>Object.fromEntries(names.map((key,i)=>[key,row[i]])));
    if (new Set(rows.map(r=>r.point)).size!==d.points ||
        rows.filter(r=>r.combined_stationary==='True').length!==d.passing_combined_stationarity) throw Error('Wrong stationary field count');
    const comparisons={};
    for (const [name, official] of Object.entries(d.numerical_comparisons)) {
      const values=rows.map(row=>({point:row.point, coarse:Number(row[name+'_128']),
        fine:Number(row[name+'_256']), difference:Number(row[name+'_absdiff'])}));
      const nonzero=values.filter(v=>v.fine!==0);
      const fails=nonzero.filter(v=>v.difference>.02*Math.abs(v.fine));
      const worst=Math.max(0,...nonzero.map(v=>v.difference/Math.abs(v.fine)));
      if (official.fine_nonzero!==nonzero.length || official.passed_2pct!==nonzero.length-fails.length ||
          Math.abs(worst-official.maximum_relative_to_abs_256)>1e-12*Math.max(1,worst) ||
          values.some(v=>Math.abs(Math.abs(v.fine-v.coarse)-v.difference)>1e-14*Math.max(1,v.difference))) throw Error('Changed metric '+name);
      comparisons[name]={checked_nonzero:nonzero.length,passed_2pct:official.passed_2pct,worst_relative:worst,
        unresolved:fails,zero_denominator_absolute_differences:official.zero_denominator_absolute_differences};
    }
    result[source.label]={contract:d.contract,points:d.points,stationary:d.passing_combined_stationarity,comparisons,
      new_equilibria:d.new_equilibria,new_deformed_hessians:d.new_deformed_hessians,
      displacement_space_measured:d.radial_displacement_space_convergence_measured};
  }
  return {sources,observations:result,scope:'Material azimuth sampling at the signed L2 or fixed-wall fields.'};
}

const [project,plan,output]=process.argv.slice(2);
if (!project || !plan || !output) throw Error('Usage: node receiver.mjs PROJECT PLAN OUTPUT');
const sources=JSON.parse(readFileSync(plan,'utf8')).sources;
const result=aggregate(sources, source=>{
  const raw=readFileSync(resolve(project,source.path));
  if(raw.length!==source.bytes || createHash('sha256').update(raw).digest('hex')!==source.sha256) throw Error(source.path);
  return raw.toString('utf8');
});
writeFileSync(output,JSON.stringify(result,null,2)+'\n');
