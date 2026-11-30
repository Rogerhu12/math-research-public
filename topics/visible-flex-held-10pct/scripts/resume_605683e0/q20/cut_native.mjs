// Evaluate the native finite momentum map on the original full cut jets alone.
import fs from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {gunzipSync} from 'node:zlib';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
const [source,archive,receipt]=process.argv.slice(2);
const root=path.resolve(source,'repro/source-root');
process.env.VISIBLE_FLEX_SOURCE_ROOT=root;
process.env.CLOSING_TAIL_CACHE=path.join(root,'topics/large-amplitude-twist-flex/scripts');
const url=p=>pathToFileURL(p).href;
const hash=p=>createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const packet=path.join(archive,'q20-actual-coupled/response_0005.json.gz');
assert.equal(hash(packet),'8887bc66c742973ff65c2b98da80a60b7ff3d90cb8e9f6bc7f437d140c80d187');
const original=JSON.parse(gunzipSync(fs.readFileSync(packet)));
const summary=path.join(archive,'q20-actual-coupled/summary.json'),trace=path.join(archive,'q20-H.json');
assert.equal(hash(summary),'f0daead26efb94eb7b6da739cbe5e24ce58adca393d9872a833f1e57754010ae');
assert.equal(hash(trace),'ea0b6c1f98184b6f3d6b24bc0471b3fa92e7ff356659fc37e01347888d8f05fc');
const independent=JSON.parse(fs.readFileSync(trace)),saved=JSON.parse(fs.readFileSync(summary));
const zs=JSON.parse(fs.readFileSync(receipt)).cut.shared_mean_z_s_ss[1].display;
const {createRecalibrationFactory}=await import(url(path.join(source,'scripts/closing_weighted_tail.mjs')));
const {createMomentumTailEngine}=await import(url(path.join(root,'topics/large-amplitude-twist-flex/scripts/general_root_tail_momentum.mjs')));
const cfg=original.config,base=createRecalibrationFactory(cfg),cell=base.source.cells[0];
assert.equal(base.parameters.epsilonScale,original.response.checkpoint.parameters.epsilonScale);
// The preserved outer port uses the offset raw log-slope. Only r and logw
// enter the algebraic momentum map; no radial derivatives or flows are taken.
const raw=cell.profiles.at(-1)(1),profile=()=>({...raw,r:original.response.jets.radius});
const e=createMomentumTailEngine({...cfg,mu:cell.mu}),g=e.geometry(profile,1);
assert.equal(g.w,original.response.jets.backgroundSlope);
assert.equal(g.E,original.response.jets.E);
const rows={};
for(const [id,H] of Object.entries({original_worker:saved.initial_worker_height,unremeshed:independent.H.map(x=>-x)})){
  const Q=Float64Array.from(H,x=>x/g.r**4);
  const L=Float64Array.from({length:25},(_,i)=>{
    if(i===0)return Math.sqrt(g.E)*zs/g.w-1;
    const m=2*i;
    return (Math.sqrt(g.E)*independent.Hs[i-1]-m*m*H[i-1]/g.r)/(g.w*Math.SQRT2);
  });
  const ev=z=>{const a=L.slice();a[0]=z;return e.evaluateL(a,Q,g,true);};
  const uncorrected=ev(L[0]);
  let low=-.3,high=.3;
  assert.ok(ev(low).moments[0]<0&&ev(high).moments[0]>0);
  for(let k=0;k<64;k++){const mid=(low+high)/2;if(mid===low||mid===high)break;
    if(ev(mid).moments[0]>0)high=mid;else low=mid;}
  const best=Math.abs(ev(low).moments[0])<Math.abs(ev(high).moments[0])?low:high;
  const chosen=ev(best);
  // Reinsert all 24 nonzero momentum moments, then solve the actual 25x25 root.
  const state=new Float64Array(50);state.set(Q);
  const f=base.parameters.orientation*Math.sqrt(12)*cell.mu/(Math.SQRT2*g.r**4*g.w2);
  for(let j=0;j<24;j++)state[24+j]=chosen.moments[j+1]/f;
  const solved=e.root(state,profile,1);
  rows[id]={frozen_prefix_L0:L[0],native_mean_residual_before:uncorrected.moments[0],
    native_uncorrected_A:uncorrected.minA,native_uncorrected_D:uncorrected.minD,
    corrected_L0:best,corrected_minus_original_u_r:g.w*(best-L[0]),
    mean_residual_at_corrected_cut:chosen.moments[0],reinserted_native_rel_root:solved.err/solved.scale,
    reinserted_A:solved.e.minA,reinserted_D:solved.e.minD,reinserted_S:solved.e.minS,
    inferred_momentum_digest:createHash('sha256').update(Buffer.from(state.buffer,24*8,24*8)).digest('hex')};
}
console.log(JSON.stringify({scope:'Full t=1 physical cut, known 24 nonmean slopes, adjusted scalar mean; finite-M root; no propagated tail.',
  cut:{r:g.r,w:g.w,E:g.E},grid:{modes:24,quadrature:384},rows},null,2));
