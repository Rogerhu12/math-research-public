import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';
import {parseArgs} from 'node:util';

const options=Object.fromEntries(['native','calibration','baseline','field','out'].map(k=>[k,{type:'string'}]));
const {values}=parseArgs({options});
for(const k of Object.keys(options))assert.ok(values[k],'Missing --'+k);
const src=path.resolve(values.native),out=path.resolve(values.out);
const cfg=JSON.parse(fs.readFileSync(values.baseline)),modes=cfg.modes;
const parent=JSON.parse(fs.readFileSync(values.field));
const hash=b=>createHash('sha256').update(b).digest('hex');
assert.equal(hash(fs.readFileSync(values.field)),'fa163ddacf11d37703d9bab3ffbcc5801a7d11e2e5ca1e363f4d2d9293c084c6');
assert.ok([48,64].includes(modes)&&parent.modes===24&&parent.actual_tail_requested===false);
assert.equal(parent.core_settings.gauge_design,.05084835774662057);
fs.mkdirSync(out);
const load=(dir,name)=>import(pathToFileURL(path.join(dir,'scripts',name)));
const sourceRoot=src+'/repro/source-root';
Object.assign(process.env,{VISIBLE_FLEX_SOURCE_ROOT:sourceRoot,CLOSING_TAIL_CACHE:sourceRoot+'/topics/large-amplitude-twist-flex/scripts',
  VISIBLE_FLEX_NATIVE_MANIFEST:src+'/native-manifest.json',
  VISIBLE_FLEX_NATIVE_MANIFEST_SHA256:hash(fs.readFileSync(src+'/native-manifest.json')),VISIBLE_FLEX_NATIVE_RUN_DIR:out+'/native-results'});
const grid=await import(pathToFileURL(sourceRoot+'/topics/large-amplitude-twist-flex/scripts/f6tail_cusp_grid.mjs'));
const {createRecalibrationFactory}=await load(path.resolve(values.calibration),'closing_weighted_tail.mjs');
const {subdividePhysical,buildStableStageGraphs}=await load(src,'950f-tail-subdivision.mjs');
const {createFastSplitFluxMomentumTailEngine}=await load(src,'periodic-quadrature/f6tail_fast_split_flux_engine.mjs');
const {createNativeBatchEvaluator,readNativeManifest}=await load(src,'native_batch_adapter.mjs');
const physical=createRecalibrationFactory(cfg).assemble();
const stages=subdividePhysical(physical,cfg.depth,cfg.shootingParts);
const {graphs,gains}=buildStableStageGraphs(physical,stages,{modes:24,spacing:cfg.spacing,linearFar:cfg.linearFar,linearSteps:cfg.linearSteps});
const cell=stages.cells[0],K=2*modes;
const initial=new Float64Array(K),qcut=physical.cells[0].profiles.at(-1)(1).r**4;
for(let j=0;j<24;j++){
  initial[j]=parent.raw_return.candidate_H[j]/qcut/gains[0][j];
  initial[modes+j]=initial[j]*graphs[1][j];
}
cell.engine=createFastSplitFluxMomentumTailEngine({modes,spacing:cfg.spacing,quadrature:cfg.quadrature,
  mu:cell.mu,orientation:cfg.orientation,projectionFloor:cfg.projectionFloor});
const ctx={cells:[cell],M:modes,spacing:cfg.spacing,quadrature:cfg.quadrature,steps:cfg.steps,
  projectionFloor:cfg.projectionFloor,orientation:cfg.orientation,cuspAwareFlow:cfg.cuspAwareFlow,physicalParameters:physical.parameters};
const backend=createNativeBatchEvaluator(ctx,readNativeManifest(),grid);
const states=[new Float64Array(K),initial], [f]=backend.evaluate(states,true),[v]=backend.evaluate(states,false);
const norm=a=>Math.max(...Array.from(a,Math.abs));
const columns=Array.from({length:K},(_,j)=>Math.max(...Array.from({length:K},(_,i)=>Math.abs(f.J[K*i+j]))));
const d=Array.from({length:K},(_,j)=>(j>=K-5||j<3?1:0)*Math.cos(j+1));
const tests=[];
for(const eps of [2**-23,2**-24,2**-25]){
  const plus=backend.evaluate([states[0],initial.map((x,j)=>x+eps*d[j])],false)[0];
  const minus=backend.evaluate([states[0],initial.map((x,j)=>x-eps*d[j])],false)[0];
  const actual=plus.out.map((x,i)=>(x-minus.out[i])/(2*eps));
  const analytic=f.out.map((_,i)=>d.reduce((y,x,j)=>y+x*f.J[K*i+j],0));
  const error=norm(actual.map((x,i)=>x-analytic[i]));
  tests.push({eps,error,scaled_error:error/Math.max(1,norm(analytic))});
}
const result={original_prefix_sha256:hash(fs.readFileSync(values.field)),parent_complete_DN:false,physical_stage:0,
  total_physical_stages:stages.cells.length,target_manifest_sha256:process.env.VISIBLE_FLEX_NATIVE_MANIFEST_SHA256,
  parent_original_modes:parent.modes,accepted_shooting_solution:false,modes,cols:K,rows:K,
  allColumnsNonzero:columns.every(x=>Number.isFinite(x)&&x>0),minColumn:Math.min(...columns),
  state_vs_variational:norm(f.out.map((x,i)=>x-v.out[i])),minA:f.minA,minD:f.minD,tests};
assert.ok(result.allColumnsNonzero && result.state_vs_variational===0 && result.minA>0 && result.minD>0);
assert.ok(tests.some(t=>t.scaled_error<1e-8));
fs.writeFileSync(path.join(out,'native-stage-result.json'),JSON.stringify(result,null,2)+'\n',{flag:'wx'});
