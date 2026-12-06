import {readFileSync} from 'node:fs';
import {createFrozenMetric} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
import {makeScalarKWTimeJets} from './2026-12-06-e68bc6c3-scalar-frozen-kw-time-jets.mjs';
import {makeScalarBVP} from './2026-12-06-e68bc6c3-R487-scalar-bvp-kernel.mjs';
import {makeFixedTimeMetricMesh} from './2026-12-06-e68bc6c3-R487-scalar-fixed-time-and-polar-adapters.mjs';
import {makeDirectScalarTrial} from './2026-12-06-e68bc6c3-direct-mobius-scalar-trial.mjs';
import {fixedProblem} from './2026-12-06-e68bc6c3-R487-low-schur-field.mjs';
const get=n=>JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-'+n,import.meta.url)));
export function readScalarProblem(){
const state=get('R487-direct-scalar-first-receipt.json'), hd=get('R487-scalar-harmonic-coordinate-checkpoint.json'), dat=get('amplitude-frozen-conformal-metric-data.json'), z=Array.from({length:848},()=>new Float64Array(94));
for(const n of ['000','032','064']){
 const b=get('R487-direct-scalar-first-state-'+n+'.json'), cols=b.lastColumnExclusive-b.firstColumn, binary=Buffer.from(b.payload,'base64');
 for(let i=0;i<848;i++)for(let j=0;j<cols;j++)z[i][b.firstColumn+j]=binary.readDoubleLE(8*(i*cols+j));
}
const harmonics=Buffer.from(hd.HBinary64LE,'base64');
hd.H=Array.from({length:hd.HRows},(_,i)=>Array.from({length:hd.HCols},(_,j)=>harmonics.readDoubleLE(8*(i*hd.HCols+j))));
return fixedProblem({state,z,hd,dat,times:hd.time,makeScalarKWTimeJets,createFrozenMetric,makeScalarBVP,makeFixedTimeMetricMesh,makeDirectScalarTrial});

}
