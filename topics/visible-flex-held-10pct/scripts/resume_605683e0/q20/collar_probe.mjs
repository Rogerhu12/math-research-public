// Advance the t=1 R129 Cauchy field inward on its own physical outer collar.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';
import {gunzipSync,gzipSync} from 'node:zlib';
import {guardedEngine} from './guarded_rk.mjs';
const [source,archive,cutFile,outDir,stepsArg='64',cellsArg='1',algorithm='native']=process.argv.slice(2);
assert.ok(['native','seeded'].includes(algorithm));
const rootReport={recovered:0,maxRecoveredRelative:0};
const steps=Number(stepsArg),cellLimit=Number(cellsArg);
assert.ok(Number.isInteger(steps)&&steps>=64&&Number.isInteger(cellLimit)&&cellLimit>=1&&cellLimit<=8);
assert.ok(!fs.existsSync(outDir));fs.mkdirSync(outDir);
const root=path.resolve(source,'repro/source-root'),srcScripts=path.join(root,'topics/large-amplitude-twist-flex/scripts');
process.env.VISIBLE_FLEX_SOURCE_ROOT=root;process.env.CLOSING_TAIL_CACHE=srcScripts;
const sha=b=>createHash('sha256').update(b).digest('hex');
const fileHash=p=>sha(fs.readFileSync(p));
const rows=[];
const t0=Date.now();
function event(data){const line=JSON.stringify({seconds:(Date.now()-t0)/1000,...data});fs.appendFileSync(path.join(outDir,'trace.jsonl'),line+'\n');console.log(line);}
const pkt=path.join(archive,'q20-actual-coupled/response_0005.json.gz');
assert.equal(fileHash(pkt),'8887bc66c742973ff65c2b98da80a60b7ff3d90cb8e9f6bc7f437d140c80d187');
const rec=JSON.parse(gunzipSync(fs.readFileSync(pkt))),cfg=rec.config;
const summary=path.join(archive,'q20-actual-coupled/summary.json'),trace=path.join(archive,'q20-H.json');
assert.equal(fileHash(summary),'f0daead26efb94eb7b6da739cbe5e24ce58adca393d9872a833f1e57754010ae');
assert.equal(fileHash(trace),'ea0b6c1f98184b6f3d6b24bc0471b3fa92e7ff356659fc37e01347888d8f05fc');
const cut=JSON.parse(fs.readFileSync(cutFile)).rows.original_worker;
const H=JSON.parse(fs.readFileSync(summary)).initial_worker_height,Hs=JSON.parse(fs.readFileSync(trace)).Hs;
const {createRecalibrationFactory}=await import(pathToFileURL(path.join(source,'scripts/closing_weighted_tail.mjs')));
const {createFastSplitFluxMomentumTailEngine}=await import(pathToFileURL(path.join(srcScripts,'f6tail_fast_split_flux_engine.mjs')));
const {withCuspAwareRK}=await import(pathToFileURL(path.join(srcScripts,'f6tail_cusp_grid.mjs')));
const physical=createRecalibrationFactory(cfg).assemble();
assert.equal(physical.parameters.epsilonScale,rec.response.checkpoint.parameters.epsilonScale);
event({event:'assembled',alpha:physical.stats.alpha,cutRadius:physical.cells[0].profiles.at(-1)(1).r});
const cell0=physical.cells[0];
function make(cell) {
  const base=withCuspAwareRK(createFastSplitFluxMomentumTailEngine({...cfg,mu:cell.mu}));
  return algorithm==='seeded'?guardedEngine(base,rootReport):base;
}
const e0=make(cell0),profile0=cell0.profiles.at(-1),g=e0.geometry(profile0,1);
const Q=Float64Array.from(H,x=>x/g.r**4);
const L=Float64Array.from({length:25},(_,i)=>i===0?cut.corrected_L0:
    (Math.sqrt(g.E)*Hs[i-1]-(2*i)**2*H[i-1]/g.r)/(g.w*Math.SQRT2));
const initialEval=e0.evaluateL(L,Q,g,true),state0=new Float64Array(50);state0.set(Q);
const f=physical.parameters.orientation*Math.sqrt(12)*cell0.mu/(Math.SQRT2*g.r**4*g.w2);
for(let j=0;j<24;j++)state0[24+j]=initialEval.moments[j+1]/f;
assert.equal(sha(Buffer.from(state0.buffer,24*8,24*8)),cut.inferred_momentum_digest);
function stats(e,y,p,x){
  const r=e.root(y,p,x),geom=r.g;
  const hs=y.slice(0,24).map(v=>geom.r**4*v);
  return {r:geom.r,minA:r.e.minA,minD:r.e.minD,minS:r.e.minS,relative_root:r.err/r.scale,
    height_l1:hs.reduce((s,v)=>s+Math.abs(v),0),height_2:hs[0],height_48:hs[23],
    mean_path_height:y[48]+y[49]};
}
function checkpoint(y,physicalIndex,segment,x,values) {
  const dst=path.join(outDir,'last-state.json.gz'),tmp=dst+'.tmp';
  fs.writeFileSync(tmp,gzipSync(JSON.stringify({state:Array.from(y),physicalIndex,segment,x,
    scope:'Inward finite Cauchy probe, no prescribed deep boundary condition.',steps,values})));
  fs.renameSync(tmp,dst);
}
let lastAccepted=null;
let state=state0,lowestA=Infinity,lowestD=Infinity,count=0,stop=null,maxForward=0;
const cutStats=stats(e0,state0,profile0,1);event({event:'r129_full_cut',...cutStats});checkpoint(state,0,8,1,cutStats);
for(let n=0;n<cellLimit&&!stop;n++){
  const cell=physical.cells[n],engine=n===0?e0:make(cell);
  if(n>0){const ratio=physical.cells[n-1].mu/cell.mu;for(let j=24;j<48;j++)state[j]*=ratio;}
  for(let j=cell.profiles.length-1;j>=0&&!stop;j--){
    const p=cell.profiles[j];
    for(let k=steps;k>0;k--){
      const x=k/steps,h=1/steps;let back,echo,jet,drift;
      try{
        back=engine.rk4(state,p,x,-h);
        jet=stats(engine,back,p,x-h);
      }catch(error){stop={kind:'backward-step',n,j,x,error:String(error)};break;}
      try{
        echo=engine.rk4(back,p,x-h,h);
        const scale=Math.max(1e-250,...state.slice(0,24).map(Math.abs));
        drift=Math.max(...echo.slice(0,48).map((v,i)=>Math.abs(v-state[i])))/scale;
      }catch(error){stop={kind:'forward-replay',n,j,x,error:String(error)};break;}
      state=back;count++;lowestA=Math.min(lowestA,jet.minA);lowestD=Math.min(lowestD,jet.minD);
      maxForward=Math.max(maxForward,drift);
      const row={n,j,x:x-h,...jet,forward_then_cut_units:drift};
      lastAccepted=row;
      if(count%8===0||k===1){rows.push(row);checkpoint(state,n,j,x-h,jet);}
      if(k===1||count<=4)event({event:'accepted_cauchy_step',count,...row});
      if(k===1){fs.writeFileSync(path.join(outDir,'cell'+n+'-segment'+j+'.json.gz'),gzipSync(JSON.stringify({state:Array.from(state),values:row})));const dest=path.join(outDir,'segments.jsonl');fs.appendFileSync(dest,JSON.stringify(row)+'\n');}
      if(k===2||k===1||jet.minA<.3||drift>1e-6)checkpoint(state,n,j,x-h,jet);
    }
  }
}
const report={scope:'Original full physical 24H plus fixed nonmean slopes, one scalar R129 cut correction; radial RK survey. No full DN claim.',
 source_artifact:15328869956,source_packet_sha256:fileHash(pkt),cut_receipt_sha256:fileHash(cutFile),
 steps,cellLimit,algorithm,rootReport,last_accepted:lastAccepted,inward_steps:count,minA_at_step_endpoints:lowestA,minD_at_step_endpoints:lowestD,
 max_one_step_return_48_components_in_local_height_scale:maxForward,last_recorded:rows.at(-1),stop};
fs.writeFileSync(path.join(outDir,'result.json'),JSON.stringify(report,null,2)+'\n');
event({event:'terminal',...report});
