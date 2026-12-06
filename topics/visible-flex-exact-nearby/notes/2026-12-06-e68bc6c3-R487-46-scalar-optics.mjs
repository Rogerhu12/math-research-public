import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {readScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';
import {createFrozenMetric} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
import {createFocusedPolarComputation} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-threefold-solver.mjs';
import {makeFrozenScalarTrial} from './2026-12-06-e68bc6c3-frozen-scalar-fourier-quintic-evaluator.mjs';
import {scalarOptics,fitScalarOpticalTable,phaseFromScalarOptics,centralTransportCosts} from './2026-12-06-e68bc6c3-centered-scalar-two-turn-optical-observer.mjs';
import {metricPerturbedOpticalRows} from './2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-metric-control.mjs';
const json=async n=>JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-'+n,import.meta.url),'utf8'));
export async function materialTrial(){
 const [nodes,seed,m]=await Promise.all([readScalarNodes(),json('amplitude-R487-threefold-46-part1.json'),json('amplitude-frozen-conformal-metric-data.json')]);
 const K=createFocusedPolarComputation({frozenMetric:createFrozenMetric(m),radialOrder:6,angularOrder:4,warp:.43});
 const rows=K.mesh(seed.gamma,seed.c).R,T=makeFrozenScalarTrial(K,{mode:3,angularDegree:128,constant:0,c:seed.c,gamma:seed.gamma,lengths:rows.map(r=>r.dt),nodes:nodes.map(row=>[0,1,2].map(k=>row.map(q=>q[k])))});
 return {K,T};
}
export async function observe(){
 const {K,T}=await materialTrial(),angles=256;
 const at=scalarOptics(K,T,{angles,parts:6,harmonics:64,keepScalarJets:true,timeWindow:[4.665,6.24]});
 const phase=phaseFromScalarOptics(at,[.002,.0008,.00025]),cost=centralTransportCosts(at),shoot=[];
 for(const lambda of [-.000103,-.000078,-.000045]){
  const table=metricPerturbedOpticalRows(at,lambda,5.482363676240343,.717374442700289);
  shoot.push({lambda,summary:fitScalarOpticalTable(table,angles,64,true)});
 }
 return {summary:at.summary,phase,cost,shoot};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(await observe(),null,2));
