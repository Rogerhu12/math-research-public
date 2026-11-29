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

export function checkDirection(dn, zero, responseFile, iterationFile, output) {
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
  fs.writeFileSync(output, JSON.stringify(result,null,2)+'\n', {flag:'wx'});
  console.log(JSON.stringify(result));
}

function run() {
  const options = Object.fromEntries(['source-topic','response','iteration','output'].map(k=>[k,{type:'string'}]));
  const a = parseArgs({options}).values;
  if (Object.keys(options).some(k => !a[k])) throw Error('Require --source-topic --response --iteration --output');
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
  fs.writeFileSync(path.join(tmp,CORE),core.replace(hook,'return {solve,initial,evaluate,correction,scaleFor,cells,graphs,gains,physical,'));
  const w=fs.readFileSync(path.join(scripts,WORKER),'utf8'), end='let last=null,call=0,';
  insist(w.split(end).length===2,'Ambiguous original worker initialization');
  const branch=w.slice(0,w.indexOf(end))+'\nimport {checkDirection} from '+JSON.stringify(import.meta.url)+';\n'+
    'checkDirection(dn,zero,process.argv[3],process.argv[4],process.argv[5]);\n';
  fs.writeFileSync(path.join(tmp,WORKER),branch);
  const sourceRoot=path.join(source,'repro/source-root');
  const args=[path.join(tmp,WORKER),path.join(tmp,'config.json'),path.resolve(a.response),
              path.resolve(a.iteration),path.resolve(a.output)];
  const child=spawnSync(process.execPath,args,{stdio:'inherit',env:{...process.env,
    VISIBLE_FLEX_SOURCE_ROOT:sourceRoot, CLOSING_TAIL_CACHE:path.join(sourceRoot,'topics/large-amplitude-twist-flex/scripts'),
    VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND:'fourier', VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND:'tangent'}});
  if(child.error) throw child.error;
  if(child.status!==0) throw Error('Native full-row direction check failed: '+(child.signal??child.status));
}
if (process.argv[1] && pathToFileURL(path.resolve(process.argv[1])).href === import.meta.url) run();
