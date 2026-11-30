// Open the signed native fields on the identical reduced multiple-shooting grid.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {gunzipSync} from 'node:zlib';
import {createHash} from 'node:crypto';

const smallHash='a6c648dbca397755103aeea5dd53e0e0642dda41d9ae501131589c4c55d2c5b4';
const largeHash='8887bc66c742973ff65c2b98da80a60b7ff3d90cb8e9f6bc7f437d140c80d187';
export const expectedResidual=2.2172477196960845e-9;

export function readOriginal(file,digest) {
  const bytes=fs.readFileSync(file);
  assert.equal(createHash('sha256').update(bytes).digest('hex'),digest);
  return JSON.parse(gunzipSync(bytes));
}

export function restart(dn,cfg) {
  const a=readOriginal(process.env.Q20_ORIGINAL_ACCEPTED,smallHash);
  const b=readOriginal(cfg.initialCheckpoint,largeHash);
  assert.equal(a.response.converged,true);
  assert.equal(a.response.residual,9.475638893490923e-10);
  assert.equal(b.response.converged,false);
  assert.equal(b.response.residual,expectedResidual);
  const now=JSON.parse(JSON.stringify(dn.tail.parameters));
  const runtimeKeys=['initialCheckpoint','maxIterations','traceFile','iterationCheckpointFile','trialDiagnosticFile','trialStatePrefix'];
  for(const record of [a,b]){
    const cp=record.response.checkpoint, old=cp.parameters;
    assert.equal(old.maxIterations,60);
    assert.equal(now.solveTolerance,1e-9);
    assert.equal(now.shootingParts,4);
    assert.equal(now.steps,16);
    assert.equal(now.modes,24);
    const scientific=p=>Object.fromEntries(Object.entries(p).filter(([k])=>!runtimeKeys.includes(k)));
    assert.deepEqual(scientific(old),scientific(now));
    assert.deepEqual(cp.rawNode,dn.tail.rawNode);
    assert.equal(cp.rawNode.length,9);
    assert.deepEqual(cp.rawStates,cp.rawNode.map(i=>cp.states[i]));
    assert.equal(cp.states.length,289);
    assert.ok(cp.states.every(r=>r.length===48&&r.every(Number.isFinite)));
    assert.deepEqual(cp.cutHeight,record.request.height);
  }
  return {accepted:a.response.checkpoint,terminal:b.response.checkpoint};
}

// The .003 state remains the accepted anchor until another complete request passes.
export function requestedStart(checkpoints,req,call) {
  const {accepted,terminal}=checkpoints;
  if(call===1){
    assert.deepEqual(req.height,terminal.cutHeight);
    return terminal.states;
  }
  // Between the two original requests, interpolate each physical shooting state.
  const s=(req.height[0]-accepted.cutHeight[0])/(terminal.cutHeight[0]-accepted.cutHeight[0]);
  if(s<=0||s>=1)return null;
  return accepted.states.map((row,i)=>row.map((v,j)=>v+s*(terminal.states[i][j]-v)));
}
