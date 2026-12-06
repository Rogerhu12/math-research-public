/* Replays the published 1923-node/46-mode sixth-order scalar state.
 * Sources, clocks and full state blocks are public, without a network step.
 * Values are numerical design data; neither finite convergence nor this C4
 * interpolation is an existence certificate. Run only a new requested
 * observation; do not rerun already successful interval certificates. */
import {createFrozenMetric} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
import {scalarPolarPort} from './2026-12-06-e68bc6c3-amplitude-full-threefold-scalar-polar-boundary.mjs';
import {mobiusCosineMatrix} from './2026-12-06-e68bc6c3-mobius-scalar-boundary-wrapper.mjs';
import {makeFixedTimeMetricMesh,makeCachedMobiusScalarBoundary} from './2026-12-06-e68bc6c3-R487-scalar-fixed-time-and-polar-adapters.mjs';
import {makeR487TimeJets} from './2026-12-06-e68bc6c3-R487-metric-time-jets.mjs';
import {makeScalarKWTimeJets} from './2026-12-06-e68bc6c3-scalar-frozen-kw-time-jets.mjs';
import {makeScalarBVP} from './2026-12-06-e68bc6c3-R487-scalar-sixth-order-bvp.mjs';
import {makeBalancedAccelerationTrial} from './2026-12-06-e68bc6c3-R487-balanced-acceleration-scalar-trial.mjs';

export function decodeBinary64LE(payload){
 const chars='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/',map=new Int16Array(128).fill(-1);
 for(let i=0;i<64;i++)map[chars.charCodeAt(i)]=i;
 const bytes=[];let acc=0,bits=0;
 for(const c of payload){if(c==='=')break;const v=map[c.charCodeAt(0)];if(v<0)continue;acc=(acc<<6)|v;bits+=6;if(bits>=8){bits-=8;bytes.push((acc>>bits)&255);}}
 if(bytes.length%8)throw Error('incomplete Float64 payload');
 const raw=Uint8Array.from(bytes),view=new DataView(raw.buffer);
 return Float64Array.from({length:bytes.length/8},(_,i)=>view.getFloat64(8*i,true));
}
export function decodeScalarStateBlocks(parts){
 const {rows,cols}=parts[0],Z=Array.from({length:rows},()=>new Float64Array(cols)),seen=new Uint8Array(cols);
 for(const b of parts){if(b.rows!==rows||b.cols!==cols||b.endianness!=='little')throw Error('incompatible state block');
  const x=decodeBinary64LE(b.payload),n=b.lastColumnExclusive-b.firstColumn;if(x.length!==rows*n)throw Error('state block size');
  for(let j=b.firstColumn;j<b.lastColumnExclusive;j++){if(seen[j]++)throw Error('overlapping state block');}
  for(let i=0;i<rows;i++)for(let j=0;j<n;j++)Z[i][b.firstColumn+j]=x[i*n+j];
 }
 if(seen.some(x=>x!==1))throw Error('missing state column');return Z;
}
export function decodeHarmonicCheckpoint(checkpoint){
 const x=decodeBinary64LE(checkpoint.HBinary64LE),{HRows,HCols}=checkpoint;
 if(x.length!==HRows*HCols)throw Error('harmonic block size');
 return {...checkpoint,H:Array.from({length:HRows},(_,i)=>x.slice(i*HCols,(i+1)*HCols))};
}
export function createR487SixthReplay(metricData,times,state,harmonic,normalization,options={}){
 const K=makeFixedTimeMetricMesh(createFrozenMetric,metricData,times,{lambdaMetric:state.lambda_metric??0,...options.metric}),
 cap=makeCachedMobiusScalarBoundary(scalarPolarPort,mobiusCosineMatrix,{degree:state.degree,warp:state.warp,physicalDegree:128,pad:5,jacobianLowBlock:8,volterraSteps:120,...options.cap}),
 kw=makeScalarKWTimeJets(harmonic,normalization,{smoothing:.002}),jetCache=new Map(),
 metricTimeJets=row=>{const eta=row.eta??state.gamma;let j=jetCache.get(eta);if(!j){j=makeR487TimeJets(metricData,{eta,lambda:state.lambda_metric??0,logBumpJet:options.logBumpJet});jetCache.set(eta,j);}return j.at(row.tau);},
 bvp=makeScalarBVP(K,state.cfg??{},3,state.degree,options.angles??201,{warp:state.warp,boundary:cap.boundary,boundaryParameter:cap.boundaryParameter,
  kwWeight:(row,theta)=>kw.weight(row.tau,theta),kwWeightJets:(row,theta)=>kw.timeJets(row.tau,theta),metricTimeJets});
 return {K,cap,kw,bvp,state,times,makeTrial:(s=state,o={})=>makeBalancedAccelerationTrial(K,bvp,s,{balanceInterval:[5.05,6.0],...o})};
}
export async function readR487SixthReplayInputs(readText,options={}){
 const read=async name=>JSON.parse(await readText('2026-12-06-e68bc6c3-'+name)),names=['000','024','048','072'];
 const [metricData,time,checkpoint,...parts]=await Promise.all([
 read('amplitude-frozen-conformal-metric-data.json'),read('R487-scalar-sixth-order-times.json'),read('R487-scalar-harmonic-coordinate-checkpoint.json'),
 ...names.map(n=>read('R487-scalar-sixth-first-state-'+n+'.json'))]);
 const times=Array.isArray(time)?time:time.times,harmonic=decodeHarmonicCheckpoint(checkpoint),
 state={degree:46,warp:.43,gamma:2.490905887275272e-6,eta:2.490905887275272e-6,lambda:-3.347188525411773e-7,lambda_metric:0,cfg:{},anchor:496,target:.11684735196900431,Z:decodeScalarStateBlocks(parts),...options.state};
 return createR487SixthReplay(metricData,times,state,harmonic,checkpoint.normalization,options);
}
