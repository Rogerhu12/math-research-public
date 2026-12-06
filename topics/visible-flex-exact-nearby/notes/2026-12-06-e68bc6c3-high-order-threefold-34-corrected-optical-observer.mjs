import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {readHighOrderScalarNodes} from './2026-12-06-e68bc6c3-high-order-threefold-34-scalar-nodes.mjs';
import {createFrozenMetric} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
import {createFocusedPolarComputation} from './2026-12-06-e68bc6c3-amplitude-threefold-volterra-and-radial-scalar-kernel.mjs';
import {makeFrozenScalarTrial} from './2026-12-06-e68bc6c3-frozen-scalar-fourier-quintic-evaluator.mjs';
import {scalarOptics,phaseFromScalarOptics,centralTransportCosts,fitScalarOpticalTable} from './2026-12-06-e68bc6c3-centered-scalar-two-turn-optical-observer.mjs';
import {metricPerturbedOpticalRows} from './2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-metric-control.mjs';
const load=async name=>JSON.parse(await readFile(new URL('./'+name,import.meta.url),'utf8'));
export async function highOrderOptics(angles=256){
 const [nodes,seed,metricData]=await Promise.all([readHighOrderScalarNodes(),load('2026-12-06-e68bc6c3-amplitude-high-order-threefold-34-part1.json'),load('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json')]);
 const exact=createFrozenMetric(metricData),kernel=createFocusedPolarComputation({radialOrder:6,angularOrder:4,warp:.43});
 const mesh=exact.wrapMesh(kernel.mesh(seed.gamma,seed.c)),R=mesh.R.map(row=>{
  const cache=new Map();
  return {...row,at(t){if(!cache.has(t))cache.set(t,row.at(t));return cache.get(t);}};
 });
 const K={mesh:()=>({...mesh,R})};
 const T=makeFrozenScalarTrial(K,{mode:3,angularDegree:128,constant:0,c:seed.c,gamma:seed.gamma,lengths:R.map(r=>r.dt),nodes:nodes.map(row=>[0,1,2].map(k=>row.map(v=>v[k])))});
 const opt=scalarOptics(K,T,{angles,parts:6,harmonics:angles/4,keepScalarJets:angles===256,timeWindow:[4.665,6.24]});
 const p=phaseFromScalarOptics(opt,[.002,.0008,.00025]),costs=centralTransportCosts(opt);
 if(angles!==256)return {p,costs,end:[exact.southJoin,exact.northJoin,exact.northW]};
 const shoot=[-.000103,-.0000875,-.00007,-.000045].map(lambda=>{
  const table=metricPerturbedOpticalRows(opt,lambda,5.482363676240343,.717374442700289);
  const s=fitScalarOpticalTable(table,angles,angles/4,true);
  return {lambda,omega:s.omega,maxF:s.maxF,defect:s.defect,minW:s.minW,maxB:s.maxB};
 });
 return {p,costs,shoot};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(await highOrderOptics(Number(process.argv[2]||256)),null,2));
