import {integratedC4Intervals} from './2026-12-06-e68bc6c3-R487-low-schur-balanced-c4-intervals.mjs';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
import {radialPositiveCapBounds} from './2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs';
import {priceFinalPolarTraces} from './2026-12-06-e68bc6c3-R487-low-port-complete-trace.mjs';

/** Verify the polar input chart, polar interface flux and two radial comparison bounds for the supplied balanced trial. */
export function certifyPolarSupersolutions(runtime,metricData,trial=runtime.makeTrial()) {
 const {state,times}=runtime;
 if(Math.abs(state.gamma)>1e-5||Math.abs(state.lambda_metric??0)>.000103||state.warp!==.43)throw Error('outside the R487 metric window');
 const polarTrace=priceFinalPolarTraces(state);
 for(const [side,end] of polarTrace.ends.entries()) {
  if(end.physicalMeanEnclosure[0]<2.20||end.physicalMeanEnclosure[1]>2.22||end.weightedUpper>(side?1.8e-8:8.4e-7))throw Error('polar input exceeds the comparison chart');
 }
 const radii=supportMetricLadder(metricData,2048),controls=integratedC4Intervals(state,times,trial),q=radialPositiveCapBounds(controls,times,radii,metricData,state.gamma);
 for(const side of q.sides) {
  const c=side.entireAssumingAbsFAtMostOneOver600.observedIntervals.conormal;
  if(c[0]<.06||c[1]>1.75)throw Error('interface coefficient outside declared bounds');
 }
 return {status:'Q128 all-angle and continuous-time cap comparison on one specified balanced scalar',degree:state.degree,nodes:times.length,eta:state.gamma,lambdaMetric:state.lambda_metric??0,lambdaKW:state.lambda,polarTrace,...q};
}
