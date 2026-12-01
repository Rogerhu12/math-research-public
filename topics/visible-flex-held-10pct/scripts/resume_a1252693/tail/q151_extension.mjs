// Treat Fourier resolution separately from the physical metric configuration.
// Recompute all rows and compare the lower 24 modes bitwise before writing the extended DN.
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {gzipSync,gunzipSync} from 'node:zlib';
import {pathToFileURL} from 'node:url';
import {PackedPointCache} from '../../resume_605683e0/q20/packed_cache.mjs';
import {stableGraphs} from '../../resume_605683e0/q20/new_metric_columns.mjs';
const [factory,template,output,modeArgument,depthArgument,...prefixPorts]=process.argv.slice(2);
const modes=Number(modeArgument??32),hash=v=>createHash('sha256').update(v).digest('hex');
const cfgPath=path.join(template,'design.json'),oldPath=path.join(template,'graph/graph.json.gz');
const cfgBytes=fs.readFileSync(cfgPath),oldBytes=fs.readFileSync(oldPath);
if(hash(cfgBytes)!=='8269f46bb405ec999c17a462a305c7f2ad5e3d3a842bf96e0ac31499b061172d'||hash(oldBytes)!=='871b94a871dedd61544462a0a11995bb38e415df1704cbc013c81f8c70740e99'||!Number.isInteger(modes)||modes<24||modes>48)throw Error('Different actual twofold metric/projection');
const old=JSON.parse(gunzipSync(oldBytes)),config=JSON.parse(cfgBytes);
const depth=Number(depthArgument??config.depth);
if(!Number.isInteger(depth)||depth<config.depth||depth>32||(depth===config.depth&&modes===24))throw Error('Unchanged or invalid physical refinement');
const folder=path.resolve(factory,'scripts'),repro=path.resolve(factory,'repro/source-root');
process.env.VISIBLE_FLEX_SOURCE_ROOT=repro;process.env.CLOSING_TAIL_CACHE=path.join(repro,'topics/large-amplitude-twist-flex/scripts');
const load=s=>import(pathToFileURL(path.join(folder,s)));
const {createRecalibrationFactory,idealModeGraph}=await load('held10-605683e0-cone-new-tail-weights.mjs');
const {subdividePhysical}=await load('950f-tail-subdivision.mjs');
const {loadClosingTailSource}=await load('closing_tail_sources.mjs');
const {splitIntegrationInterval}=await loadClosingTailSource('f6tail_cusp_grid.mjs');
const touched=new Set(),set=PackedPointCache.prototype.set;
PackedPointCache.prototype.set=function(x,v){touched.add(this);return set.call(this,x,v)};
function release(){for(const a of touched){a.blocks.clear();a.irregular.clear()}touched.clear()}
const physical=createRecalibrationFactory(config).assemble(),stages=subdividePhysical(physical,depth,config.shootingParts);
const dir=path.resolve(output);fs.mkdirSync(dir,{recursive:true});
const checkpointPath=path.join(dir,'extension-checkpoint.json.gz');
const resume=fs.existsSync(checkpointPath)?JSON.parse(gunzipSync(fs.readFileSync(checkpointPath))):null;
if(resume&&(resume.modes!==modes||(resume.depth??config.depth)!==depth||resume.source!==hash(oldBytes)))throw Error('Unrelated graph checkpoint');
function checkpoint(z){const data=gzipSync(JSON.stringify({...z,modes,depth,source:hash(oldBytes)}));fs.writeFileSync(checkpointPath+'.tmp',data);fs.renameSync(checkpointPath+'.tmp',checkpointPath);console.log(z.partial?z.stageNext:z.farNext);global.gc?.()}
const result=stableGraphs({physical,stages,config:{...config,modes,depth},idealModeGraph,splitIntegrationInterval,release,checkpoint,resume});
const packed={},shared={};for(const key of ['gains','graphs']){
 if(result[key].length<old[key].length)throw Error('Shorter refined graph than the original');
 let error=0;
 packed[key]=result[key].map((v,i)=>{
  const bytes=Buffer.from(v.buffer,v.byteOffset,v.byteLength);
  if(i<old[key].length){
   const previous=Buffer.from(old[key][i],'base64');
   if(depth===config.depth&&!bytes.subarray(0,192).equals(previous))throw Error('Represented graph changed at '+key+i);
   for(let j=0;j<24;j++){const z=previous.readDoubleLE(j*8);error=Math.max(error,Math.abs(v[j]-z)/Math.max(1,Math.abs(z)))}
  }
  return bytes.toString('base64');
 });shared[key]=error;
}
const b=gzipSync(JSON.stringify(packed));fs.writeFileSync(path.join(dir,'graph.json.gz'),b);
const c=stages.cells[0],g=c.profiles[0](1),w=Math.exp(g.logw),r=g.r;
const D=Array.from(result.graphs[0],(z,j)=>((2*j+2)**2/r+Math.sqrt(12)*c.mu*c.portRatio*z/(r**8*w)));
const oldD=JSON.parse(fs.readFileSync(path.join(template,'graph/linear-port.json'))).D;
if(depth===config.depth&&!D.slice(0,24).every((v,i)=>v===oldD[i]))throw Error('Original physical DN changed');
const summary={modes,D,cut_radius:r,w,steps:config.linearSteps,stages:stages.cells.length,config_sha256:hash(cfgBytes),graph_sha256:hash(b)};
if(depth===config.depth)summary.verified_prefix_graph_sha256=hash(oldBytes);
else Object.assign(summary,{depth,linear_far:config.linearFar,original_graph_sha256:hash(oldBytes),shared_relative_changes:shared,cuff:physical.parameters.rCuff,far_circle:stages.cells.at(-1).profiles[0](0).r});
summary.scope='Complete zero-height linear response at the original physical template only.';
fs.writeFileSync(path.join(dir,'linear-port.json'),JSON.stringify(summary,null,2));

if(prefixPorts.length){
 const prior=prefixPorts.map(p=>{
  const ps=fs.readFileSync(p),meta=JSON.parse(ps),gb=fs.readFileSync(path.join(path.dirname(p),'graph.json.gz'));
  const archived=depth===config.depth ? (meta.verified_prefix_graph_sha256===hash(oldBytes)) : (meta.original_graph_sha256===hash(oldBytes)&&meta.depth===depth&&meta.linear_far===config.linearFar);
  if(meta.config_sha256!==hash(cfgBytes)||meta.graph_sha256!==hash(gb)||!archived||meta.steps!==summary.steps||meta.stages!==summary.stages||meta.cut_radius!==r||meta.w!==w)throw Error('Prior graph has different physical scope');
  return {meta,packed:JSON.parse(gunzipSync(gb)),port:hash(ps),graph:hash(gb)};
 });
 const tested=[];
 let last=depth===config.depth?24:0;
 if(depth!==config.depth&&prior[0].meta.modes!==24)throw Error('A greater-depth angular chain starts with a genuine same-depth M24 graph');
 for(const t of prior){
  const m=t.meta.modes;
  if(!Number.isInteger(m)||!(last<m&&m<modes)||t.meta.D.length!==m)throw Error('Supply increasing represented orders below the true target');
  if(!t.meta.D.every((v,j)=>Object.is(v,D[j])))throw Error('Represented physical D differs');
  for(const key of ['graphs','gains']){
   if(t.packed[key].length!==packed[key].length)throw Error('Different stage count');
   for(let i=0;i<packed[key].length;i++){
    const prefix=Buffer.from(t.packed[key][i],'base64'),full=Buffer.from(packed[key][i],'base64');
    if(prefix.length!==8*m||full.length!==8*modes||!full.subarray(0,prefix.length).equals(prefix))throw Error('Full angular prefix differs: '+key+' '+i);
   }
  }
  tested.push({modes:m,port_sha256:t.port,graph_sha256:t.graph});last=m;
 }
 const product={modes,depth,stages:summary.stages,configuration:hash(cfgBytes),target_graph:hash(b),target_port:hash(fs.readFileSync(path.join(dir,'linear-port.json'))),represented_prefixes:tested,
  generated_new_modes: Array.from({length:modes-last},(_,i)=>2*(last+i+1)),scope:'All target modes computed in the original stableGraphs call; every listed physical mode/row was checked word for word.'};
 fs.writeFileSync(path.join(dir,'full-angular-prefix.json'),JSON.stringify(product,null,2));
}
