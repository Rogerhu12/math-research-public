'use strict';
// Read only the scientific stdout and the completed same-run position chain.
function summarize(rows,chain){
 const start=chain.starting;
 if(!Array.isArray(start)||start.length!==3||start[0]!==chain.target||!chain.full_metric_lsmr||
    !chain.full_matched_grids||!chain.common_inward||!chain.marked_energies)throw Error('Expected a seven-grid, fixed-target full Cartesian solve');
 const levels=[],selections=[];
 let parent=start[1],current=null;
 const finite=Number.isFinite;
 function counts(ray){
  const failures=Object.entries(ray.violations).filter(([,x])=>!finite(x)||x>0).map(([k])=>k);
  return {factor:ray.factor,peak:ray.peak,K:ray.K,W:ray.W,at:ray.at,K_at:ray.K_at,violations:failures};
 }
 for(const row of rows){
  if(row.stage==='actual_full_space_nonlinear_metric_proposals'){
   if(row.parent!==parent||row.target!==chain.target||!row.audit?.length)throw Error('The raw physical ray belongs to another parent');
   const rays=row.audit.map(z=>{
    if(z.material_shape?.[0]!==352||z.material_shape?.[1]!==128||z.physical_shape?.[0]!==175||z.physical_shape?.[1]!==278||
       z.true_ray?.length!==8||z.true_ray[0].factor!==0||!z.true_ray.every(x=>finite(x.peak)&&finite(x.K)&&finite(x.W)))throw Error('Incomplete original nonlinear ray');
    const before=z.true_ray[0],eligible=z.true_ray.slice(1).filter(x=>x.peak<before.peak&&Math.max(...Object.values(x.violations))===0&&x.K<=Math.max(8.615,before.K-.000015));
    eligible.sort((a,b)=>a.peak-b.peak);
    if((eligible[0]?.factor??0)!==z.prescreened_factor)throw Error('Raw prescreened physical factor changed');
    const raw=z.true_ray.slice(1).reduce((a,b)=>a.peak<=b.peak?a:b);
    return {power:z.peak_power,pass_index:z.pass_index,original:before.peak,linear_weighted:z.linear_weighted,original_weighted:z.original_weighted,
            augmented_residual:z.relative_augmented_residual,linear_peak:z.linear_peak,quadratic_peak:z.quadratic_peak,amplitude_ratio:z.amplitude_ratio,
            lowest_raw:counts(raw),prescreened:eligible.length?counts(eligible[0]):null};
   });
   current={parent,source:row.source,rays,constrained_trials:0,constrained_acceptances:0,nonempty_rejections:0,limiting:{}};
   levels.push(current);
  }
  if(row.stage==='true_common_inward_trial_gates'){
   if(!current||row.parent!==parent||row.target!==chain.target)throw Error('A constrained trial changed its physical base');
   current.constrained_trials++;
   if(row.accepted_alpha!==null)current.constrained_acceptances++;
   if(row.rejected?.length){
    current.nonempty_rejections++;
    // Classify the last actually rejected scale, independently of the raw ray.
    const z=row.rejected.at(-1),k=new Set();
    for(const i of z.integral_indices??[])k.add('integral-'+i);
    for(const grid of z.failed_grids??[]){
     if(grid.peak_excess>=0)k.add('spectral');
     if(grid.curvature_excess>0)k.add('curvature');
     if(grid.geometry_violation)k.add('geometry');
    }
    for(const key of k)current.limiting[key]=(current.limiting[key]??0)+1;
   }
  }
  if(row.stage==='selected_true_peak_stress_successor'){
   const expected=chain.accepted[selections.length];
   if(!current||current.parent!==parent||!expected||row.parent!==parent||row.target!==chain.target||
      row.field!==expected.field||row.coefficient!==expected.coefficient||row.receipt!==expected.receipt||
      row.peaks?.length!==6||!row.peaks.every(finite)||!finite(row.seventh_grid?.gram))throw Error('Independent final physical archive does not match the completed chain');
   parent=row.field;
   current.selected={field:row.field,coefficient:row.coefficient,six_peak:Math.max(...row.peaks),seventh_peak:row.seventh_grid.gram,final_scale:row.factor};
   selections.push(row.field);
  }
 }
 if(!levels.length||selections.length!==chain.accepted.length||parent!==chain.fields.at(-1))throw Error('Incomplete physical stdout or wrong completed chain');
 const last=levels.at(-1),best=last.rays.filter(r=>r.prescreened).sort((a,b)=>a.prescreened.peak/a.original-b.prescreened.peak/b.original)[0];
 return {schema:'actual-physical-ray-and-constrained-step-summary-v1',target:chain.target,origin:start[1],field:parent,
  accepted:selections.length,levels,last_raw:best?{before:best.original,after:best.prescreened.peak,factor:best.prescreened.factor,K:best.prescreened.K}:null,
  last_constrained_limiting:last.limiting};
}
if(typeof module!=='undefined')module.exports={summarize};
if(typeof require!=='undefined'&&require.main===module){
 const fs=require('node:fs'),crypto=require('node:crypto');
 const [log,file,output]=process.argv.slice(2);if(!file)throw Error('Usage: scientific-stdout.log complete-stress-continuation.json [GITHUB_OUTPUT]');
 const rows=[];for(const l of fs.readFileSync(log,'utf8').split(/\r?\n/)){const i=l.indexOf('{');if(i<0)continue;try{const x=JSON.parse(l.slice(i));if(x.stage)rows.push(x)}catch{}}
 const cb=fs.readFileSync(file),answer=summarize(rows,JSON.parse(cb)),sha=b=>crypto.createHash('sha256').update(b).digest('hex');
 console.log(JSON.stringify({stage:'original_physical_ray_and_constrained_step_diagnostics',...answer,chain_sha256:sha(cb)}));
 if(output){
  const r=answer.last_raw,reason=Object.entries(answer.last_constrained_limiting).sort((a,b)=>b[1]-a[1]).map(([k,n])=>k+'='+n).join(',')||'none';
  fs.appendFileSync(output,'raw_ray='+(r?r.before.toPrecision(4)+' to '+r.after.toPrecision(4)+' at '+r.factor:'no prescreened decrease')+'\nlimited='+reason+'\n');
 }
}
