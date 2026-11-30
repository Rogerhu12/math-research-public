import fs from 'node:fs';
import path from 'node:path';
import {gzipSync,gunzipSync} from 'node:zlib';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';

const sha=b=>createHash('sha256').update(b).digest('hex');
export function runSpatial(dn,zero,cfg,H,limit,out,budget,restartFile,restartHash) {
  const t=dn.tail,M=24,K=48,full=t.cells.length,target=Float64Array.from(H,h=>h/zero.radius**4);
  assert.equal(cfg.modes,M);assert.equal(H.length,M);assert.equal(full,72*cfg.shootingParts);
  assert.ok(limit<=full&&limit>0);assert.equal(cfg.solveTolerance,1e-9);
  const signed=sha(Buffer.from(Float64Array.from(H).buffer));
  const receipt=path.join(out,'returns.jsonl');
  const writeEvent=v=>{const line=JSON.stringify(v);fs.appendFileSync(receipt,line+'\n');console.log(line);};
  const save=(name,data)=>{const file=path.join(out,name);fs.writeFileSync(file+'.tmp',gzipSync(JSON.stringify(data)+'\n'));fs.renameSync(file+'.tmp',file);};
  const scales=[Math.max(1e-250,...target.map(Math.abs))];
  for(const gain of t.gains)scales.push(scales.at(-1)/Math.abs(gain[0]));
  const extend=(previous,count)=>{
    const states=previous.map(v=>Array.from(v));
    if(!states.length){
      const first=Array(K);
      for(let i=0;i<M;i++){first[i]=target[i];first[M+i]=first[i]*t.graphs[0][i];}
      states.push(first);
    }
    while(states.length<=count){
      const n=states.length-1,from=states.at(-1),next=Array(K);
      for(let i=0;i<M;i++){
        next[i]=from[i]/t.gains[n][i];next[M+i]=next[i]*t.graphs[n+1][i];
      }
      states.push(next);
    }
    return states;
  };
  const useOffset=process.env.Q20_APPEND_OFFSET==='1';
  let attachFirst=process.env.Q20_ATTACH_FIRST==='1';
  let active=0,field=[],increment=1;
  if(restartFile){
    const bytes=fs.readFileSync(restartFile);assert.equal(sha(bytes),restartHash);
    const old=JSON.parse(gunzipSync(bytes));
    assert.deepEqual(old.H,H);assert.equal(old.H_sha256,signed);
    const depth=old.depth;
    assert.ok(Number.isInteger(depth)&&depth>=1&&depth<=limit&&old.full_depth===full);
    assert.equal(old.source_height_scale,1);assert.equal(old.normalizedResidual<1e-9,true);
    assert.deepEqual(old.graphAtInner,Array.from(t.graphs[depth]));
    assert.deepEqual(old.rawNode,t.rawNode.filter(i=>i<=depth));
    assert.deepEqual(old.rawStates,old.rawNode.map(i=>old.states[i]));
    assert.ok(old.states.length===depth+1&&old.states.every(r=>r.length===K&&r.every(Number.isFinite)));
    const exact=t.atPhysicalTruncation(depth,()=>t.evaluate(old.states.map(r=>Float64Array.from(r)),target,true,scales));
    assert.equal(exact.norm,old.normalizedResidual);
    active=depth;field=old.states;increment=Math.min(64,Math.max(1,2*(depth-old.source_depth)));
    writeEvent({event:'literal_accepted_spatial_restart',depth,rows:(depth+1)*K,norm:exact.norm,minA:exact.minA,minD:exact.minD,
      source_file_sha256:restartHash,short_full_height:1,original_field_depth:full});
  }
  if(attachFirst)increment=1;
  while(active<limit){
    const depth=Math.min(active+increment,limit),init=extend(field,depth);
    const event={source_depth:active,depth,source_height_scale:1,rows:(depth+1)*K,
      full_depth:full,terminal_original_boundary:depth===full,H_sha256:signed,
      raw_cell:t.cells[depth-1].rawCell,raw_segment:t.cells[depth-1].rawSegment,
      raw_left:t.cells[depth-1].rawLeft,physical_radius:t.cells[depth-1].profiles[0](0).r};
    let sol,lastIssue=null;
    const progress=(r,states)=>{
      const compressed={...event,...r,scope:'finite truncated Newton iteration'};
      fs.appendFileSync(path.join(out,'iterations.jsonl'),JSON.stringify(compressed)+'\n');
      if(states)save('last-iteration.json.gz',{...compressed,states,H});
    };
    const selectedOffset=attachFirst;attachFirst=false;
    if(selectedOffset)lastIssue='Explicit zero-span continuation selected';
    else try{
      sol=t.atPhysicalTruncation(depth,()=>t.solve(target,{initial:init,maxIterations:budget,tolerance:1e-9,progress,
        trialDiagnostic:r=>fs.appendFileSync(path.join(out,'trials.jsonl'),JSON.stringify({...event,...r})+'\n')}));
      if(!sol.converged)lastIssue='Full truncated residual exceeded the original threshold';
    }catch(error){lastIssue=String(error);}
    if(lastIssue){
      writeEvent({event:selectedOffset?'selected_spatial_offset':'failed_truncation',...event,failed:lastIssue,residual:sol?.normalizedResidual,history:sol?.history,inner_root_counts:globalThis.q20RootStats});
      if(sol)save('last-unaccepted.json.gz',{...event,H,states:sol.states,history:sol.history,normalizedResidual:sol.normalizedResidual});
      if(depth-active>1){increment=Math.max(1,Math.floor((depth-active)/2));continue;}
      if(!useOffset)break;
      const result=t.tryAttach(target,field,budget,writeEvent,(v,name)=>save(name??'last-offset-iteration.json.gz',{...v,H}));
      if(!result.solution){writeEvent({event:'incomplete_spatial_offset',depth,lambda:result.last,error:result.error});break;}
      sol=result.solution;
    }
    assert.equal(sol.states.length,depth+1);
    const native=t.atPhysicalTruncation(depth,()=>t.evaluate(sol.states.map(r=>Float64Array.from(r)),target,false,scales));
    const blocks={cut:0,inner_robin:0,shooting:0};
    for(let j=0;j<M;j++){
      blocks.cut=Math.max(blocks.cut,Math.abs(sol.states[0][j]-target[j])/scales[0]);
      blocks.inner_robin=Math.max(blocks.inner_robin,Math.abs(native.end[j])/scales[depth]);
    }
    for(let n=0;n<depth;n++)for(const r of native.residuals[n])blocks.shooting=Math.max(blocks.shooting,Math.abs(r)/scales[n]);
    assert.equal(Math.max(...Object.values(blocks)),native.norm);
    assert.equal(native.norm,sol.normalizedResidual);
    const jets=dn.cutJets(sol.states[0]);
    const accepted={event:'accepted_truncated_full_H',...event,normalizedResidual:native.norm,blocks,
      minA:sol.minA,minD:sol.minD,meanHeightToCut:sol.meanHeightToCut,cutJets:jets,iterations:sol.history.length,inner_root_counts:globalThis.q20RootStats};
    const rawNode=t.rawNode.filter(i=>i<=depth);
    const checkpoint={...event,H,states:sol.states,rawNode,rawStates:rawNode.map(i=>sol.states[i]),
      graphAtInner:Array.from(t.graphs[depth]),history:sol.history,cutJets:jets,normalizedResidual:native.norm,
      meanHeightToCut:sol.meanHeightToCut,blocks,minA:sol.minA,minD:sol.minD};
    const name='accepted-depth-'+String(depth).padStart(4,'0')+'.json.gz';
    save(name,checkpoint);accepted.file=name;accepted.sha256=sha(fs.readFileSync(path.join(out,name)));
    const slim={...accepted,cutJets:{meanSlope:jets.meanSlope,minLeading:jets.minLeading,minD:jets.minD}};
    writeEvent(slim);
    active=depth;field=sol.states;
    if(process.env.Q20_RETURN_AT_ACCEPTED&&active===Number(process.env.Q20_RETURN_AT_ACCEPTED))break;
    increment=Math.min(increment*2,Math.max(cfg.shootingParts,64));
  }
  const status={event:'spatial_depth_return',accepted_depth:active,full_depth:full,scale:1,all_original_far_rows:active===full,
    full_H:H,requested_limit:limit,original_gate:1e-9};
  fs.writeFileSync(path.join(out,'result.json'),JSON.stringify(status,null,2)+'\n');writeEvent(status);
}
