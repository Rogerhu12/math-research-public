import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {selectPhysicalDirections} from './2026-12-06-e68bc6c3-R487-low-schur-select-directions.mjs';

export function positiveControl(T, metric) {
 const x=(T+2.5)/2.45;
 if(x<=0 || x>=1) return [0,0];
 const denominator=x*(1-x), bump=Math.exp(4-1/denominator);
 if(!bump) return [0,0];
 const value=metric.w*metric.w*bump;
 return [value,value*(2*metric.u+(1-2*x)/(2.45*denominator*denominator))];
}

if(process.argv[1]?.endsWith('R487-material-phase-control-selection.mjs')){
 const [path,digest,dir]=process.argv.slice(2);
 selectPhysicalDirections(readVerifiedPhysicalCache(path,digest),dir,{additionalWeakControl:positiveControl});
}
