import {integratedC4Intervals} from './2026-12-06-e68bc6c3-R487-low-schur-balanced-c4-intervals.mjs';
import {certifyIntegratedC4Type} from './2026-12-06-e68bc6c3-R487-low-schur-balanced-c4-type.mjs';
import {priceIntegratedC4Strip} from './2026-12-06-e68bc6c3-R487-low-schur-balanced-c4-strip.mjs';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
export function observeCurrentBalancedChart(runtime,metricData,trial=runtime.makeTrial(),stripWidth='.045'){
 const {state,times}=runtime;
 if(state.warp!==.43||Math.abs(state.gamma)>1.5e-6||state.lambda_metric)throw Error('observer requires the R487 eta tube, no compact radius control, warp .43');
 const controls=integratedC4Intervals(state,times,trial),radii=supportMetricLadder(metricData,2048),type=certifyIntegratedC4Type(controls,times,radii),strip=priceIntegratedC4Strip(controls,times,radii,stripWidth);
 if(!(type.panels===times.length-1&&type.minW>0&&type.maxBtt<0&&type.lowDet>0))throw Error('continuous chart/type certificate failed '+JSON.stringify(type));
 return {schema:'R487-balanced-C4-continuous-type-and-strip-v1',degree:state.degree,numberOfNodes:times.length,eta:state.gamma,KW:state.lambda,compactMetricControl:state.lambda_metric??0,stripWidth,balanceMax:controls.balanceMax,type,strip,complexRealWLower:type.minW-strip.deltaW-1e-11,complexNegativeRealBttLower:-type.maxBtt-strip.deltaBtt-1e-11};
}
