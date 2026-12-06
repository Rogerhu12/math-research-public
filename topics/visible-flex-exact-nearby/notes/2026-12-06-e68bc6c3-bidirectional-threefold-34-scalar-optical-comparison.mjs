/** Reproduce both optical observations on the frozen 34-mode material scalar. */
import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {readScalarNodes} from './2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-nodes.mjs';
import {createFocusedPolarComputation} from './2026-12-06-e68bc6c3-amplitude-threefold-volterra-and-radial-scalar-kernel.mjs';
import {makeFrozenScalarTrial} from './2026-12-06-e68bc6c3-frozen-scalar-fourier-quintic-evaluator.mjs';
import {scalarOptics,phaseFromScalarOptics,centralTransportCosts} from './2026-12-06-e68bc6c3-centered-scalar-two-turn-optical-observer.mjs';

export async function observeFrozen34(angles=128,parts=angles===128?8:12) {
  const seed=JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-amplitude-focused-threefold-34-cos-seed.json',import.meta.url),'utf8'));
  const nodes=await readScalarNodes(), K=createFocusedPolarComputation({radialOrder:4,angularOrder:2,warp:.43});
  const lengths=K.mesh(seed.gamma,seed.c).R.map(row=>{
    const h=row.at(.5).dt;
    if(row.at(0).dt!==h||row.at(1).dt!==h)throw Error('The selected material row must have constant conformal speed.');
    return h;
  });
  const data={c:seed.c,gamma:seed.gamma,mode:3,angularDegree:128,constant:0,lengths,
    nodes:nodes.map(row=>[0,1,2].map(k=>row.map(a=>a[k])))};
  const trial=makeFrozenScalarTrial(K,data);
  const optical=scalarOptics(K,trial,{angles,parts,harmonics:angles/4,timeWindow:[4.665,6.24]});
  const fractions=angles===128?[.006,.002,.0008,.00025]:[.002,.0008,.00025];
  return {p:phaseFromScalarOptics(optical,fractions),physical:centralTransportCosts(optical)};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
  console.log(JSON.stringify(await observeFrozen34(Number(process.argv[2]||128)),null,2));
}
