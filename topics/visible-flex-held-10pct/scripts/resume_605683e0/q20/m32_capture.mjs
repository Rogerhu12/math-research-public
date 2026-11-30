// Compile small literal original RK-stage snapshots for independent higher-precision arithmetic.
import fs from 'node:fs';import path from 'node:path';import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';import {gunzipSync,gzipSync} from 'node:zlib';
const [recovered,run,replay]=process.argv.slice(2),stats=JSON.parse(fs.readFileSync(path.join(replay,'plateau.json'))),
 F=JSON.parse(gunzipSync(fs.readFileSync(path.join(replay,'F-and-stages.json.gz')))),cfg=JSON.parse(fs.readFileSync(path.join(run,'config.json'))),
 cp=JSON.parse(gunzipSync(fs.readFileSync(path.join(run,'last-iteration.json.gz')))).checkpoint;
const src=path.join(path.resolve(recovered),'bundle/topics/visible-flexible-closed-surface/scripts'),root=path.join(src,'../repro/source-root'),cache=path.join(root,'topics/large-amplitude-twist-flex/scripts');
process.env.VISIBLE_FLEX_SOURCE_ROOT=root;process.env.CLOSING_TAIL_CACHE=cache;const load=(p,f)=>import(pathToFileURL(path.join(p,f)));
const {createRecalibrationFactory}=await load(src,'closing_weighted_tail.mjs'),{subdividePhysical}=await load(src,'950f-tail-subdivision.mjs'),
 {createFastSplitFluxMomentumTailEngine}=await load(cache,'f6tail_fast_split_flux_engine.mjs'),{integrationGrid}=await load(cache,'f6tail_cusp_grid.mjs');
const cells=subdividePhysical(createRecalibrationFactory(cfg).assemble(),cfg.depth,cfg.shootingParts).cells,M=32;
const stages=[...new Set([...stats.worstStages.slice(0,5),...stats.lowestA.slice(0,1)].map(v=>v.n))],points=[];
for(const n of stages){
 const c=cells[n],p=c.profiles[0],engine=createFastSplitFluxMomentumTailEngine({modes:M,spacing:2,quadrature:384,mu:c.mu,orientation:1,projectionFloor:cfg.projectionFloor});
 const grid=(p.integrationBreakpoints??[]).length?integrationGrid(4,p.integrationBreakpoints):[0,.25,.5,.75,1];
 const fields=Array.from({length:grid.length-1},(_,k)=>[grid[k],(grid[k]+grid[k+1])/2,grid[k+1]].map(x=>engine.geometry(p,x)));
 points.push({n,mu:c.mu,portRatio:c.portRatio,source:cp.states[n+1],target:cp.states[n],scale:F.scales[n],native_residue:F.rows[n],grid,fields});
}
const sq2=Math.sqrt(2),cs=[],sn=[];
for(let i=0;i<384;i++){const theta=2*Math.PI*i/384;cs.push([1,...Array.from({length:M},(_,j)=>sq2*Math.cos(2*(j+1)*theta))]);sn.push(Array.from({length:M},(_,j)=>sq2*Math.sin(2*(j+1)*theta)));}
fs.writeFileSync(path.join(replay,'top-physical.json.gz'),gzipSync(JSON.stringify({sq2,sq12:Math.sqrt(12),cs,sn,points})+'\n'));
