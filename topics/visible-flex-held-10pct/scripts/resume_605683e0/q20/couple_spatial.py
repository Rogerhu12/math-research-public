#!/usr/bin/env python3
"""Couple the original fixed-metric prefix to an unforced finite full-height physical subdomain."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

from resume import (COUPLING, HERE, SCRIPTS, FIXED, TERMINAL, WORKER_HASH, COUPLER_HASH,
                    digest, matching_node_path, once, read, verified, write)
from metric_384 import import_metric_384


def worker_for(source):
    s=source/'scripts';native=s/'78718-prefix-tail-tangent-fourier-worker.mjs'
    core=s/'78718-tail-tangent-core.mjs';split=s/'78718-tail-tangent-split.mjs'
    for f,expected in [(native,WORKER_HASH),(core,'ac2fc99923962d1ee63257a3d118a1bccd25ed1aca64c4fd10460e675c3295b3'),
                       (split,'bacb4f2d57d75fa648ae880ef029152263052d6a15030154082732b8a89e1089')]:
        if digest(f)!=expected:raise ValueError('Different immutable nonlinear source: '+f.name)
    # Build all original far graphs first, then use exactly the first d physical cells and terminal graph G[d].
    c=once(core.read_text(),'depth=stages.cells.length;', 'depth=Number(process.env.Q20_SPATIAL_DEPTH);\n if(!Number.isInteger(depth)||depth<1||depth>stages.cells.length)throw Error("Invalid physical depth");')
    c=once(c,'const graphs=wholeGraph.graphs,gains=wholeGraph.gains,cells=stages.cells.map(c=>{',
           'const graphs=wholeGraph.graphs.slice(0,depth+1),gains=wholeGraph.gains.slice(0,depth),cells=stages.cells.slice(0,depth).map(c=>{')
    c=once(c,'rawNode:stages.rawNode,parameters:', 'rawNode:stages.rawNode.filter(n=>n<=depth),parameters:')
    c=once(c,'scope:"Finite-M, finite-depth nonlinear boundary response.', 'scope:"Truncated physical domain with the original linear far graph restricted to its temporary inner radius. Finite-M, finite-depth nonlinear boundary response.')
    (s/'q20-local-coupled-core.mjs').write_text(import_metric_384(s,c))
    (s/'q20-local-coupled-split.mjs').write_text(once(split.read_text(),"'./78718-tail-tangent-core.mjs'","'./q20-local-coupled-core.mjs'"))
    c=once(native.read_text(),"'./78718-tail-tangent-split.mjs'", "'./q20-local-coupled-split.mjs'")
    start=c.index('if(cfg.initialCheckpoint){');end=c.index('const D=[];',start)
    c=c[:start]+'''import assert from 'node:assert/strict';
const bytes=fs.readFileSync(cfg.initialCheckpoint),seed=JSON.parse(zlib.gunzipSync(bytes));
assert.equal(createHash('sha256').update(bytes).digest('hex'),process.env.Q20_SPATIAL_SHA);
const M2=M*2;assert.equal(seed.depth,dn.tail.cells.length);assert.equal(seed.full_depth,72*cfg.shootingParts);
assert.equal(seed.normalizedResidual<1e-9,true);assert.equal(seed.source_height_scale,1);
assert.deepEqual(seed.rawNode,dn.tail.rawNode);assert.deepEqual(seed.rawStates,seed.rawNode.map(n=>seed.states[n]));
assert.deepEqual(seed.graphAtInner,Array.from(dn.tail.graphs.at(-1)));
assert.deepEqual(seed.H,JSON.parse(fs.readFileSync(process.env.Q20_FULL_HEIGHT)));
assert.equal(seed.states.length,seed.depth+1);assert.ok(seed.states.every(row=>row.length===M2&&row.every(Number.isFinite)));
let pending=seed.states;
''' + c[end:]
    c=once(c,'let initial,predicted=false;', '''let initial,predicted=false;
  if(pending){assert.deepEqual(req.height,seed.H);initial=pending;pending=null;predicted=true;}''')
    c=once(c,'progress:(row,states)=>{if(states)', '''progress:(row,states)=>{
    if(call===1&&row.iteration===0&&states){
      assert.equal(row.norm,seed.normalizedResidual);assert.equal(states.length,seed.depth+1);
      const gate={event:'literal_full_H_truncated_FJ_for_actual_prefix',depth:seed.depth,full_depth:seed.full_depth,rows:states.length*M2,norm:row.norm,minA:row.minA,minD:row.minD};
      fs.writeFileSync(process.env.Q20_LITERAL_GATE,JSON.stringify(gate)+'\\n',{flag:'wx'});console.error(JSON.stringify(gate));
    }
    if(states)''')
    c=once(c,'converged:sol.converged,residual:sol.normalizedResidual,jets:sol.jets',
           'converged:sol.converged,residual:sol.normalizedResidual,physicalSpans:seed.depth,originalSpans:seed.full_depth,originalFarReached:seed.depth===seed.full_depth,meanHeightToCut:sol.meanHeightToCut,minA:sol.minA,minD:sol.minD,jets:sol.jets')
    dest=s/'q20-local-coupled-worker.mjs';dest.write_text(c);subprocess.run(['node','--check',dest],check=True)
    return dest


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('repo','archive','seed','work'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--sha256',required=True);p.add_argument('--native-root',type=Path)
    p.add_argument('--iterations',type=int,default=32)
    p.add_argument('--dn-only',action='store_true',help='Return all physical nodal states plus 74 x 24 DN and full truncated metric audit for this exact seed')
    a=p.parse_args();repo,archive,seed,work=map(Path.resolve,(a.repo,a.archive,a.seed,a.work))
    if any(work.is_relative_to(v) for v in (repo,archive)) or a.iterations<1 or digest(seed)!=a.sha256:
        p.error('An independent output, positive budget and exact complete-shooting SHA are required')
    summary,H=verified(archive);cp=read(seed);d=cp['depth']
    if not(cp['H']==H and cp['source_height_scale']==1 and cp['full_depth']==1152 and 1<=d<=1152
           and len(cp['states'])==d+1 and cp['normalizedResidual']<1e-9):raise ValueError('Incomplete full-height spatial seed')
    work.mkdir(parents=True,exist_ok=False)
    recovered=a.native_root.resolve() if a.native_root else work/'recovered'
    if not a.native_root:
        if not a.dn_only:subprocess.run([sys.executable,SCRIPTS/'recover_prefix.py','--repo',repo,'--dest',recovered,'--endpoints'],check=True)
        subprocess.run([sys.executable,COUPLING/'recover_sources.py','--repo',repo,'--output',recovered],check=True)
    source=recovered/'bundle/topics/visible-flexible-closed-surface';comp=recovered/'bundle/topics/visible-flex-larger-amplitude/computations'
    worker=worker_for(source);original=read(archive/TERMINAL);cfg=dict(original['config'])
    for key in ('traceFile','iterationCheckpointFile','trialDiagnosticFile','trialStatePrefix'):cfg.pop(key,None)
    cfg.update(shootingParts=16,steps=4,initialCheckpoint=str(seed),maxIterations=a.iterations)
    write(work/'config.json',cfg);write(work/'original-worker-height.json',H)
    root=source/'repro/source-root';gate=work/'literal-first-FJ.json'
    env=dict(os.environ,PATH=matching_node_path(work,original['response']['checkpoint']['parameters']),Q20_LITERAL_GATE=str(gate),
             Q20_FULL_HEIGHT=str(work/'original-worker-height.json'),Q20_SPATIAL_DEPTH=str(d),Q20_SPATIAL_SHA=a.sha256,
             VISIBLE_FLEX_SOURCE_ROOT=str(root),CLOSING_TAIL_CACHE=str(root/'topics/large-amplitude-twist-flex/scripts'),
             VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND='fourier',VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND='tangent')
    if a.dn_only:
        import gzip
        dst=work/'dn-response.jsonl.gz'
        with gzip.open(dst,'wt') as out,subprocess.Popen(['node',worker,work/'config.json'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env=env) as proc:
            assert proc.stdin is not None and proc.stdout is not None
            proc.stdin.write(json.dumps(dict(height=H,jacobian=True,audit=True))+'\n');proc.stdin.close()
            ready=json.loads(proc.stdout.readline());out.write(json.dumps(ready)+'\n');assert ready['event']=='ready'
            r=json.loads(proc.stdout.readline());out.write(json.dumps(r)+'\n');assert proc.wait()==0
        if not(gate.is_file() and r.get('converged') and r['residual']==cp['normalizedResidual'] and r['audit']
               and len(r['heightJetJacobian'])==74*24):raise ValueError('Truncated exact DN or full local audit failed')
        write(work/'return.json',dict(depth=d,original_depth=1152,norm=r['residual'],audit=r['audit'],jets=r['jets'],
                                     meanHeightToCut=r['meanHeightToCut'],jacobian_entries=len(r['heightJetJacobian']),sha256=digest(dst)))
        return
    fixed=read(archive/FIXED);write(work/'profile.json',fixed['frozen_profile']);write(work/'chart.json',fixed['chart'])
    old=COUPLING/'couple_smallcut.py';assert digest(old)==COUPLER_HASH
    code=once(old.read_text(),"target=H*scale if a.warmup_kind=='full-vector' else H*scale**np.arange(1,obj.M+1)",
              "assert scale==1 and a.warmup_kind=='full-vector'\n            target=np.asarray(json.loads(Path(os.environ['Q20_FULL_HEIGHT']).read_text()))\n            summary['literal_height_roundoff']=float(np.max(abs(H-target)))")
    code=once(code,"summary['linear_ready_max_difference']=", "summary['physical_spatial_domain']=dict(spans=int(os.environ['Q20_SPATIAL_DEPTH']),original_spans=1152,temporary_inner_robin=int(os.environ['Q20_SPATIAL_DEPTH'])!=1152)\n        summary['linear_ready_max_difference']=")
    code=once(code,'result=tail.solve(target,jacobian=False,audit=False)','result=tail.solve(target,jacobian=True,audit=True)')
    runner=work/'couple-prefix.py';runner.write_text(code);compile(code,str(runner),'exec')
    actual=work/'actual';args=summary['arguments'];cmd=[sys.executable,'-u',runner,'--source-topic',source,'--prefix-driver',comp/'numerical-m2-prefix.py',
        '--coupler-source',COUPLING/'db6f-prefix-coupled.py','--worker',worker,'--profile',work/'profile.json','--chart',work/'chart.json',
        '--port',comp/'numerical-m2-tail-smallcut-30-port32-r2048.json','--tail-config',work/'config.json','--restart',archive/FIXED,'--out',actual,'--fixed']
    for k in ('amplitude','warp_reference','modes','angular','audit_angular','nodes','max_nodes','tol','bc_tol','physical_bc_tol','inner_verbose','node_heap'):
        cmd.extend(['--'+k.replace('_','-'),str(args[k])])
    cmd.extend(['--warmup-kind','full-vector','--warmup-scales','1']);subprocess.run(cmd,env=env,check=True)
    s=read(actual/'summary.json');seam=s.get('tail_seam') or {}
    if not(gate.is_file() and s.get('solver_success') and s.get('frozen_profile')==fixed['frozen_profile'] and seam.get('tail_converged')):raise SystemExit(2)
    response=read(actual/seam['tail_record'])['response']
    if not(response['physicalSpans']==d and response['converged'] and response['residual']<1e-9 and response['audit'] and len(response['heightJetJacobian'])==74*24):
        raise ValueError('Actual truncated prefix terminal return missing its finite DN or full local audit')
    write(work/'return.json',dict(finite_spatial_prefix_return=True,depth=d,original_depth=1152,source_sha256=a.sha256,
                                 prefix_sha256=digest(actual/'prefix.json.gz'),nodes=s['nodes'],outer=s['actual_outer_checks'],seam=seam,
                                 tail_record_sha256=digest(actual/seam['tail_record'])))


if __name__=='__main__':main()
