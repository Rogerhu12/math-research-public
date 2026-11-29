#!/usr/bin/env node
/** Check one saved q20 shooting correction against every original linearized row. */
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import {createHash} from 'node:crypto';
import {spawnSync} from 'node:child_process';
import {pathToFileURL} from 'node:url';
import {parseArgs} from 'node:util';
import {gunzipSync} from 'node:zlib';

const WORKER = '78718-prefix-tail-tangent-fourier-worker.mjs';
const CORE = '78718-tail-tangent-core.mjs';
const SPLIT = '78718-tail-tangent-split.mjs';
const PINS = {
  [WORKER]: '36cf8235d42dfdb2477e6e709dfb721633ac39259b45aeadff2e13491e64864a',
  [CORE]: 'ac2fc99923962d1ee63257a3d118a1bccd25ed1aca64c4fd10460e675c3295b3',
  [SPLIT]: 'bacb4f2d57d75fa648ae880ef029152263052d6a15030154082732b8a89e1089'
};
const RESPONSE = 'd79cf52719adf6c1b1873d559f76f19e99c131c96fd34925b128b33878105205';
const ITERATION = '611eaa8b7d3f12e60f7e9fb189c36a9af630c7ce7683110e2a8f68bc782381f0';
function insist(ok, message) { if (!ok) throw Error(message); }
function hash(buffer) { return createHash('sha256').update(buffer).digest('hex'); }
function packet(file, digest) {
  const bytes = fs.readFileSync(file);
  insist(hash(bytes) === digest, 'Different original checkpoint: ' + file);
  return JSON.parse(gunzipSync(bytes));
}

const bits = new DataView(new ArrayBuffer(8));
function dyadic(x) {
  insist(Number.isFinite(x), 'Nonfinite binary64 entry in the original linear problem');
  if (x === 0) return [0n, 0];
  bits.setFloat64(0, x, false);
  const u = bits.getBigUint64(0, false);
  const exp = Number((u >> 52n) & 2047n);
  const mant = (u & ((1n << 52n) - 1n)) + (exp === 0 ? 0n : 1n << 52n);
  return [(u >> 63n) ? -mant : mant, exp === 0 ? -1074 : exp - 1075];
}
function add([a,e], [b,f]) {
  if (a === 0n) return [b,f];
  if (b === 0n) return [a,e];
  return e <= f ? [a + (b << BigInt(f-e)), e] : [(a << BigInt(e-f)) + b, f];
}
function mul([a,e], [b,f]) { return [a*b, e+f]; }
function magnitude([a,e], scale) {
  if (a === 0n) return 0;
  const abs = a < 0n ? -a : a;
  const [s,f] = dyadic(scale);
  insist(s > 0n, 'Nonpositive original shooting weight');
  const shift = Math.max(0, abs.toString(2).length - 53);
  return Number(abs >> BigInt(shift)) / Number(s) * 2 ** (e + shift - f);
}
function maxRow(previous, value, node, row) {
  return !previous || value > previous.norm ? {norm:value, node, row} : previous;
}
function defects(ev, states, target, scales, graphs, delta) {
  const M = target.length, K = 2*M, depth = ev.flows.length;
  let inlet = null, interior = null, deep = null;
  const d = delta.map(row => Array.from(row, dyadic));
  for (let j = 0; j < M; j++) {
    const defect = add(dyadic(states[0][j] - target[j]), d[0][j]);
    inlet = maxRow(inlet, magnitude(defect, scales[0]), 0, j);
  }
  for (let n = 0; n < depth; n++) {
    const J = ev.flows[n].J;
    insist(J.length === K*K, 'Incomplete variational flow');
    for (let i = 0; i < K; i++) {
      let v = add(dyadic(ev.residuals[n][i]), dyadic(-delta[n][i]));
      for (let j = 0; j < K; j++) v = add(v, mul(dyadic(J[i*K+j]), d[n+1][j]));
      interior = maxRow(interior, magnitude(v, scales[n]), n, i);
    }
  }
  for (let j = 0; j < M; j++) {
    let v = add(dyadic(ev.end[j]), d[depth][M+j]);
    v = add(v, mul(dyadic(-graphs[depth][j]), d[depth][j]));
    deep = maxRow(deep, magnitude(v, scales[depth]), depth, j);
  }
  const max = Math.max(inlet.norm, interior.norm, deep.norm);
  return {inlet, interior, deep, full_weighted_norm:max, fraction_of_original_base_norm:max/ev.norm};
}

function remainingRows(e, states, target) {
  const final = e.end, inlet = states[0].slice(0,target.length).map((v,j)=>v-target[j]);
  return [inlet, ...e.residuals, final];
}
function rowLocation(block, i, depth, M, spacing, cells) {
  const isCut = block === 0, isDeep = block === depth+1, cell = cells[block-1];
  return {kind:isCut?'inlet':isDeep?'deep':'shooting', node:isCut?0:isDeep?depth:block-1,
    raw_cell:cell?.rawCell, raw_segment:cell?.rawSegment, row:i, coefficient:(isDeep||i>=M)?'momentum':'height',
    physical_mode:spacing*(i%M+1)};
}
function stopComparison(rows, baseline) {
  const histogram={}, stage14Histogram={}, backtracks={}, stage14Backtracks={}, changed=[];
  let fallbacks=0, stage14Fallbacks=0, changedAll=0, changed14=0, max14=0, closest=Infinity, closest14=Infinity;
  for(let i=0;i<rows.length;i++){
    const r=rows[i], prior=baseline?.[i], h=String(r.iterations), pattern=r.steps.join(',')||'none';
    closest=Math.min(closest,Math.abs(8e-14-r.relative));
    histogram[h]=(histogram[h]??0)+1;
    backtracks[pattern]=(backtracks[pattern]??0)+1;
    if(r.fallback) fallbacks++;
    if(r.stage===14){
      stage14Histogram[h]=(stage14Histogram[h]??0)+1;
      stage14Backtracks[pattern]=(stage14Backtracks[pattern]??0)+1;
      if(r.fallback) stage14Fallbacks++;
      max14=Math.max(max14,r.relative);closest14=Math.min(closest14,Math.abs(8e-14-r.relative));
    }
    if(!prior) continue;
    insist(r.stage===prior.stage && r.local===prior.local && r.radius===prior.radius && r.x===prior.x,
      'Root observations no longer align on the same physical RK grid');
    if(r.iterations!==prior.iterations || r.fallback!==prior.fallback || pattern!==(prior.steps.join(',')||'none')){
      changedAll++;
      if(r.stage===14){
        changed14++;
        if(changed.length<16) changed.push({index:r.local,x:r.x,radius:r.radius,previous_steps:prior.steps,
          steps:r.steps,previous_fallback:prior.fallback,fallback:r.fallback,relative:r.relative});
      }
    }
  }
  if(baseline) insist(rows.length===baseline.length,'Different numbers of physical RK roots');
  return {returned_root_iteration_count:histogram,returned_step_exponents:backtracks,roundoff_fallbacks:fallbacks,
    stage14_iteration_count:stage14Histogram,stage14_step_exponents:stage14Backtracks,
    stage14_roundoff_fallbacks:stage14Fallbacks,stage14_max_returned_root_relative:max14,
    min_absolute_distance_to_original_convergence_threshold:closest,
    stage14_min_absolute_distance_to_original_convergence_threshold:closest14,
    changed_paths:baseline?changedAll:null,stage14_changed_paths:baseline?changed14:null,stage14_examples:changed};
}

function trialReplays(dn, base, states, target, scales, delta, savedNorm, rootStops) {
  const M=target.length, depth=states.length-1, rows0=remainingRows(base,states,target);
  const results=[];
  let residualOnlyBase, firstRootRows, previousRootRows;
  for (const alpha of [0,1,1/2,1/4,1/8,1/16,1/32]) {
    const current=alpha===0?states:states.map((v,n)=>Float64Array.from(v,(x,j)=>x+alpha*delta[n][j]));
    const guards={returned_rk_roots:0,minA:Infinity,minD:Infinity,minS:Infinity,max_root_relative:0};
    const observer=Symbol.for('held10.q20.returned.root');
    let currentStage=-1, localIndex=0;
    const rootRows=[];
    if(rootStops) globalThis[Symbol.for('held10.q20.stage')]=n=>{currentStage=n;localIndex=0;};
    globalThis[observer]=(a,d,s,relative,its,fallback,steps,radius,x)=>{
      if(rootStops){
        insist(currentStage>=0 && Array.isArray(steps) && steps.length===its,'Incomplete original root update history');
        rootRows.push({stage:currentStage,local:localIndex++,relative,iterations:its,fallback,steps,radius,x});
      }
      guards.returned_rk_roots++;
      guards.minA=Math.min(guards.minA,a); guards.minD=Math.min(guards.minD,d); guards.minS=Math.min(guards.minS,s);
      guards.max_root_relative=Math.max(guards.max_root_relative,relative);
    };
    let e,fail;
    try { e=dn.tail.evaluate(current,target,false,scales); } catch (err) {fail=err;}
    finally {delete globalThis[observer];delete globalThis[Symbol.for('held10.q20.stage')];}
    if(guards.returned_rk_roots===0) guards.minA=guards.minD=guards.minS=null;
    if(fail) {
      results.push({alpha,completed:false,guards,error:String(fail),stage:fail.tailStage,
        raw_cell:fail.tailRawCell,raw_segment:fail.tailRawSegment});
      continue;
    }
    insist(guards.returned_rk_roots>0,'Actual residual-only RK root observer did not fire');
    if(rootStops){
      guards.root_stops_vs_alpha_zero=stopComparison(rootRows,firstRootRows);
      if(previousRootRows) guards.changed_since_preceding_alpha=stopComparison(rootRows,previousRootRows);
      if(alpha===0) firstRootRows=rootRows;
      previousRootRows=rootRows;
    }
    const trialRows=remainingRows(e,current,target);
    if(alpha===0) residualOnlyBase=trialRows;
    const maxima={nonlinear:null,linear_prediction_difference:null,offset_corrected_difference:null};
    for(let b=0;b<trialRows.length;b++) for(let j=0;j<trialRows[b].length;j++){
      const v=trialRows[b][j], original=rows0[b][j], n=Math.max(0,b-1), scale=scales[n];
      const nonlinear=Math.abs(v)/scale;
      const difference=add(dyadic(v),mul(dyadic(alpha-1),dyadic(original)));
      const corrected=residualOnlyBase && add(add(dyadic(v),dyadic(-residualOnlyBase[b][j])),mul(dyadic(alpha),dyadic(original)));
      const values={nonlinear,linear_prediction_difference:magnitude(difference,scale),
        offset_corrected_difference:corrected?magnitude(corrected,scale):null};
      for(const [key,norm] of Object.entries(values)) if(norm!==null && (!maxima[key] || norm>maxima[key].norm)){
        maxima[key]={norm,...rowLocation(b,j,depth,M,dn.tail.parameters.spacing,dn.tail.cells),
          trial_residual:v, variational_base_residual:original, complete_trial_scale:scale};
      }
    }
    insist(maxima.nonlinear.norm===e.norm,'Reported full-node nonlinear maximum differs from the original');
    results.push({alpha,completed:true,guard_floor:dn.tail.parameters.projectionFloor,guards,
      original_trial_norm:e.norm,native_strict_descent:e.norm<base.norm,
      ideal_linear_inf:(1-alpha)*base.norm,...maxima,
      saved_post_norm_with_variational_flow:alpha===1/16?savedNorm:null});
  }
  return {scope:'Trials only. Base uses its original variational flow. Each trial uses the original residual-only RK call.',
    physical_inputs_unchanged:true,newton_updates:0,additional_jacobian_assemblies:0,results};
}

export function checkDirection(dn, zero, responseFile, iterationFile, output, includeTrials=false, rootStops=false) {
  const original = packet(responseFile, RESPONSE), saved = packet(iterationFile, ITERATION);
  const r = original.response, prior = saved.checkpoint, next = r.checkpoint;
  const hist = r.history.at(-1), M = original.config.modes, K = 2*M;
  insist(hist.iteration === 19 && hist.step === 1/16 && saved.iteration.iteration === hist.iteration &&
         saved.iteration.norm === hist.norm && saved.call === 1 && M === 24 &&
         r.converged === false && original.config.solveTolerance === 1e-9,
         'Different original q20 trial or Newton iteration');
  insist(JSON.stringify(prior.cutHeight) === JSON.stringify(next.cutHeight) &&
         JSON.stringify(next.cutHeight) === JSON.stringify(original.request.height),
         'Different original Dirichlet vectors');
  const states = prior.states.map(v => Float64Array.from(v)), post = next.states;
  const depth = dn.tail.cells.length;
  insist(depth === 144 && states.length === depth+1 && post.length === depth+1 &&
         states.every((v,i) => v.length === K && post[i].length === K),
         'Incomplete saved physical shooting field');
  const target = Float64Array.from(original.request.height, x => x / zero.radius**4);
  const scales = dn.tail.scaleFor(target);
  const ev = dn.tail.evaluate(states, target, true, scales);
  const cor = dn.tail.correction(ev, states, target);
  const observed = post.map((row,n) => row.map((v,j) => (v-states[n][j])/hist.step));
  let mismatches = 0, worst = null;
  for (let n=0; n<=depth; n++) for (let j=0; j<K; j++) {
    const replay = states[n][j] + hist.step*cor.delta[n][j];
    if (replay !== post[n][j]) mismatches++;
    worst = maxRow(worst, Math.abs(replay-post[n][j])/scales[n], n, j);
  }
  const result = {
    scope:'Original pre-update q20 full weighted linear residual. No nonlinear update or new DN result.',
    source_run:46270725167, response_sha256:RESPONSE, iteration_sha256:ITERATION,
    original_source_sha256:PINS, diagnostic_sha256:hash(fs.readFileSync(new URL(import.meta.url))),
    physical_cut_radius:zero.radius, base_iteration:hist.iteration, accepted_alpha:hist.step,
    recorded_pre_norm:hist.norm, replay_pre_norm:ev.norm, recorded_post_norm:r.residual,
    identical_pre_norm:ev.norm === hist.norm, original_chart_condition:hist.chartCondition,
    replay_chart_condition:cor.maxChartCondition, original_direction:defects(ev,states,target,scales,dn.tail.graphs,cor.delta),
    observed_rounded_increment:defects(ev,states,target,scales,dn.tail.graphs,observed),
    predicted_post_mismatching_entries:mismatches, predicted_post_weighted_error:worst,
    linear_rows:(depth+1)*K, interval_rows:depth*K, inlet_rows:M, deep_rows:M,
    arithmetic:'Exact signed dyadic multiply/accumulate for the saved binary64 Jacobian and direction. Only displayed normalizations round.',
    newton_updates:0, operator_assemblies:1
  };
  if(includeTrials) result.finite_trial_replay=trialReplays(dn,ev,states,target,scales,cor.delta,r.residual,rootStops);
  fs.writeFileSync(output, JSON.stringify(result,null,2)+'\n', {flag:'wx'});
  console.log(JSON.stringify(result));
}

function run() {
  const options = Object.fromEntries(['source-topic','response','iteration','output'].map(k=>[k,{type:'string'}]));
  const required=Object.keys(options);
  options.trials={type:'boolean',default:false};
  options['root-stops']={type:'boolean',default:false};
  const a = parseArgs({options}).values;
  if(a['root-stops']) a.trials=true;
  if (required.some(k => !a[k])) throw Error('Require --source-topic --response --iteration --output');
  const source = path.resolve(a['source-topic']), scripts=path.join(source,'scripts');
  const raw=packet(a.response, RESPONSE);
  packet(a.iteration, ITERATION);
  const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'held10-q20-jv-'));
  const cfg={...raw.config};
  for(const k of ['traceFile','trialDiagnosticFile','trialStatePrefix','iterationCheckpointFile','initialCheckpoint']) delete cfg[k];
  fs.writeFileSync(path.join(tmp,'config.json'), JSON.stringify(cfg));
  for(const [name,digest] of Object.entries(PINS)) {
    insist(hash(fs.readFileSync(path.join(scripts,name)))===digest, 'Original source differs: '+name);
  }
  for(const name of fs.readdirSync(scripts)) if(![WORKER,CORE,SPLIT].includes(name)) {
    fs.symlinkSync(path.join(scripts,name),path.join(tmp,name));
  }
  fs.copyFileSync(path.join(scripts,SPLIT),path.join(tmp,SPLIT));
  const core=fs.readFileSync(path.join(scripts,CORE),'utf8');
  const hook='return {solve,initial,evaluate,cells,graphs,gains,physical,';
  insist(core.split(hook).length===2,'Ambiguous private solver entry');
  let exposed=core.replace(hook,'return {solve,initial,evaluate,correction,scaleFor,cells,graphs,gains,physical,');
  if(a['root-stops']){
    const stage='function cellFlow(n,input,withJac){';
    insist(exposed.split(stage).length===2,'Ambiguous original stage');
    exposed=exposed.replace(stage,stage+"if(!withJac)globalThis[Symbol.for('held10.q20.stage')]?.(n);");
  }
  fs.writeFileSync(path.join(tmp,CORE),exposed);
  const w=fs.readFileSync(path.join(scripts,WORKER),'utf8'), end='let last=null,call=0,';
  insist(w.split(end).length===2,'Ambiguous original worker initialization');
  const branch=w.slice(0,w.indexOf(end))+'\nimport {checkDirection} from '+JSON.stringify(import.meta.url)+';\n'+
    'checkDirection(dn,zero,process.argv[3],process.argv[4],process.argv[5],process.argv[6]==="true",process.argv[7]==="true");\n';
  fs.writeFileSync(path.join(tmp,WORKER),branch);
  let sourceRoot=path.join(source,'repro/source-root');
  if(a.trials) {
    // Observe the A/D/S values already calculated by the original root and RK stages.
    const shadow=path.join(tmp,'physical-source-root');
    fs.cpSync(sourceRoot,shadow,{recursive:true});
    const flux=path.join(shadow,'topics/large-amplitude-twist-flex/scripts/f6tail_momentum_split_flux.mjs');
    const code=fs.readFileSync(flux,'utf8'), checkpoint='statistics.evaluations++;';
    insist(hash(Buffer.from(code))==='5d77ca058adb634547c91998002eeffb9de5395a9e1e130f7edd4fa65014f578' &&
      code.split(checkpoint).length===2,'Different original physical split-flux evaluation');
    let observe="if(!knownRoot)globalThis[Symbol.for('held10.q20.returned.root')]?.(rt.e.minA,rt.e.minD,rt.e.minS,rt.err/rt.scale);";
    if(a['root-stops']){
      const rootFile=path.join(path.dirname(flux),'general_root_tail_momentum.mjs');
      let original=fs.readFileSync(rootFile,'utf8');
      insist(hash(Buffer.from(original))==='182847f2ff1b27ff211364729c2969e4b417973efe0bba5977b2ef26e500528c',
        'Different physical momentum root source');
      const edits=[
        ['let last;\n  for(let it=0;it<30;it++){',
         'const seenSteps=globalThis[Symbol.for("held10.q20.stage")]?[]:null;let last;\n  for(let it=0;it<30;it++){'],
        ['last={L,e,g,err,scale,iterations:it};','last={L,e,g,err,scale,iterations:it,seenSteps};'],
        ['L=trial;accepted=true;break;','seenSteps?.push(k);L=trial;accepted=true;break;']
      ];
      for(const [before,after] of edits){
        insist(original.split(before).length===2,'Ambiguous momentum-root observation point');
        original=original.replace(before,after);
      }
      fs.writeFileSync(rootFile,original);
      observe=observe.replace('rt.err/rt.scale);','rt.err/rt.scale,rt.iterations,!!rt.roundoffFallback,rt.seenSteps,rt.g.r,x);');
    }
    fs.writeFileSync(flux,code.replace(checkpoint,observe+'\n'+checkpoint));
    sourceRoot=shadow;
  }
  const args=[path.join(tmp,WORKER),path.join(tmp,'config.json'),path.resolve(a.response),
              path.resolve(a.iteration),path.resolve(a.output),String(a.trials),String(a['root-stops'])];
  const child=spawnSync(process.execPath,args,{stdio:'inherit',env:{...process.env,
    VISIBLE_FLEX_SOURCE_ROOT:sourceRoot, CLOSING_TAIL_CACHE:path.join(sourceRoot,'topics/large-amplitude-twist-flex/scripts'),
    VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND:'fourier', VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND:'tangent'}});
  if(child.error) throw child.error;
  if(child.status!==0) throw Error('Native full-row direction check failed: '+(child.signal??child.status));
}
if (process.argv[1] && pathToFileURL(path.resolve(process.argv[1])).href === import.meta.url) run();
