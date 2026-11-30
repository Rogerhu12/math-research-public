// A single removable 48-vector joins two accepted same-metric nonlinear fields.
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {gzipSync,gunzipSync} from 'node:zlib';
const sha=b=>createHash('sha256').update(b).digest('hex');
function packet(file,pin){const b=fs.readFileSync(file);assert.equal(sha(b),pin);return JSON.parse(gunzipSync(b));}

export function run(dn,zero,cfg,outerFile,innerFile,work,budget,restart,rsSHA){
  const t=dn.tail,M=24,K=48,full=t.cells.length;
  const outer=packet(outerFile,process.env.Q20_OUTER_SHA),inside=packet(innerFile,process.env.Q20_INNER_SHA);
  const cp=inside.response.checkpoint,d=outer.depth,H=outer.H,ratio=Number(process.env.Q20_INNER_SCALE);
  assert.equal(full,1152);assert.equal(cfg.shootingParts,16);assert.equal(cfg.steps,4);assert.equal(cfg.solveTolerance,1e-9);
  assert.equal(outer.full_depth,full);assert.equal(outer.source_height_scale,1);assert.ok(Number.isInteger(d)&&d>0&&d<full);
  assert.deepEqual(outer.rawNode,t.rawNode.filter(n=>n<=d));assert.deepEqual(outer.rawStates,outer.rawNode.map(n=>outer.states[n]));
  assert.deepEqual(outer.graphAtInner,Array.from(t.graphs[d]));assert.equal(outer.states.length,d+1);assert.equal(cp.states.length,full+1);
  assert.deepEqual(cp.rawNode,t.rawNode);assert.deepEqual(cp.rawStates,cp.rawNode.map(n=>cp.states[n]));
  assert.deepEqual(cp.cutHeight,H.map(h=>ratio*h));assert.deepEqual(inside.request.height,cp.cutHeight);
  assert.ok(inside.response.converged&&inside.response.residual<1e-9&&outer.normalizedResidual<1e-9);
  const target=Float64Array.from(H,h=>h/zero.radius**4),scales=[Math.max(...target.map(Math.abs))];
  for(const g of t.gains)scales.push(scales.at(-1)/Math.abs(g[0]));
  const meta={attachment_stage:d,outer_sha:process.env.Q20_OUTER_SHA,inner_sha:process.env.Q20_INNER_SHA,inner_scale:ratio,
    full_height_scale:1,rows:(full+1)*K,original_far:true};
  const report=v=>{const s=JSON.stringify(v);fs.appendFileSync(path.join(work,'returns.jsonl'),s+'\n');console.log(s);};
  function save(name,v){const f=path.join(work,name),b=gzipSync(JSON.stringify(v)+'\n');fs.writeFileSync(f+'.tmp',b);fs.renameSync(f+'.tmp',f);return sha(b);}
  let states=outer.states.concat(cp.states.slice(d+1));assert.ok(states.every(v=>v.length===K&&v.every(Number.isFinite)));
  function blocks(ev){
    let cut=0,outside=0,link=0,suffix=0,far=0;
    for(let n=0;n<full;n++){
      const b=Math.max(...ev.residuals[n].map(v=>Math.abs(v)/scales[n]));
      if(n<d)outside=Math.max(outside,b);else if(n===d)link=b;else suffix=Math.max(suffix,b);
    }
    for(let j=0;j<M;j++){cut=Math.max(cut,Math.abs(states[0][j]-target[j])/scales[0]);far=Math.max(far,Math.abs(ev.end[j])/scales[full]);}
    const a={cut,outside,interface:link,suffix,far};assert.equal(Math.max(...Object.values(a)),ev.norm);return a;
  }
  const physical=t.evaluate(states.map(v=>Float64Array.from(v)),target,false,scales),b=blocks(physical);
  const source=Array.from(physical.residuals[d],v=>-v);assert.equal(source.length,K);assert.ok(source.some(v=>v!==0));
  assert.ok(Math.max(b.cut,b.outside,b.suffix,b.far)<1e-9);
  report({event:'original_unforced_splice',...meta,norm:physical.norm,blocks:b,full_48_interface:source});
  const shifted=(l,fn)=>t.withInterface(d,l===1?null:source.map(v=>(1-l)*v),fn);
  function slope(ev,y){
    const r=Array.from({length:full},()=>new Float64Array(K));r[d]=Float64Array.from(source,v=>-v);
    try{const v=t.correction({...ev,residuals:r,end:new Float64Array(M)},y,y[0].slice(0,M));
      return {vectors:v.delta,condition:v.maxChartCondition};}catch(e){return {vectors:null,error:String(e)};}
  }
  let level=0,step=1/64,expected;
  if(restart){
    const old=packet(restart,rsSHA);for(const k of Object.keys(meta))assert.equal(old[k],meta[k]);
    assert.deepEqual(old.H,H);assert.deepEqual(old.source,source);assert.equal(old.event,'accepted_full_interface');
    assert.ok(old.norm<1e-9&&old.level>=0&&old.level<1&&old.states.length===full+1);
    states=old.states;level=old.level;step=old.next_step;expected=old.norm;
  }
  const y=states.map(v=>Float64Array.from(v));let ev=shifted(level,()=>t.evaluate(y,target,true,scales));
  assert.ok(ev.norm<1e-9);if(expected!==undefined)assert.equal(ev.norm,expected);
  let tangent=slope(ev,y);
  function checkpoint(row,l,next){
    const fields={event:'accepted_full_interface',...meta,level:l,next_step:next,norm:row.norm,minA:row.minA,minD:row.minD,unforced:l===1,blocks:blocks(row)};
    const f='accepted-interface-'+l+'.json.gz',hash=save(f,{...fields,H,source,states});report({...fields,file:f,sha256:hash,condition:tangent.condition,predictor_issue:tangent.error});
  }
  if(!restart)checkpoint(ev,level,step);
  else report({event:'literal_complete_interface_restart',...meta,level,norm:ev.norm,sha256:rsSHA});
  ev=null;
  while(level<1){
    const test=Math.min(1,level+step),delta=test-level,guess=tangent.vectors?states.map((v,n)=>v.map((x,j)=>x+delta*tangent.vectors[n][j])):states;
    let sol,issue,nextTangent;
    try{
      sol=shifted(test,()=>t.solve(target,{initial:guess,tolerance:1e-9,maxIterations:budget,
        keepAnchor:(e,y1)=>{if(e.norm<1e-9)nextTangent=slope(e,y1);},
        progress:(r,ys)=>{if(ys&&r.iteration%4===0)save('latest-iteration.json.gz',{...meta,status:'unaccepted full iterate',level:test,previous:level,H,source,iteration:r,states:ys});},
        trialDiagnostic:r=>{if(r.kind!=='accepted')fs.appendFileSync(path.join(work,'trials.jsonl'),JSON.stringify({level:test,...r})+'\n');}}));
      if(!sol.converged)issue='Full stopping tolerance exceeded';
    }catch(e){issue=String(e);}
    if(issue){report({event:'rejected_full_interface',...meta,level:test,previous:level,issue,norm:sol?.normalizedResidual});step=delta/2;if(step<2**(-14))break;continue;}
    assert.ok(nextTangent);states=sol.states;tangent=nextTangent;level=test;step=Math.min(1-level,2*delta);
    const v=shifted(level,()=>t.evaluate(states.map(row=>Float64Array.from(row)),target,false,scales));
    assert.equal(v.norm,sol.normalizedResidual);checkpoint({...v,minA:sol.minA,minD:sol.minD},level,step);
  }
  if(level===1){
    const v=t.evaluate(states.map(row=>Float64Array.from(row)),target,true,scales);assert.ok(v.norm<1e-9);
    const f='unforced-original-seed.json.gz',hash=save(f,{...meta,H,states,norm:v.norm,blocks:blocks(v),minA:v.minA,minD:v.minD});
    report({event:'unforced_full_seed_for_independent_stock_DN',...meta,norm:v.norm,sha256:hash});
  }
  report({event:'interface_return',...meta,level,unforced_seed_found:level===1});
}
