"""Refine the accepted R130 physical 58-span field using its actual Cartesian cut harmonics."""
import argparse,gzip,json,os,sys,subprocess,hashlib
from pathlib import Path
import numpy as np
p=argparse.ArgumentParser(description=__doc__)
for key in ('topic-scripts','archive','transport','cartesian','native-root','out'):
    p.add_argument('--'+key,type=Path,required=True)
p.add_argument('--modes',type=int,choices=[32,40],required=True)
p.add_argument('--prior-mode-field',type=Path)
p.add_argument('--prior-sha256')
a=p.parse_args()
ss=a.topic_scripts.resolve();sys.path.insert(0,str(ss/'geometry_605683e0_cone'));sys.path.insert(0,str(ss/'resume_605683e0/q20'))
from resume import verified,WORKER_HASH,TERMINAL,read,write,digest,once,matching_node_path
from physical_worker import materialize,PREFIX
from couple_spatial import worker_for
archive,transport,cart,native,work=[getattr(a,k).resolve() for k in ('archive','transport','cartesian','native_root','out')]
verified(archive);work.mkdir(exist_ok=False,parents=True)
seed=transport/'seed.json.gz';src=read(transport/'source.json');row=read(transport/'return.json');cp=read(seed)
assert row['sha256']==digest(seed) and cp['depth']==58 and cp['H']==read(transport/'H.json')
if a.prior_mode_field:
    seed=a.prior_mode_field.resolve();assert digest(seed)==a.prior_sha256
    cp=read(seed);assert cp['converged'] and cp['norm']<1e-9 and cp['physical_spans']==58 and cp['quadrature']==384
    assert cp['full_depth']==1152 and cp['modes']==len(cp['H'])
    cp['depth']=cp['physical_spans']
oldM=len(cp['H']);newM=a.modes
assert oldM+8==newM
assert (a.prior_mode_field is None)==(newM==32)
if digest(cart)!='59df7fd6052186632630668e7eee37fe8a5109f4aa4600549e7c45e816d511fb':
    raise ValueError("Different physical 4096-angle cut")
with np.load(cart) as d:
    F=d['F'];theta=d['theta'];assert len(theta)==4096
    coeff=np.fft.rfft(F[:,2])/len(theta);hr=[-v for v in 2*coeff[2:2*newM+1:2].real]
assert hr[:oldM]==cp['H'] and all(v!=0 for v in hr[oldM:])
write(work/'H-next.json',hr)
cfg=read(transport/'config.json');cfg.update(modes=newM,maxIterations=24 if newM==32 else 32)
assert cfg['quadrature']==384 and cfg['shootingParts']==16 and cfg['steps']==4
write(work/'config.json',cfg)
source=native/'bundle/topics/visible-flexible-closed-surface';s=source/'scripts'
materialize(s,work/'config.json',work/'rematerialized',[.24])
assert read(work/'rematerialized/config-0p24.json')==cfg and digest(s/(PREFIX+'base.mjs'))==src['base_sha256'] and digest(s/(PREFIX+'weighted.mjs'))==src['weighted_sha256']
base=(s/(PREFIX+'base.mjs')).read_text()
# This representation stores the ten native cache results without numerical conversion.
packed=once(base,"const cache=new Map();entry.point=x=>","const cache=new PackedPointCache();entry.point=x=>")
packed="import {PackedPointCache} from "+json.dumps((ss/'resume_605683e0/q20/packed_cache.mjs').as_uri())+";\n"+packed
(s/(PREFIX+'refine-packed-base.mjs')).write_text(packed)
weighted=(s/(PREFIX+'weighted.mjs')).read_text().replace('./'+PREFIX+'base.mjs','./'+PREFIX+'refine-packed-base.mjs')
(s/(PREFIX+'refine-packed-weighted.mjs')).write_text(weighted)
worker_for(source)
core=(s/'q20-local-coupled-core.mjs').read_text()
graph_call='const wholeGraph=buildStableStageGraphs(physical,stages,{modes:M,spacing,linearFar,linearSteps});'
freeze=Path(__file__).with_name('graph-block.mjs').read_text()
core=once(core,graph_call,freeze)
core="import fs32 from 'node:fs';import zip32 from 'node:zlib';import {createHash as hash32} from 'node:crypto';\n"+core
(s/(PREFIX+'refine-far-core.mjs')).write_text(core)
split=(s/'q20-local-coupled-split.mjs').read_text().replace('./q20-local-coupled-core.mjs','./'+PREFIX+'refine-far-core.mjs')
(s/(PREFIX+'refine-far-split.mjs')).write_text(split)
original=s/'78718-prefix-tail-tangent-fourier-worker.mjs';assert digest(original)==WORKER_HASH
code=once(original.read_text(),'./closing_weighted_tail.mjs','./'+PREFIX+'refine-packed-weighted.mjs')
code=once(code,"'./78718-tail-tangent-split.mjs'","'./held10-605683e0-cone-refine-far-split.mjs'")
code=code[:code.index("let last=null,call=0,")]+r"""
import assert from 'node:assert/strict';
const out=process.argv[3],H=JSON.parse(fs.readFileSync(path.join(out,'H-next.json')));
const bytes=fs.readFileSync(process.argv[4]),old=JSON.parse(zlib.gunzipSync(bytes));
assert.equal(createHash('sha256').update(bytes).digest('hex'),process.argv[5]);
const priorM=old.H.length;old.depth=old.depth??old.physical_spans;assert.equal(M,priorM+8);assert.equal(dn.tail.cells.length,old.depth);assert.deepEqual(H.slice(0,priorM),old.H);
assert.deepEqual(dn.tail.rawNode,old.rawNode);assert.deepEqual(old.rawStates,old.rawNode.map(i=>old.states[i]));
assert.deepEqual(Array.from(dn.tail.graphs.at(-1)).slice(0,priorM),old.graphAtInner);
const target=Float64Array.from(H,h=>h/zero.radius**4),scales=[Math.max(...target.map(Math.abs))];
for(const g of dn.tail.gains)scales.push(scales.at(-1)/Math.abs(g[0]));
const linear=dn.tail.initial(target),initial=linear.map(r=>Array.from(r));
for(let n=0;n<=old.depth;n++)for(let j=0;j<priorM;j++){initial[n][j]=old.states[n][j];initial[n][M+j]=old.states[n][priorM+j];}
function blocks(states){
  const v=dn.tail.evaluate(states.map(r=>Float64Array.from(r)),target,false,scales),b={cut:0,shooting:0,inner_robin:0};
  for(let j=0;j<M;j++){
    b.cut=Math.max(b.cut,Math.abs(states[0][j]-target[j])/scales[0]);
    b.inner_robin=Math.max(b.inner_robin,Math.abs(v.end[j])/scales.at(-1));
  }
  for(let n=0;n<old.depth;n++)for(const d of v.residuals[n])b.shooting=Math.max(b.shooting,Math.abs(d)/scales[n]);
  assert.equal(Math.max(...Object.values(b)),v.norm);return b;
}
const seedBlocks=blocks(initial);
const report=(name,x)=>{
 const buf=zlib.gzipSync(JSON.stringify(x)+'\n');
 fs.writeFileSync(path.join(out,name+'.tmp'),buf);fs.renameSync(path.join(out,name+'.tmp'),path.join(out,name));
 return createHash('sha256').update(buf).digest('hex');
};
console.log(JSON.stringify({event:'literal_frequency_lift',source_depth:old.depth,source_sha256:process.argv[5],
  endpoint_high_modes:H.slice(priorM),rows:(old.depth+1)*2*M,seedBlocks,
  seed_sha256:report('lifted-initial.json.gz',{states:initial,H,scales,seedBlocks})}));
const sol=dn.solve(H,{initial,maxIterations:cfg.maxIterations,tolerance:cfg.solveTolerance,jacobian:true,audit:true,auditSteps:cfg.auditSteps,
  progress:(r,states)=>{
    const sha=states?report('last-iteration.json.gz',{r,states,H,source_sha256:process.argv[5]}):null;
    const line=JSON.stringify({event:'frequency_iteration',...r,sha});fs.appendFileSync(path.join(out,'iterations.jsonl'),line+'\n');console.log(line);
  },
  trialDiagnostic:r=>fs.appendFileSync(path.join(out,'trials.jsonl'),JSON.stringify(r)+'\n')
});
const final=blocks(sol.states);
assert.equal(sol.normalizedResidual,Math.max(...Object.values(final)));
const result={source_sha256:process.argv[5],physical_spans:old.depth,full_depth:old.full_depth,modes:M,quadrature:cfg.quadrature,rows:2*M*(old.depth+1),
  converged:sol.converged,norm:sol.normalizedResidual,blocks:final,initialBlocks:seedBlocks,minA:sol.minA,minD:sol.minD,meanHeightToCut:sol.meanHeightToCut,
  heightJetJacobianLength:sol.heightJetJacobian?.length??0,audit:sol.audit,jets:sol.jets};
const sha=report('M'+M+'-final.json.gz',{...result,H,states:sol.states,rawNode:dn.tail.rawNode,rawStates:dn.tail.rawNode.map(i=>sol.states[i]),
  cfg,parameters:dn.tail.parameters,graphAtInner:Array.from(dn.tail.graphs.at(-1)),heightJetJacobian:sol.heightJetJacobian,history:sol.history});
result.sha256=sha;
fs.writeFileSync(path.join(out,'return.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify({event:'frequency_return',...result,jets:undefined}));
if(!sol.converged)process.exitCode=2;
"""
worker=s/(PREFIX+'refine-domain-refine.mjs');worker.write_text(code)
old=read(archive/TERMINAL);root=source/'repro/source-root'
env=dict(os.environ,PATH=matching_node_path(work,old['response']['checkpoint']['parameters']),Q20_SPATIAL_DEPTH=str(cp['depth']),
         VISIBLE_FLEX_SOURCE_ROOT=str(root),CLOSING_TAIL_CACHE=str(root/'topics/large-amplitude-twist-flex/scripts'),
         VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND='fourier',VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND='linear')
write(work/'source.json',dict(source_complete_field_sha256=digest(seed),cartesian_sha256=digest(cart),H_next_json_sha256=digest(work/'H-next.json'),worker_sha256=digest(worker),source=src))
cmd=['node',worker,work/'config.json',work,seed,digest(seed)]
graph=work/'full-far-graph.json.gz'
env.update(CONE_GRAPH_PATH=str(graph),CONE_CONFIG_SHA=digest(work/'config.json'))
prior_graph=os.environ.get('CONE_PRIOR_GRAPH')
if prior_graph:
    source_graph=Path(prior_graph)
    if digest(source_graph)!=os.environ['CONE_PRIOR_GRAPH_SHA']:raise ValueError('Different previously archived full graph')
    import shutil;shutil.copyfile(source_graph,graph)
else:
    subprocess.run(cmd,env=dict(env,CONE_GRAPH_MODE='save'),check=True)
subprocess.run(cmd,env=dict(env,CONE_GRAPH_MODE='read',CONE_GRAPH_SHA=digest(graph)),check=True)
