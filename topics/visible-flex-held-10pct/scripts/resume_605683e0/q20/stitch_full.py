#!/usr/bin/env python3
"""Same-metric two-anchor continuation on all 1152 original nonlinear spans."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
from resume import COUPLING, HERE, TERMINAL, WORKER_HASH, digest, matching_node_path, once, read, verified, write
from metric_384 import import_metric_384

def install(s):
    w=s/'78718-prefix-tail-tangent-fourier-worker.mjs';core=s/'78718-tail-tangent-core.mjs';split=s/'78718-tail-tangent-split.mjs'
    for f,h in [(w,WORKER_HASH),(core,'ac2fc99923962d1ee63257a3d118a1bccd25ed1aca64c4fd10460e675c3295b3'),(split,'bacb4f2d57d75fa648ae880ef029152263052d6a15030154082732b8a89e1089')]:
        if digest(f)!=h:raise ValueError('Different original native source '+f.name)
    c=once(core.read_text(),'function evaluate(states,target,withJac,scales){', '''let attachment=-1,shift=null;
 function withInterface(n,v,body){const old=attachment,oldv=shift;attachment=n;shift=v;
   try{return body();}finally{attachment=old;shift=oldv;}}
 function evaluate(states,target,withJac,scales){''')
    c=once(c,'const r=Float64Array.from(f.out,(v,j)=>v-states[n][j]);','const r=Float64Array.from(f.out,(v,j)=>v-states[n][j]);\n   if(shift&&n===attachment)for(let j=0;j<K;j++)r[j]+=shift[j];')
    c=once(c,'const rawCut=cells[0].engine;','opts.keepAnchor?.(last,states);\n  const rawCut=cells[0].engine;')
    c=once(c,'return {solve,initial,evaluate,cells,','return {withInterface,correction,solve,initial,evaluate,cells,')
    (s/'q20-stitch-core.mjs').write_text(c)
    (s/'q20-stitch-split.mjs').write_text(once(split.read_text(),"'./78718-tail-tangent-core.mjs'","'./q20-stitch-core.mjs'"))
    text=w.read_text();mark='let last=null,call=0,';assert text.count(mark)==1
    original=text[:text.index(mark)];new=once(original,"'./78718-tail-tangent-split.mjs'","'./q20-stitch-split.mjs'")
    worker=s/'q20-stitch-full.mjs';worker.write_text(new+'\nimport {run} from '+json.dumps((HERE/'stitch_full.mjs').as_uri())+
            ';\nrun(dn,zero,cfg,process.argv[3],process.argv[4],process.argv[5],Number(process.argv[6]),process.argv[7],process.argv[8]);\n')
    (s/'q20-stock-384-core.mjs').write_text(import_metric_384(s,core.read_text()))
    (s/'q20-stock-384-split.mjs').write_text(once(split.read_text(),"'./78718-tail-tangent-core.mjs'", "'./q20-stock-384-core.mjs'"))
    stock_source=once(original,"'./78718-tail-tangent-split.mjs'","'./q20-stock-384-split.mjs'")
    stock=s/'q20-stitch-stock.mjs';stock.write_text(stock_source+'''\nimport assert from 'node:assert/strict';
const seed=JSON.parse(zlib.gunzipSync(fs.readFileSync(process.argv[3]))),H=seed.H,states=seed.states;
assert.equal(H.length,24);assert.equal(states.length,1153);assert.equal(dn.tail.rawNode.length,9);
const target=Float64Array.from(H,h=>h/zero.radius**4),scales=[Math.max(...target.map(Math.abs))];
for(const gain of dn.tail.gains)scales.push(scales.at(-1)/Math.abs(gain[0]));
const native=dn.tail.evaluate(states.map(v=>Float64Array.from(v)),target,true,scales);
assert.equal(native.norm,seed.norm);assert.ok(native.norm<1e-9);assert.equal(native.residuals.length,1152);
const blocks={cut:0,outside:0,interface:0,suffix:0,far:0},d=seed.attachment_stage;
for(let n=0;n<1152;n++){const k=n<d?'outside':n===d?'interface':'suffix';for(const v of native.residuals[n])blocks[k]=Math.max(blocks[k],Math.abs(v)/scales[n]);}
for(let j=0;j<24;j++){blocks.cut=Math.max(blocks.cut,Math.abs(states[0][j]-target[j])/scales[0]);blocks.far=Math.max(blocks.far,Math.abs(native.end[j])/scales[1152]);}
assert.deepEqual(blocks,seed.blocks);assert.equal(native.minA,seed.minA);assert.equal(native.minD,seed.minD);
const sol=dn.solve(H,{initial:states,maxIterations:1,tolerance:1e-9,jacobian:true,audit:true,auditSteps:cfg.auditSteps});
assert.ok(sol.converged&&sol.audit);assert.equal(sol.normalizedResidual,native.norm);assert.deepEqual(sol.states,states);assert.equal(sol.heightJetJacobian.length,74*24);
const cp={parameters:sol.parameters,states,cutHeight:H,rawNode:dn.tail.rawNode,rawStates:dn.tail.rawNode.map(n=>states[n])};
const response={converged:true,residual:native.norm,checkpoint:cp,history:sol.history,jets:sol.jets,heightJetJacobian:sol.heightJetJacobian,audit:sol.audit,
  meanHeightToCut:sol.meanHeightToCut,minA:sol.minA,minD:sol.minD};
const bytes=zlib.gzipSync(JSON.stringify({config:cfg,request:{height:H,jacobian:true,audit:true},response})+'\\n');
fs.writeFileSync(process.argv[4],bytes,{flag:'wx'});const v={event:'stock_original_full_DN',true_full_H:H,rows:55344,blocks,residual:native.norm,minA:sol.minA,minD:sol.minD,
  meanHeightToCut:sol.meanHeightToCut,DN_entries:sol.heightJetJacobian.length,audit:sol.audit,sha256:createHash('sha256').update(bytes).digest('hex')};
fs.writeFileSync(process.argv[5],JSON.stringify(v)+'\\n',{flag:'wx'});console.log(JSON.stringify(v));\n''')
    for f in (worker,stock):subprocess.run(['node','--check',f],check=True)
    return worker,stock

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('repo','archive','outer','inner','work'):p.add_argument('--'+k,type=Path,required=True)
    for k in ('outer-sha','inner-sha'):p.add_argument('--'+k,required=True)
    p.add_argument('--inner-scale',type=float,required=True);p.add_argument('--native-root',type=Path)
    p.add_argument('--iterations',type=int,default=24);p.add_argument('--restart',type=Path);p.add_argument('--restart-sha')
    a=p.parse_args();repo,archive,outer,inner,work=map(Path.resolve,(a.repo,a.archive,a.outer,a.inner,a.work))
    if any(work.is_relative_to(v) for v in (repo,archive)) or not 0<a.inner_scale<=1 or a.iterations<1:p.error('Use an independent output, positive budget, and true input amplitude')
    if digest(outer)!=a.outer_sha or digest(inner)!=a.inner_sha:raise ValueError('Different unforced input field')
    if bool(a.restart)!=bool(a.restart_sha) or a.restart and digest(a.restart)!=a.restart_sha:raise ValueError('Different complete interface restart')
    _,H=verified(archive);outer_cp=read(outer);s=read(inner);cp=s['response']['checkpoint']
    assert outer_cp['H']==H and outer_cp['source_height_scale']==1 and outer_cp['full_depth']==1152
    assert cp['cutHeight']==s['request']['height']==[a.inner_scale*v for v in H] and s['response']['converged']
    assert len(cp['states'])==1153 and cp['parameters']['shootingParts']==16 and cp['parameters']['steps']==4
    ref=read(archive/TERMINAL);cfg=dict(s['config'])
    for k in ('initialCheckpoint','traceFile','iterationCheckpointFile','trialDiagnosticFile','trialStatePrefix'):cfg.pop(k,None)
    for k,v in cfg.items():
        if k not in ('shootingParts','steps','maxIterations') and k in ref['config']:assert v==ref['config'][k],k
    assert cfg['modes']==24 and cfg['quadrature']==384 and cfg['solveTolerance']==1e-9
    work.mkdir(parents=True,exist_ok=False);write(work/'config.json',cfg);write(work/'H.json',H)
    recovered=a.native_root.resolve() if a.native_root else work/'recovered'
    if not a.native_root:subprocess.run([sys.executable,COUPLING/'recover_sources.py','--repo',repo,'--output',recovered],check=True)
    src=recovered/'bundle/topics/visible-flexible-closed-surface';worker,stock=install(src/'scripts');root=src/'repro/source-root'
    env=dict(os.environ,PATH=matching_node_path(work,cp['parameters']),Q20_OUTER_SHA=a.outer_sha,Q20_INNER_SHA=a.inner_sha,Q20_INNER_SCALE=str(a.inner_scale),
             VISIBLE_FLEX_SOURCE_ROOT=str(root),CLOSING_TAIL_CACHE=str(root/'topics/large-amplitude-twist-flex/scripts'),
             VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND='fourier',VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND='linear')
    cmd=['node',worker,work/'config.json',outer,inner,work,str(a.iterations)]
    if a.restart:cmd.extend((a.restart.resolve(),a.restart_sha))
    subprocess.run(cmd,env=env,check=True)
    final=work/'unforced-original-seed.json.gz'
    if final.exists():subprocess.run(['node',stock,work/'config.json',final,work/'stock-full-response.json.gz',work/'stock-verified.json'],env=env,check=True)

if __name__=='__main__':main()
