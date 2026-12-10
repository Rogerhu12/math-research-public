import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
function examine(page){
  const ok=a=>{if(!a) throw Error("Different paired decisions or work record");};
  const terms=["membrane","bending","contact","spring"];
  function measurement(decision,norm) {
    const r=decision.observation;
    const {difference_Nmm:D,ordinary_difference_Nmm:Q,alpha:t,
           selection_parent_slope_Nmm:s}=r;
    const work=terms.map(k=>r[k+"_difference_Nmm"]);
    const scale=work.map(Math.abs).reduce((a,b)=>a+b);
    const sum=work.reduce((a,b)=>a+b);
    ok(D!==0 && Math.abs(sum-D)<=16*Number.EPSILON*scale && t>0 && s<0);
    const curvature=2*(D-t*s)/t**2;
    return {source:decision.member,alpha:t,length:norm*t,work_Nmm:work,paired_Nmm:D,
            ordinary_Nmm:Q,ordinary_minus_paired_Nmm:Q-D,relative_subtraction_difference:Math.abs(Q-D)/Math.abs(D),
            signed_step_slope_Nmm:s,armijo_threshold_Nmm:r.armijo_work_Nmm,
            eligible:r.armijo_eligible,selected:r.selected,projected_inf:r.projected_inf,
            cancellation_ratio:scale/Math.abs(D),local_quadratic_curvature_Nmm:curvature,
            curvature_per_squared_norm:curvature/norm**2,
            quadratic_minimizer_norm:curvature>0?-s*norm/curvature:null};
  }
  const samples=page.rows.map((row,i)=>{
    const n=row.choice.stored.actual_direction_norm;
    const [long,short]=row.trials;
    ok(row.iteration===12+i && n>0 && row.trials.length===2 &&
       long.source.done===2218 && long.alphas[0]===1 && long.alphas[1]===.5 &&
       short.alphas[1]*2===short.alphas[0]);
    const complete=long.decisions.map(v=>measurement(v,n));
    ok(complete.length===2 && complete.every(x=>!x.eligible && !x.selected && x.paired_Nmm>0));
    const lengths=complete.map(d=>d.quadratic_minimizer_norm);
    const estimates=short.alphas.map(t=>n*t);
    const results={iteration:row.iteration,direction:row.direction,norm:n,
             full_and_half:complete,shorter_physical_source:short.source.member,
             completed_short_tiles:short.source.done,short_alphas:short.alphas,
             shorter_lengths:estimates,shorter_measurements:null,
             posthoc_long_ray_minimizing_lengths:lengths};
    if(short.decisions){
      const d=short.decisions.map(v=>measurement(v,n));
      ok(short.source.done===2218 && d.length===2 && d[0].selected && !d[1].selected &&
         d.every(q=>q.eligible) && d[0].paired_Nmm<d[1].paired_Nmm);
      const gap=d[1].paired_Nmm-d[0].paired_Nmm;
      const discrepancy=d.reduce((v,q)=>v+Math.abs(q.ordinary_minus_paired_Nmm),0);
      results.shorter_measurements=d;
      results.observed_selection_gap_Nmm=gap;
      results.sum_of_absolute_subtraction_differences_Nmm=discrepancy;
      results.subtraction_did_not_invert_the_recorded_order=d[0].ordinary_Nmm<d[1].ordinary_Nmm;
      results.discrepancy_over_gap=discrepancy/gap;
    } else {
      ok(i===2 && short.source.done===1540 && short.source.remaining===678);
    }
    return results;
  });
  return {schema:"q151-saved-295-work-arithmetic-v1",terms,
       samples,scope:"Same existing work, two arithmetic comparisons. No new force, minimizer or acceptance.",
       old_decisions_unchanged:true};
}
const file=["results/runs/48516460140/extension-1-read-H020-original-spline-values-after-607/output/H020_paired_paired_search_0008.json",69739,"cba8c68513dd4682c73feb85f65aa2641e0f2b26ac3dd907614dbd29a49e6e09"];
const bytes=readFileSync(file[0]);
if(bytes.length!==file[1] || createHash("sha256").update(bytes).digest("hex")!==file[2]) throw Error("Original page SHA-256");
console.log(JSON.stringify({...examine(JSON.parse(bytes)),file},null,2));
