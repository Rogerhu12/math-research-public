// Replay all 73792 true finite M32 equations at the exact saved iteration 12; perform no Newton step.
import fs from 'node:fs';import path from 'node:path';import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';import {pathToFileURL} from 'node:url';import {gzipSync,gunzipSync} from 'node:zlib';
const [recovered,dir,out]=process.argv.slice(2),sha=b=>createHash('sha256').update(b).digest('hex');
const bytes=fs.readFileSync(path.join(dir,'last-iteration.json.gz'));assert.equal(sha(bytes),'96dd1d1336f87eca41301eb384a91536e66ab1fd42e9599f93497383e592054f');
const rec=JSON.parse(gunzipSync(bytes)),cp=rec.checkpoint,cfg=JSON.parse(fs.readFileSync(path.join(dir,'config.json')));
const src=path.join(path.resolve(recovered),'bundle/topics/visible-flexible-closed-surface/scripts'),root=path.join(src,'../repro/source-root'),cache=path.join(root,'topics/large-amplitude-twist-flex/scripts');
process.env.VISIBLE_FLEX_SOURCE_ROOT=root;process.env.CLOSING_TAIL_CACHE=cache;const load=(p,f)=>import(pathToFileURL(path.join(p,f)));
const {createRecalibrationFactory}=await load(src,'q20-frequency-weighted.mjs'),
 {subdividePhysical,linearColumn,buildStableStageGraphs}=await load(src,'950f-tail-subdivision.mjs'),
 {createFastSplitFluxMomentumTailEngine}=await load(cache,'f6tail_fast_split_flux_engine.mjs'),{integrationGrid}=await load(cache,'f6tail_cusp_grid.mjs');
assert.equal(cfg.modes,32);assert.equal(cfg.steps,4);assert.equal(cp.states.length,1153);assert.equal(rec.iteration.iteration,12);
fs.mkdirSync(out,{recursive:false});const phys=createRecalibrationFactory(cfg).assemble(),stages=subdividePhysical(phys,cfg.depth,cfg.shootingParts),cells=stages.cells;
const far=buildStableStageGraphs(phys,{cells:[],rawDepth:cfg.depth},{modes:32,spacing:2,linearFar:cfg.linearFar,linearSteps:cfg.linearSteps}).graphs[0];
const N=cells.length,M=32,K=64,gains=[],scales=[];
let g=far[0];for(let i=N-1;i>=0;i--){const c=cells[i],f=linearColumn(c.profiles,c.mu,2,Math.max(8,Math.ceil(cfg.linearSteps/16)),[1,g]);gains[i]=f[0];g=f[1]/(c.portRatio*f[0]);}
const r0=cells[0].profiles.at(-1)(1).r,tgt=cp.cutHeight.map(x=>x/r0**4);
scales[0]=Math.max(...tgt.map(Math.abs));for(const v of gains)scales.push(scales.at(-1)/Math.abs(v));
const engines=new Map(),detail=[],rows=[],largest=[];let minA=Infinity,minD=Infinity,global=0,top=[];
function stageFlow(c,input,n){
 let e=engines.get(c.mu);if(!e){e=createFastSplitFluxMomentumTailEngine({modes:M,quadrature:384,spacing:2,mu:c.mu,orientation:1,projectionFloor:cfg.projectionFloor});engines.set(c.mu,e);}
 let y=Float64Array.from([...input,0,0]),loA=Infinity,loD=Infinity,rootMax=0,fall=0,normed=0;
 function field(s,p,x){const a=e.root(s,p,x);loA=Math.min(loA,a.e.minA);loD=Math.min(loD,a.e.minD);rootMax=Math.max(rootMax,a.err/a.scale);fall+=Number(!!a.roundoffFallback);return e.rhs(s,p,x,false,a);}
 const add=(v,b,h)=>Float64Array.from(v,(z,j)=>z+h*b[j]);
 for(const p of c.profiles){const G=(p.integrationBreakpoints??[]).length?integrationGrid(4,p.integrationBreakpoints):[0,.25,.5,.75,1];
  for(let k=0;k<G.length-1;k++){const x=G[k],h=G[k+1]-x,a=field(y,p,x),b=field(add(y,a,h/2),p,x+h/2),cc=field(add(y,b,h/2),p,x+h/2),d=field(add(y,cc,h),p,x+h);
   for(let j=0;j<y.length;j++)y[j]+=h*(a[j]+2*b[j]+2*cc[j]+d[j])/6;}}
 const residue=Array.from(y.slice(0,K),(x,j)=>(j<M?x:x/c.portRatio)-cp.states[n][j]);rows.push(residue);
 for(let j=0;j<K;j++){const v=residue[j]/scales[n],ab=Math.abs(v);normed=Math.max(normed,ab);
  if(ab>1e-9)largest.push({n,j,mode:2*(j%M+1),field:j<M?'height_Q':'connection_momentum',signed_scaled:v,raw:residue[j],value:cp.states[n][j],scale:scales[n],state_ulp_over_scale:2**(Math.floor(Math.log2(Math.abs(cp.states[n][j])))-52)/scales[n]});}
 detail.push({n,r_outer:c.profiles.at(-1)(1).r,r_inner:c.profiles[0](0).r,rawCell:c.rawCell,rawSegment:c.rawSegment,minA:loA,minD:loD,rootRelativePeak:rootMax,rootFallbacks:fall,norm:normed});
 minA=Math.min(minA,loA);minD=Math.min(minD,loD);global=Math.max(global,normed);
}
for(let n=0;n<N;n++)stageFlow(cells[n],cp.states[n+1],n);
const cut=cp.states[0].slice(0,M).map((v,j)=>v-tgt[j]),end=Array.from(far,(v,j)=>cp.states[N][j+M]-v*cp.states[N][j]);
global=Math.max(global,...cut.map(v=>Math.abs(v/scales[0])),...end.map(v=>Math.abs(v/scales[N])));
assert.equal(global,rec.iteration.norm);assert.equal(minA,rec.iteration.minA);assert.equal(minD,rec.iteration.minD);
largest.sort((a,b)=>Math.abs(b.signed_scaled)-Math.abs(a.signed_scaled));
const compressed=gzipSync(JSON.stringify({cut,rows,end,far:Array.from(far),scales,stages:detail})+'\n');fs.writeFileSync(path.join(out,'F-and-stages.json.gz'),compressed);
const stats={source_sha256:sha(bytes),iteration:12,rows:73792,norm:global,minA,minD,cutMax:Math.max(...cut.map(v=>Math.abs(v/scales[0]))),farMax:Math.max(...end.map(v=>Math.abs(v/scales[N]))),excursionsAbove1e9:largest.length,
  largest:largest.slice(0,24),worstStages:detail.toSorted((a,b)=>b.norm-a.norm).slice(0,15),lowestA:detail.toSorted((a,b)=>a.minA-b.minA).slice(0,4),rootRoundoffFallbacks:detail.reduce((a,v)=>a+v.rootFallbacks,0),
  complete_original_F_sha256:sha(compressed)};
fs.writeFileSync(path.join(out,'plateau.json'),JSON.stringify(stats,null,2)+'\n');console.log(JSON.stringify({...stats,largest:largest.slice(0,3),worstStages:stats.worstStages.slice(0,3),lowestA:stats.lowestA.slice(0,1)}));
