// Regenerate the complete high-resolution linear graph of the fixed new metric.
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';
import {gzipSync,gunzipSync} from 'node:zlib';
import {PackedPointCache} from './packed_cache.mjs';
import {stableGraphs} from './new_metric_columns.mjs';

const [sourceArg,configArg,outputArg,physicalArg]=process.argv.slice(2);
const source=path.resolve(sourceArg),out=path.resolve(outputArg);
const config=JSON.parse(fs.readFileSync(configArg));
const hash=data=>createHash('sha256').update(data).digest('hex');
const cfgSHA=hash(fs.readFileSync(configArg));
const fresh=process.argv[6]==='fresh-low-curvature';
if(fresh && !(config.curvatureBound===2.65 && config.modes===24 && config.spacing===2 && config.depth===8 && config.linearFar===48 && config.linearSteps===2048 && config.valleyControls.length===160 && config.valleyControls.every(v=>v===0) && config.warpWeightLevels.every(row=>row.every(v=>v===1))))throw Error('Unexpected new screening metric');
if(!fresh && cfgSHA!=='6d838a020a439d130010569986af80a980550bc4781219ede80044fecc94fa9b')throw Error('Different fixed metric');
const scripts=path.join(source,'scripts'),repro=path.join(source,'repro/source-root');
process.env.VISIBLE_FLEX_SOURCE_ROOT=repro;
process.env.CLOSING_TAIL_CACHE=path.join(repro,'topics/large-amplitude-twist-flex/scripts');
const url=name=>pathToFileURL(path.join(scripts,name));
const {createRecalibrationFactory,idealModeGraph}=await import(physicalArg?pathToFileURL(path.resolve(physicalArg)):url('held10-605683e0-cone-domain-weights.mjs'));
const {buildStableStageGraphs,subdividePhysical}=await import(url('950f-tail-subdivision.mjs'));
const {loadClosingTailSource}=await import(url('closing_tail_sources.mjs'));
const {splitIntegrationInterval}=await loadClosingTailSource('f6tail_cusp_grid.mjs');
const touched=new Set(),oldSet=PackedPointCache.prototype.set;
PackedPointCache.prototype.set=function(x,v){touched.add(this);return oldSet.call(this,x,v);};
function release(){for(const c of touched){c.blocks.clear();c.irregular.clear();}touched.clear();}
fs.mkdirSync(out,{recursive:true});
function written(name,bytes){
  fs.writeFileSync(path.join(out,name+'.tmp'),bytes);
  fs.renameSync(path.join(out,name+'.tmp'),path.join(out,name));
  return hash(bytes);
}
const checkpointName='graph-checkpoint.json.gz';
function checkpoint(v){
  written(checkpointName,gzipSync(JSON.stringify({...v,cfgSHA})));global.gc?.();
  console.log(JSON.stringify({next:v.partial?v.stageNext:v.farNext,partial:!!v.partial,rss:process.memoryUsage().rss}));
}
function shape(grid){return Object.fromEntries(['graphs','gains'].map(key=>[key,grid[key].map(v=>
  Buffer.from(v.buffer,v.byteOffset,v.byteLength).toString('base64'))]));}
const physical=createRecalibrationFactory(config).assemble(),stages=subdividePhysical(physical,config.depth,config.shootingParts);
const common={physical,stages,idealModeGraph,splitIntegrationInterval,release};
const small={...config,modes:3,linearFar:10,linearSteps:64};
const stock=shape(buildStableStageGraphs(physical,stages,small));release();
const compact=shape(stableGraphs({...common,config:small}));
const smallSHA=hash(JSON.stringify(stock));
if(JSON.stringify(stock)!==JSON.stringify(compact)||(!fresh&&smallSHA!=='c02a2b7dfd96154a54f9f3b206fe9e84edc111bb08b03e3fdfd9d2a4c8e0d1ca'))throw Error('Reduced native graph differs');
const cp=path.join(out,checkpointName),resume=fs.existsSync(cp)?JSON.parse(gunzipSync(fs.readFileSync(cp))):null;
if(resume&&resume.cfgSHA!==cfgSHA)throw Error('Changed resume metric');
const grid=stableGraphs({...common,config,checkpoint,resume});
const geometry=stages.cells.map(c=>{
  const p=c.profiles[0],a=p(0),b=p(1);
  return [c.mu,a.r,Math.exp(a.logw),b.r,Math.exp(b.logw),c.portRatio,c.rawCell,c.rawSegment];
});
const graphSHA=written('graph.json.gz',gzipSync(JSON.stringify(shape(grid))));
const geometrySHA=written('geometry.json',JSON.stringify(geometry));
if(!fresh && (graphSHA!=='e84793443f7cb7a9f53a9da613e09cf825d9b26f40b65453ff9bb1bb73eee2e7'||geometrySHA!=='9180a0b616e7b1555810ccc12e1503c1b92157693de1dac4331740471227068e'))throw Error('Full true graph or meridian differs from recorded run');
const [mu,,,r,w,ratio]=geometry[0];
const D=Array.from(grid.graphs[0],(g,j)=>{const m=config.spacing*(j+1);return m*m/r+Math.sqrt(12)*mu*ratio*g/(r**8*w);});
const receipt={cut_radius:r,w,physical_stats:physical.stats,config_sha256:cfgSHA,far:config.linearFar,
  steps:config.linearSteps,stages:stages.cells.length,modes:config.modes,D,graph_sha256:graphSHA,
  geometry_sha256:geometrySHA,small_stock_sha256:smallSHA,zero_field_derivative:true};
const portSHA=written('linear-port.json',JSON.stringify(receipt,null,2)+'\n');
if(!fresh && portSHA!=='f81f10af29026da2c5bfe357c4200091f0a4fe9479a658fdf9fd6bc4f5002f60')throw Error('Different recorded physical port');
console.log(JSON.stringify(receipt));
