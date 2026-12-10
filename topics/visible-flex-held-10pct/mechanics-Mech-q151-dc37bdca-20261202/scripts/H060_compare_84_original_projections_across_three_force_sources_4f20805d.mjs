import {readFileSync} from 'node:fs'
function compare(a){
const ensure=(ok)=>{if(!ok)throw Error("inconsistent physical witness")},tol=2e-5
const rules=["g5t8192","g5t4096","g3t4096"]
ensure(a.integrations===0&&a.equilibria===0&&a.new_accepted_steps===0&&a.new_contact_evaluations===0&&a.full_M28_projection_recovered===false&&a.new_stationarity_decision===null&&a.columns.shape.join(",")==="4203,84")
const metrics={},differences=[]
function peak(v,start=0,stop=v.length){
ensure(v.length===84&&v.every(Number.isFinite))
let index=start
for(let j=start+1;j<stop;j++)if(Math.abs(v[j])>Math.abs(v[index]))index=j
return {index,value:v[index],max_abs:Math.abs(v[index])}}
for(let tag of rules){
let r=a.rules[tag],p=r.projection_checks,v=r.known84_values,m=r.dot_roundoff_estimate
ensure(r.x===a.physical_x&&r.d===a.travel&&r.operator===a.original_operator)
let P=peak(v,0,72),S=peak(v,72),A=peak(v.map((x,i)=>Math.abs(x)+m[i]))
ensure(P.max_abs===p.pressure_inf&&S.max_abs===p.phase_inf&&m.every(x=>Number.isFinite(x)&&x>=0)&&m.length===84)
let outside=v.flatMap((x,i)=>Math.abs(x)-p.original_infinity_norm>m[i]?[i]:[])
ensure(outside.join(",")===p.exceed_original_r_beyond_dot_allowance.join(","))
metrics[tag]={pressure:P,phase:S,max_estimated_dot_uncertainty:peak(m).max_abs,margin_for_84_after_dot_estimate:tol-A.max_abs,
published_4197_residual:p.original_infinity_norm,reported_minus_84:p.original_infinity_norm-Math.max(P.max_abs,S.max_abs),
outside_recorded_residual_after_allowance:outside,contact_scalars_match:r.signed_contact_scalars_equal_to_primary,
independent_contact_digest_available:p.historical_independent_contact_raw!==null,
primary_recheck:p.primary_84_observation?.within_dot_allowance??null}
}
for(let j=1;j<3;j++)for(let i=0;i<j;i++){
let x=a.rules[rules[j]],y=a.rules[rules[i]],v=x.known84_values.map((u,k)=>u-y.known84_values[k])
let bound=v.map((u,k)=>Math.abs(u)+x.dot_roundoff_estimate[k]+y.dot_roundoff_estimate[k])
differences.push({order:[rules[j],rules[i]],pressure:peak(v,0,72),phase:peak(v,72),
absolute_change_plus_both_dot_estimates:peak(bound).max_abs,ratio_to_2e_5:peak(bound).max_abs/tol})}
return {execution:a.execution,
old_column_ranges_zero_based_half_open:[[0,72],[72,84]],metrics,differences,
interpretation:"Only 84 surviving columns of 4197. The two secondary shell forces are combined with the common primary contact slice. The estimates are not certified bounds or an independent full projection; no new equilibrium decision."}
}
const src="results/runs/48540610219/extension-1-read-H060-three-original-4197-forces-and-84-saved-columns/output/H060_three_original_4197_forces_and_84_saved_projections.json"
const a=JSON.parse(readFileSync(src,'utf8')); if (a.execution.run_id!==48540610219) throw Error('Different integration rules')
console.log(JSON.stringify(compare(a),null,2))
