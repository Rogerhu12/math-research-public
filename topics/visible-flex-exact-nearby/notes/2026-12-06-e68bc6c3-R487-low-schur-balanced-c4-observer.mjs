import {integratedC4Intervals} from './2026-12-06-e68bc6c3-R487-low-schur-balanced-c4-intervals.mjs';
import {certifyIntegratedC4Type} from './2026-12-06-e68bc6c3-R487-low-schur-balanced-c4-type.mjs';
import {priceIntegratedC4Strip} from './2026-12-06-e68bc6c3-R487-low-schur-balanced-c4-strip.mjs';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
export function observeCurrentBalancedChart(runtime,metricData,trial=runtime.makeTrial(),stripWidth='.045',options={}){
 const {state,times}=runtime;
 const wide=options.metricFamily==='R487-wide-control';
 if(options.metricFamily&&!wide)throw Error('unknown R487 physical metric family');
 if(state.warp!==.43||!Number.isFinite(state.gamma)||!Number.isFinite(state.lambda_metric??0)||Math.abs(state.gamma)>(wide?1e-5:1.5e-6)||Math.abs(state.lambda_metric??0)>(wide?.000103:0))throw Error('state outside selected R487 metric rectangle');
 const controls=integratedC4Intervals(state,times,trial),radii=supportMetricLadder(metricData,2048),type=certifyIntegratedC4Type(controls,times,radii,wide),strip=priceIntegratedC4Strip(controls,times,radii,stripWidth,wide);
 if(!(type.panels===times.length-1&&type.minW>0&&type.maxBtt<0&&type.lowDet>0))throw Error('continuous chart/type certificate failed '+JSON.stringify(type));
 return {schema:'R487-balanced-C4-continuous-type-and-strip-v1',metricFamily:wide?'R487-wide-control':'original-narrow',degree:state.degree,numberOfNodes:times.length,eta:state.gamma,KW:state.lambda,compactMetricControl:state.lambda_metric??0,stripWidth,balanceMax:controls.balanceMax,type,strip,complexRealWLower:type.minW-strip.deltaW-1e-11,complexNegativeRealBttLower:-type.maxBtt-strip.deltaBtt-1e-11};
}
