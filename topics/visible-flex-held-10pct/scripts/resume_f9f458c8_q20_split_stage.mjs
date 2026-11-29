/** Compare an original 32-step q20 shooting span to two independently updated half spans. */
import fs from 'node:fs';
import {createHash} from 'node:crypto';
function need(a,msg) { if(!a) throw Error(msg); }
function sha(x) { return createHash('sha256').update(x).digest('hex'); }
function mismatches(a,b) { need(a.length===b.length,'Incompatible lengths');return a.reduce((n,v,i)=>n+Number(!Object.is(v,b[i])),0); }
function shaRow(a) { return sha(Buffer.from(a.buffer,a.byteOffset,a.byteLength)); }
function norm(values,scale,M) {
  let i=0;for(let j=1;j<values.length;j++)if(Math.abs(values[j])>Math.abs(values[i]))i=j;
  return {weighted:Math.abs(values[i])/scale,row:i,physical_mode:2*(i%M+1),
    coefficient:i<M?'height':'momentum',unscaled:values[i],m46_momentum_signed:values[2*M-2]/scale};
}
export function splitStage(dn,states,ev,scales,delta,helpers,partition,previousFile) {
  const {dyadic,add,mul,magnitude}=helpers, [subdividePhysical,buildStableStageGraphs]=partition;
  const previousBytes=fs.readFileSync(previousFile);
  need(sha(previousBytes)==='9ce0ae121ae9ed9effcb679e9921fe109269069e55a34deea85cfd88ea7852fc','Different original finite-trial receipt');
  const previous=JSON.parse(previousBytes).finite_trial_replay.results;
  const n=14,c=dn.tail.cells[n],p=c.profiles[0],M=24,K=48,steps=32;
  need(dn.tail.parameters.modes===M && dn.tail.parameters.shootingParts===2 && dn.tail.parameters.steps===steps &&
    c.rawCell===0 && c.rawSegment===1 && c.portRatio===1 && c.profiles.length===1 &&
    (p.integrationBreakpoints??[]).every(v=>Number.isInteger(v*steps)), 'Different original span/cusp subdivision');
  const u=states[n+1], v=states[n], H=1/steps;
  function padded(row) { const s=new Float64Array(K+2);s.set(row);return s; }
  function integrate(row,start,stop) {
    let current=padded(row);
    for(let j=start;j<stop;j++) current=c.engine.rk4(current,p,j/steps,H);
    return current;
  }
  const signal=Symbol.for('held10.q20.complete.stage.midpoint');
  let midpoint, midpointJ, captureCount=0;
  globalThis[signal]=(index,count,state,tangent)=>{
    need(count===steps,'Unexpected variational radial grid');
    if(index===15){captureCount++;midpoint=state.slice();midpointJ=tangent.slice();}
  };
  let localFlow;
  try {
    localFlow=c.engine.flowStateWithJacobian(padded(u),c.profiles,{stepsPerSegment:steps});
  } finally { delete globalThis[signal]; }
  need(captureCount===1 && midpointJ.length===(K+2)*K,'Incomplete original midpoint variational return');
  const oldMid=integrate(u,0,16), composed=integrate(oldMid,16,32), once=integrate(u,0,32);
  const secondReset=integrate(oldMid.slice(0,K),16,32);
  const fullJ=Float64Array.from(localFlow.tangent.slice(0,K*K)), storedJ=ev.flows[n].J;
  const baseline={
    full_local_vs_global_operator_mismatch:mismatches(fullJ,storedJ),
    variational_midpoint_vs_residual_only_mismatch:mismatches(midpoint,oldMid),
    once_vs_half_composition_mismatch:mismatches(once,composed),
    full_state_vs_old_variational_mismatch:mismatches(once,localFlow.state),
    second_half_mean_reset_modal_mismatch:mismatches(once.slice(0,K),secondReset.slice(0,K)),
    original_global_residual_mismatch:mismatches(once.slice(0,K).map((x,j)=>x-v[j]),ev.residuals[n]),
    old_mean_height:once[K]+once[K+1],
    separated_mean_height:(oldMid[K]+oldMid[K+1])+(secondReset[K]+secondReset[K+1]),
    full_flow_state_sha256:shaRow(once),midpoint_state_sha256:shaRow(midpoint),
    full_J_sha256:shaRow(fullJ),first_half_J_sha256:shaRow(midpointJ)};
  need(Object.entries(baseline).filter(([k])=>k.endsWith('_mismatch')).every(([,count])=>count===0),
    'The local reproduction did not exactly reproduce both original half/full numerical operators: '+JSON.stringify(baseline));
  const midpointDirection=new Float64Array(K);
  let directionRound=0;
  for(let i=0;i<K;i++){
    let total=[0n,0],floating=0;
    for(let j=0;j<K;j++){
      const coeff=midpointJ[i*K+j],d=delta[n+1][j];
      floating+=coeff*d;total=add(total,mul(dyadic(coeff),dyadic(d)));
    }
    midpointDirection[i]=floating;
    directionRound=Math.max(directionRound,magnitude(add(total,dyadic(-floating)),scales[n]));
  }
  const old=dn.tail.parameters, more=subdividePhysical(dn.tail.physical,old.physicalDepth,4);
  const next=buildStableStageGraphs(dn.tail.physical,more,{modes:1,spacing:old.spacing,linearFar:old.linearFar,linearSteps:old.linearSteps});
  const newScale=[scales[0]];
  for(const g of next.gains)newScale.push(newScale.at(-1)/Math.abs(g[0]));
  const outer=2*n, middle=outer+1, inner=middle+1, a=more.cells[outer],b=more.cells[middle];
  need(a.rawCell===c.rawCell && b.rawCell===c.rawCell && a.rawSegment===c.rawSegment && b.rawSegment===c.rawSegment &&
    a.rawRight===c.rawRight && b.rawLeft===c.rawLeft && a.rawLeft===b.rawRight,'Half stages cover a different physical interval');
  const rows=[];
  for(const alpha of [1/8,1/16]){
    const pre=u.map((z,j)=>z+alpha*delta[n+1][j]), post=v.map((z,j)=>z+alpha*delta[n][j]);
    const m=midpoint.slice(0,K).map((z,j)=>z+alpha*midpointDirection[j]);
    const first=integrate(pre,0,16), last=integrate(first,16,32), directly=integrate(pre,0,32);
    const separate=integrate(m,16,32);
    const full=last.slice(0,K).map((z,j)=>z-post[j]), firstResidual=first.slice(0,K).map((z,j)=>z-m[j]);
    const secondResidual=separate.slice(0,K).map((z,j)=>z-post[j]);
    const fullDifference=full.map((z,j)=>z-(1-alpha)*ev.residuals[n][j]);
    const secondDifference=secondResidual.map((z,j)=>z-(1-alpha)*ev.residuals[n][j]);
    const oldRow=previous.find(x=>x.alpha===alpha);
    const reproduce=mismatches(last,directly);
    need(reproduce===0 && oldRow.nonlinear.node===n && full[oldRow.nonlinear.row]===oldRow.nonlinear.trial_residual,
      'Finite trial differs from the archived full original shooting span');
    const firstN=norm(firstResidual,newScale[middle],M),secondN=norm(secondResidual,newScale[outer],M);
    rows.push({alpha,full_composition_mismatch:reproduce,archived_peak_row_reproduced:true,full_original:norm(full,scales[n],M),
      full_difference_from_linear:norm(fullDifference,scales[n],M),first_half_from_deep:firstN,
      second_half_to_shallow:secondN,independent_half_pair_max:Math.max(firstN.weighted,secondN.weighted),
      first_half_in_original_units:norm(firstResidual,scales[n],M),
      second_half_linear_difference:norm(secondDifference,newScale[outer],M),
      original_full_mean_height:directly[K]+directly[K+1],
      independent_half_mean_height:(first[K]+first[K+1])+(separate[K]+separate[K+1])});
  }
  return {scope:'Independent midpoint updating on original stage 14 only; other shooting rows have not been solved.',
    stage:n,raw_cell:c.rawCell,raw_segment:c.rawSegment,raw_interval:[c.rawLeft,c.rawRight],raw_midpoint:a.rawLeft,
    modes:M,native_RK_steps:32,half_steps:[16,16],original_stage_scales:[scales[n],scales[n+1]],
    parts4_scales:[newScale[outer],newScale[middle],newScale[inner]],first_mode_scale_rebuilt:true,
    midpoint_direction_arithmetic:'Native binary64 row multiply; exact dyadic dot used to check its rounding.',
    midpoint_direction_roundoff_in_original_units:directionRound,local_module_sha256:sha(fs.readFileSync(new URL(import.meta.url))),
    baseline,rows,full_shooting_updates:0,bvp_accepted:false};
}
