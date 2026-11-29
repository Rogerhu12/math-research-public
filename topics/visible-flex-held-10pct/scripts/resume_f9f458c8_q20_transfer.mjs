#!/usr/bin/env node
/** Transfer a complete q20 shooting field between two/four subspans on the same 64 nominal RK steps per physical segment. */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {gzipSync,gunzipSync} from 'node:zlib';
import {spawnSync} from 'node:child_process';
import {parseArgs} from 'node:util';
import {pathToFileURL} from 'node:url';

const workerFile='78718-prefix-tail-tangent-fourier-worker.mjs';
const workerHash='36cf8235d42dfdb2477e6e709dfb721633ac39259b45aeadff2e13491e64864a';
const physical=['rCut','wCut','width','curvatureBound','orientation','prefixR','prefixEnd','prefixReturnStart','protectCell',
  'slopeCap','capTransition','calibrationSteps','warpSteps','cuspAwareQuadrature','quadratureTolerance','capMode',
  'valleyControls','pulseCaps','valleyCaps','maxCachedBetas','warpWeightLevels','delta0','R','a','etaPower','etaRatioAtN0',
  'rejoinR20At','rejoinIndexOffset','spacing','physicalDepth','modes','quadrature','linearFar','linearSteps','linearMethod',
  'projectionFloor','nodeIndex','rhsEvaluation','constructor'];
const hash=b=>createHash('sha256').update(b).digest('hex');
const need=(ok,msg)=>{if(!ok)throw Error(msg);};
const read=f=>JSON.parse(f.endsWith('.gz')?gunzipSync(fs.readFileSync(f)):fs.readFileSync(f));
function checksum(file) {return hash(fs.readFileSync(file));}
function store(file,value) {
  const bytes=Buffer.from(JSON.stringify(value)+'\n');
  fs.writeFileSync(file,file.endsWith('.gz')?gzipSync(bytes):bytes,{flag:'wx'});
}
function same(a,b) {return JSON.stringify(a)===JSON.stringify(b);}
function isRow(a,K) {return Array.isArray(a)&&a.length===K&&a.every(Number.isFinite);}
function field(record) {return record.response?.checkpoint??record.checkpoint;}
function evaluate(dn,zero,cp) {
  const M=24,K=48,ss=cp.states.map(v=>Float64Array.from(v));
  const height=Float64Array.from(cp.cutHeight,v=>v/zero.radius**4);
  const scales=Float64Array.from({length:ss.length},()=>0);scales[0]=Math.max(1e-250,...Array.from(height,Math.abs));
  for(let n=0;n<ss.length-1;n++) scales[n+1]=scales[n]/Math.abs(dn.tail.gains[n][0]);
  const e=dn.tail.evaluate(ss,height,false,scales);
  let max=0,worst=null,sumMean=0;
  for(let n=0;n<e.residuals.length;n++){
    sumMean+=e.flows[n].meanHeight;
    for(let j=0;j<K;j++){const v=Math.abs(e.residuals[n][j])/scales[n];if(v>max){max=v;worst={kind:'shooting',node:n,row:j};}}
  }
  for(let j=0;j<M;j++){
    const inlet=Math.abs(ss[0][j]-height[j])/scales[0],far=Math.abs(e.end[j])/scales.at(-1);
    if(inlet>max){max=inlet;worst={kind:'inlet',node:0,row:j};}
    if(far>max){max=far;worst={kind:'far',node:ss.length-1,row:j};}
  }
  need(e.norm===max,'Incomplete original all-row residual');
  return {weighted_residual:e.norm,worst,full_row_count:K*ss.length,physical_mean_height_to_cut:sumMean,
    all_native_evaluations_returned:true,solve_tolerance:1e-9};
}
function spans(dn) {
  return dn.tail.cells.map(c=>[c.rawCell,c.rawSegment,c.rawLeft,c.rawRight,c.portRatio]);
}
function compareSpans(coarse,fine) {
  need(fine.length===2*coarse.length,'Subspan count mismatch');
  let portChanges=0;
  for(let n=0;n<coarse.length;n++){
    const [raw,segment,a,b,ratio]=coarse[n],mid=(a+b)/2;
    const shallow=fine[2*n],deep=fine[2*n+1];
    need(same(shallow,[raw,segment,mid,b,ratio]) && same(deep,[raw,segment,a,mid,1]),
      'Physical subspan boundary or port normalization differs at '+n);
    if(ratio!==1)portChanges++;
  }
  return {coarse_subspans:coarse.length,fine_subspans:fine.length,nonunit_outer_port_ratios:portChanges,
    each_new_midpoint_uses_unscaled_physical_momentum:true};
}
function validate(cp,dn) {
  const par=dn.tail.parameters,M=par.modes,K=2*M;
  for(const k of [...physical,'steps','shootingParts','depth']) need(same(par[k]??null,cp.parameters[k]??null),'Different physical/numerical input '+k);
  need(cp.states.length===dn.tail.cells.length+1&&cp.states.every(v=>isRow(v,K))&&isRow(cp.cutHeight,M)&&
    same(cp.rawNode,dn.tail.rawNode)&&same(cp.rawStates,cp.rawNode.map(i=>cp.states[i])),'Incomplete original field');
}
export function visit(dn,zero,mode,packetFile,working,outdir) {
  const record=read(packetFile),cp=field(record),dim=2*dn.tail.parameters.modes;
  if(mode==='source'){
    validate(cp,dn);
    if(record.request)need(same(record.request.height,cp.cutHeight),'Different recorded physical trace');
    const expanded=cp.parameters.shootingParts===2;
    let states;
    if(expanded){
      states=new Array(2*(cp.states.length-1)+1);
      for(let n=0;n<cp.states.length;n++) states[2*n]=cp.states[n];
      dn.tail.cells.forEach((c,n)=>{
        need(c.profiles.length===1,'Different original segment');
        let mid=new Float64Array(dim+2);mid.set(cp.states[n+1]);
        for(let j=0;j<16;j++)mid=c.engine.rk4(mid,c.profiles[0],j/32,1/32);
        states[2*n+1]=Array.from(mid.slice(0,dim));
      });
      need(cp.states.every((row,n)=>row.every((v,j)=>Object.is(v,states[2*n][j]))),'Changed original nodes');
    }else{
      states=cp.states.filter((_,i)=>i%2===0);
    }
    store(path.join(working,'transferred.json.gz'),{states,cutHeight:cp.cutHeight,
      rawNode:cp.rawNode.map(i=>expanded?2*i:i/2),rawStates:cp.rawStates});
    const observed=evaluate(dn,zero,cp),saved=record.response?.residual;
    if(typeof saved==='number')need(Number.isFinite(saved)&&observed.weighted_residual===saved,
      'Complete original residual differs from the saved native return');
    observed.recorded_residual=Number.isFinite(saved)?saved:null;
    observed.exact_recorded_residual_reproduced=Number.isFinite(saved)?observed.weighted_residual===saved:null;
    store(path.join(working,'spans.json'),spans(dn));
    store(path.join(working,'source.json'),observed);
    return;
  }
  const c=read(path.join(working,'transferred.json.gz')),par=dn.tail.parameters;
  for(const k of physical)need(same(par[k]??null,cp.parameters[k]??null),'Refinement changes '+k);
  const now={...c,parameters:par,scope:'Transferred complete physical shooting initial state, pending a native solve'};
  validate(now,dn);
  const targetResidual=evaluate(dn,zero,now),dest=path.join(outdir,'initial-tail.json.gz');
  store(dest,{status:'unaccepted_shooting_transfer',source_sha256:checksum(packetFile),checkpoint:now});
  const sourceResidual=read(path.join(working,'source.json')),oldSpans=read(path.join(working,'spans.json'));
  const portComparison=par.shootingParts===4?compareSpans(oldSpans,spans(dn)):compareSpans(spans(dn),oldSpans);
  const result={source_sha256:checksum(packetFile),target_sha256:checksum(dest),physical_trace_preserved:true,
    direction:par.shootingParts===4?'parts2_to_parts4':'parts4_to_parts2',
    source_node_count:cp.states.length,target_node_count:now.states.length,state_components:dim,common_raw_nodes:now.rawNode.length,
    common_nodes_retained_exactly:true,old_nodes_retained_exactly:par.shootingParts===4,
    unchanged_nominal_RK_steps_per_physical_segment:64,
    source_subspans:cp.parameters.shootingParts,source_steps:cp.parameters.steps,target_subspans:par.shootingParts,target_steps:par.steps,
    source_residual:sourceResidual,target_residual:targetResidual,port_comparison:portComparison,accepted:false,nonlinear_updates:0,
    source_worker_sha256:workerHash,transfer_source_sha256:checksum(new URL(import.meta.url))};
  store(path.join(outdir,'transfer.json'),result);console.log(JSON.stringify(result));
}
function main(){
  const options=Object.fromEntries(['source-topic','packet','sha256','config','outdir'].map(k=>[k,{type:'string'}]));
  const a=parseArgs({options}).values;
  for(const k of ['source-topic','packet','sha256','outdir'])need(a[k],'Missing --'+k);
  const packetFile=path.resolve(a.packet),src=path.resolve(a['source-topic']),dest=path.resolve(a.outdir);
  need(checksum(packetFile)===a.sha256,'Unverified original checkpoint bytes');
  const record=read(packetFile),cp=field(record);need(cp?.parameters&&cp?.states,'No full shooting field');
  const cfg=record.config??(a.config?read(a.config):null);
  need(cfg&&cfg.modes===24&&cfg.spacing===2&&cfg.depth===8&&cfg.quadrature===384&&cfg.linearSteps===2048&&
    cfg.solveTolerance===1e-9&&cfg.projectionFloor===.01&&cfg.cuspAwareFlow===true&&
    ((cfg.shootingParts===2&&cfg.steps===32)||(cfg.shootingParts===4&&cfg.steps===16))&&
    cfg.shootingParts===cp.parameters.shootingParts&&cfg.steps===cp.parameters.steps,'Different original M24 tail');
  fs.mkdirSync(dest,{recursive:false});
  const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'held10-q20-grid-'));
  const scripts=path.join(src,'scripts'),original=fs.readFileSync(path.join(scripts,workerFile),'utf8');
  need(hash(original)===workerHash,'Original worker differs');
  for(const name of fs.readdirSync(scripts))if(name!==workerFile)fs.symlinkSync(path.join(scripts,name),path.join(tmp,name));
  const mark='let last=null,call=0,';need(original.split(mark).length===2,'Different native bootstrap');
  fs.writeFileSync(path.join(tmp,workerFile),original.slice(0,original.indexOf(mark))+'\nimport {visit} from '+JSON.stringify(import.meta.url)+
    ';\nvisit(dn,zero,process.argv[3],process.argv[4],process.argv[5],process.argv[6]);\n');
  const base={...cfg};
  for(const name of ['initialCheckpoint','traceFile','trialDiagnosticFile','trialStatePrefix','iterationCheckpointFile'])delete base[name];
  const target={...base,shootingParts:base.shootingParts===2?4:2,steps:base.steps===32?16:32};
  const sourceRoot=path.join(src,'repro/source-root'),env={...process.env,VISIBLE_FLEX_SOURCE_ROOT:sourceRoot,
    CLOSING_TAIL_CACHE:path.join(sourceRoot,'topics/large-amplitude-twist-flex/scripts'),
    VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND:'fourier',VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND:'tangent'};
  for(const [mode,config] of [['source',base],['target',target]]){
    const file=path.join(tmp,mode+'-config.json');store(file,config);
    const r=spawnSync(process.execPath,[path.join(tmp,workerFile),file,mode,packetFile,tmp,dest],{env,stdio:'inherit'});
    if(r.error)throw r.error;need(r.status===0,'Native transfer failed during '+mode);
  }
  target.initialCheckpoint=path.join(dest,'initial-tail.json.gz');
  store(path.join(dest,'next-tail-config.json'),target);
}
if(process.argv[1] && pathToFileURL(path.resolve(process.argv[1])).href===import.meta.url)main();
