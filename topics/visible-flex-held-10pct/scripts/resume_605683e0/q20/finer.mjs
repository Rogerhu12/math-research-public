// Retain every original node while reducing the propagation distance of one shooting residual.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {gzipSync,gunzipSync} from 'node:zlib';
import {createHash} from 'node:crypto';

function save(name,data) {
  const encoded=Buffer.from(JSON.stringify(data)+'\n');
  fs.writeFileSync(name,name.endsWith('.gz')?gzipSync(encoded):encoded,{flag:'wx'});
}
function numeric(v,n){return Array.isArray(v)&&v.length===n&&v.every(Number.isFinite);}
function fullResidual(dn,zero,states,height) {
  const target=Float64Array.from(height,x=>x/zero.radius**4);
  const scales=[Math.max(1e-250,...Array.from(target,Math.abs))];
  for(const g of dn.tail.gains)scales.push(scales.at(-1)/Math.abs(g[0]));
  const v=dn.tail.evaluate(states.map(r=>Float64Array.from(r)),target,false,scales);
  let max=0,worst;
  const take=(amount,which)=>{if(amount>max){max=amount;worst=which;}};
  for(let n=0;n<v.residuals.length;n++)
    for(let j=0;j<48;j++)take(Math.abs(v.residuals[n][j])/scales[n],{node:n,component:j,kind:'shooting'});
  for(let j=0;j<24;j++){
    take(Math.abs(states[0][j]-target[j])/scales[0],{component:j,kind:'cut'});
    take(Math.abs(v.end[j])/scales.at(-1),{component:j,kind:'far'});
  }
  assert.equal(max,v.norm);
  return {rows:states.length*48,norm:max,worst,mean:v.flows.reduce((s,f)=>s+f.meanHeight,0)};
}
function snapshot(dn,states,height) {
  return {parameters:dn.tail.parameters,rawNode:dn.tail.rawNode,rawStates:dn.tail.rawNode.map(i=>states[i]),
    states,cutHeight:height,scope:'Actual finite Fourier/finite-depth nonlinear shooting state'};
}
function matching(a,b) {
  const gridRuntime=new Set(['steps','shootingParts','depth','maxIterations','initialCheckpoint',
    'traceFile','trialDiagnosticFile','trialStatePrefix','iterationCheckpointFile']);
  const select=p=>Object.fromEntries(Object.entries(JSON.parse(JSON.stringify(p))).filter(([k])=>!gridRuntime.has(k)));
  assert.deepEqual(select(a),select(b));
}
export function run(dn,zero,cfg,mode,sourceFile,out,budget) {
  const bytes=fs.readFileSync(sourceFile);
  if(mode==='lift')assert.equal(createHash('sha256').update(bytes).digest('hex'),
    '8887bc66c742973ff65c2b98da80a60b7ff3d90cb8e9f6bc7f437d140c80d187');
  const archive=JSON.parse(gunzipSync(bytes)),cp=archive.response.checkpoint,old=cp.parameters;
  assert.deepEqual(cp.cutHeight,archive.request.height);
  matching(old,dn.tail.parameters);
  assert.equal(old.physicalDepth,8);assert.equal(old.modes,24);assert.equal(old.spacing,2);
  assert.equal(old.shootingParts*old.steps,64);
  assert.equal(cfg.shootingParts*cfg.steps,64);
  assert.equal(old.solveTolerance,1e-9);assert.equal(cfg.solveTolerance,1e-9);
  assert.equal(cp.rawNode.length,9);assert.deepEqual(cp.rawStates,cp.rawNode.map(i=>cp.states[i]));
  assert.ok(cp.states.every(r=>numeric(r,48)));
  const H=cp.cutHeight;
  if(mode==='contract'){
    const factor=old.shootingParts/cfg.shootingParts;
    assert.ok(Number.isInteger(factor)&&factor>=2);
    const coarse=cp.states.filter((_,i)=>i%factor===0);
    assert.deepEqual(cp.rawNode,dn.tail.rawNode.map(i=>i*factor));
    assert.deepEqual(cp.rawStates,dn.tail.rawNode.map(i=>coarse[i]));
    const result={event:'contracted_field_on_original_4x16',source_scales:old.shootingParts,contracted:fullResidual(dn,zero,coarse,H),
      fine_native_converged:archive.response.converged,fine_native_residual:archive.response.residual};
    save(path.join(out,'contracted.json'),result);console.log(JSON.stringify(result));return;
  }
  const factor=cfg.shootingParts/old.shootingParts;
  assert.equal(old.shootingParts,4);assert.ok(Number.isInteger(factor)&&factor>=2);
  assert.deepEqual(cp.rawNode.map(i=>i*factor),dn.tail.rawNode);
  const states=Array(dn.tail.cells.length+1);
  cp.states.forEach((v,n)=>{states[n*factor]=v;});
  let spans=0,interiorNodes=0;
  const cutMu=2**old.a;
  for(let n=0;n<cp.states.length-1;n++){
    const raw=Math.floor(n/36),segment=8-Math.floor(n%36/4),part=3-n%4;
    let y=new Float64Array(50);y.set(cp.states[n+1]);
    for(let j=factor-1;j>=0;j--){
      const idx=n*factor+j,c=dn.tail.cells[idx],newPart=(part+1)*factor-1-j;
      assert.equal(c.rawCell,raw);assert.equal(c.rawSegment,segment);assert.equal(c.rawLeft,newPart/cfg.shootingParts);
      assert.equal(c.rawRight,(newPart+1)/cfg.shootingParts);
      assert.equal(c.portRatio,segment===8&&c.rawRight===1?cutMu:1);assert.equal(c.profiles.length,1);
      ++spans;
      if(j===0)break;
      for(let k=0;k<cfg.steps;k++)y=c.engine.rk4(y,c.profiles[0],k/cfg.steps,1/cfg.steps);
      states[idx]=Array.from(y.slice(0,48));++interiorNodes;
    }
  }
  assert.deepEqual(cp.states,states.filter((_,i)=>i%factor===0));
  assert.deepEqual(cp.rawStates,dn.tail.rawNode.map(i=>states[i]));
  const transferred=fullResidual(dn,zero,states,H);
  const transfer={event:'complete_finer_initial',fine_parts:cfg.shootingParts,steps:cfg.steps,
    outer_nodes_retained:cp.states.length,interior_nodes:interiorNodes,physical_spans_checked:spans,
    source_norm:archive.response.residual,transferred,source_sha256:createHash('sha256').update(bytes).digest('hex')};
  save(path.join(out,'transfer.json'),transfer);
  console.log(JSON.stringify(transfer));
  const file=path.join(out,'iterations.jsonl');
  const sol=dn.solve(H,{initial:states,maxIterations:budget,tolerance:1e-9,jacobian:false,audit:false,
    trialDiagnostic:r=>fs.appendFileSync(path.join(out,'trials.jsonl'),JSON.stringify(r)+'\n'),
    progress:(r,field)=>{
      fs.appendFileSync(file,JSON.stringify(r)+'\n');
      if(!field)return;
      console.log(JSON.stringify({event:'finer_newton',...r}));
      const loc=path.join(out,'last-iteration.json.gz');
      fs.writeFileSync(loc+'.tmp',gzipSync(JSON.stringify({request:{height:H},config:cfg,
        response:{checkpoint:snapshot(dn,field,H),converged:false,residual:r.norm}})));
      fs.renameSync(loc+'.tmp',loc);
    }});
  const final={converged:sol.converged,residual:sol.normalizedResidual,jets:sol.jets,
    checkpoint:snapshot(dn,sol.states,H),history:sol.history,meanHeightToCut:sol.meanHeightToCut,
    minA:sol.minA,minD:sol.minD};
  save(path.join(out,'fine-response.json.gz'),{config:cfg,request:{height:H,jacobian:false,audit:false},response:final});
  const result={event:'finer_return',scale:.01,parts:cfg.shootingParts,steps:cfg.steps,converged:final.converged,
    residual:final.residual,minA:final.minA,minD:final.minD,meanHeightToCut:sol.meanHeightToCut,history:sol.history};
  save(path.join(out,'fine-summary.json'),result);console.log(JSON.stringify(result));
}
