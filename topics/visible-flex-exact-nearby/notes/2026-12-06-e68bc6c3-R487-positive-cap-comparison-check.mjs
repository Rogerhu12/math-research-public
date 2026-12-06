import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
import {integratedC4Intervals} from './2026-12-06-e68bc6c3-R487-low-schur-balanced-c4-intervals.mjs';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
import {radialPositiveCapBounds} from './2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs';
import {priceFinalPolarTraces} from './2026-12-06-e68bc6c3-R487-low-port-complete-trace.mjs';

function twoEndedControls(runtime){
 const packet=packBalancedJets(runtime),timeGrid=Array.from(new Set([...runtime.times,5.05,6])).sort((a,b)=>a-b);
 const envelope=row=>row.reduce((a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]]);
 function forEachPanel(callback){
  visitBalancedElements(packet,[],(i,l,r,element)=>{
   if(l!==timeGrid[i]||r!==timeGrid[i+1])throw Error('polar material clock mismatch');
   // This closed interior strip is strictly negative for the entire R487 parameter tube.
   if(l>=4.68&&r<=6.22)return;
   callback(i,{vals:element.v.map(envelope),vel:element.p.map(envelope),acc:element.q.map(envelope)});
  });
 }
 return {timeGrid,controls:{forEachPanel}};
}

/** Verify the polar input chart, polar interface flux and two radial comparison bounds for the supplied balanced trial. */
export function certifyPolarSupersolutions(runtime,metricData,trial=null) {
 const {state,times}=runtime;
 if(Math.abs(state.gamma)>1e-5||Math.abs(state.lambda_metric??0)>.000103||state.warp!==.43)throw Error('outside the R487 metric window');
 const polarTrace=priceFinalPolarTraces(state);
 for(const [side,end] of polarTrace.ends.entries()) {
  if(end.physicalMeanEnclosure[0]<2.20||end.physicalMeanEnclosure[1]>2.22||end.weightedUpper>(side?1.8e-8:8.4e-7))throw Error('polar input exceeds the comparison chart');
 }
 const twoEnded=state.degree>=64, pair=twoEnded?twoEndedControls(runtime):null,
  metric=twoEnded?physicalRadiusOracle(metricData,state.gamma,state.lambda_metric??0):null,
  radius=twoEnded?null:supportMetricLadder(metricData,2048),
  controls=twoEnded?pair.controls:integratedC4Intervals(state,times,trial??runtime.makeTrial()),
  q=radialPositiveCapBounds(controls,pair?.timeGrid??times,radius,metricData,state.gamma,metric);
 for(const side of q.sides) {
  const c=side.entireAssumingAbsFAtMostOneOver600.observedIntervals.conormal;
  if(c[0]<.06||c[1]>1.75)throw Error('interface coefficient outside declared bounds');
 }
 return {status:'Q128 all-angle and continuous-time cap comparison on one specified balanced scalar',degree:state.degree,nodes:times.length,eta:state.gamma,lambdaMetric:state.lambda_metric??0,lambdaKW:state.lambda,radialIntegration:twoEnded?'two endpoint Bernstein controls with exact central balance':'forward balanced interval integration',physicalRadius:metric?.receipt,polarTrace,...q};
}
