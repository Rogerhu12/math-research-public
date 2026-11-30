"""Bind the actual 24-height prefix endpoint to the complete original M3 shooting worker."""
import argparse
from collections import deque
import gzip
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import sys

import numpy as np

HERE=Path(__file__).resolve().parent
SCRIPTS=HERE.parents[1]


def hashfile(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def dump(path,obj):
    path.write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')


def unique(folder,name):
    paths=list(folder.rglob(name))
    if len(paths)!=1:
        raise ValueError(f'Expected one {name} in {folder}')
    return paths[0]


def once(code,before,after):
    if code.count(before)!=1:
        raise ValueError('Different original shooting source around '+before)
    return code.replace(before,after)


def publish(folder):
    print(json.dumps(dict(event='scientific_packet',folder=str(folder))),flush=True)


def branch_inputs(folder,terminal):
    root=unique(folder,'return.json').parent
    accepted=read(root/'return.json')
    if not (accepted['kind']=='finite-accept' and accepted['finite_prefix_accepted'] is True):
        raise ValueError('Expected complete original finite acceptance')
    for name,digest in accepted['sha256'].items():
        if hashfile(root/name)!=digest:
            raise ValueError('Archived field or model changed: '+name)
    record=read(root/'run.json')
    raw=record['raw_return']
    g=accepted['G']
    if (raw['success'] is not True or raw['status']!=0 or record['modes']!=24 or
            not (0<=raw['rms']<=2e-7 and 0<=record['prefix_audit']['metric_l1']<=1e-6)
            or record['core_settings']!=dict(homotopy=0.,gauge_design=g,q_scale=.012)
            or hashfile(root/raw['file'])!=raw['sha256']
            or hashfile(root/'physical.npz')!=record['physical_sha256']
            or hashfile(root/'reach10-m3-profile.json')!=hashfile(HERE/'reach10-m3-profile.json')):
        raise ValueError('Wrong complete low-curvature prefix')
    H=raw['candidate_H']
    with np.load(root/raw['file'],allow_pickle=False) as z:
        if z['y'].shape!=(73,raw['nodes']) or z['p'].shape!=(24,) or H!=(-.012*z['y'][49:,-1]).tolist():
            raise ValueError('Native minus-signed end heights differ from the actual 73-state solution')
    cfg=read(root/'config.json')
    port=read(root/'solver-port.json')
    graph=unique(terminal,'linear-graph.json')
    if (hashfile(root/'solver-port.json')!='4066bda18fd7e33a996cc7d722f75279ec272f208d45e3b8a03a7310a7ddb0b7'
            or hashfile(graph)!=port['source']['graph_sha256']
            or hashfile(root/'config.json')!=port['source']['config_sha256']
            or cfg['wCut']!=.04 or cfg['curvatureBound']!=3.2
            or port['parameters']!=record['physical_tail_parameters'] or port['modes']!=list(range(3,73,3))
            or port['cut']|{'_prefix_bridge':record['physical_profile']['prefix_bridge']}!=record['physical_tail_cut']):
        raise ValueError('The original tail, source graph, or prefix cut differs')
    return dict(cfg=cfg,H=H,G=g,port=port,graph=graph,source=dict(
        G=g,archive_id=os.environ['SOURCE_ARTIFACT'],run=46403442768,raw_sha256=raw['sha256'],
        physical_sha256=record['physical_sha256'],run_sha256=hashfile(root/'run.json'),
        normalized_rms=raw['rms'],metric=record['prefix_audit']['metric_l1'],
        frozen_profile=record['frozen_profile'],q_scale=.012,tail_config_sha256=hashfile(root/'config.json'),
        port_sha256=hashfile(root/'solver-port.json'),graph_sha256=hashfile(graph),height=H))


def instrument(scripts):
    core=scripts/'950f-tail-stage-core.mjs'
    worker=scripts/'950f-tail-stage-port-v3.mjs'
    before=core.read_text()
    cache="""const graphBytes=fsRecorded.readFileSync(process.env.M3_FULL_GRAPH);
 const graphDigest=hashRecorded('sha256').update(graphBytes).digest('hex');
 if(graphDigest!==process.env.M3_FULL_GRAPH_SHA256)throw Error('Different physical graph');
 const cached=JSON.parse(graphBytes);
 const check=(rows,count)=>rows.length===count&&rows.every(row=>row.length===M&&row.every(Number.isFinite));
 if(!check(cached.graphs,depth+1)||!check(cached.gains,depth)||cached.gains.some(row=>row.some(x=>Math.abs(x)<=1e-250)))throw Error('Invalid physical graph dimensions');
 const wholeGraph={graphs:cached.graphs.map(x=>Float64Array.from(x)),gains:cached.gains.map(x=>Float64Array.from(x))};"""
    before=once(before,'const wholeGraph=buildStableStageGraphs(physical,stages,{modes:M,spacing,linearFar,linearSteps});',cache)
    core.write_text("import fsRecorded from 'node:fs';\nimport {createHash as hashRecorded} from 'node:crypto';\n"+before)
    code=worker.read_text()
    callback="""if(states){progressStates=states;progressRow=row;
    const name='newton-'+String(call).padStart(3,'0')+'-'+String(row.iteration).padStart(3,'0');
    const dir=process.env.M3_FULL_EVENTS+'/'+name;fs.mkdirSync(dir);
    const cp={parameters:dn.tail.parameters,states,rawNode:dn.tail.rawNode,rawStates:dn.tail.rawNode.map(n=>states[n]),cutHeight:currentHeight};
    fs.writeFileSync(dir+'/packet.json.gz',zlib.gzipSync(JSON.stringify({role:'original Newton iterate',request:req,checkpoint:cp,row})));
    fs.writeFileSync(dir+'/source.json',fs.readFileSync(process.env.M3_FULL_SOURCE));
    console.log(JSON.stringify({event:'saved_original_iteration',folder:dir}));}"""
    code=once(code,'if(states){progressStates=states;progressRow=row;}',callback)
    verify="""let blocks=null;
  if(sol.converged){
    const target=Float64Array.from(req.height,h=>h/zero.radius**4);
    const scales=[Math.max(1e-250,...target.map(Math.abs))];
    for(const gain of dn.tail.gains)scales.push(scales.at(-1)/Math.abs(gain[0]));
    const test=dn.tail.evaluate(sol.states.map(x=>Float64Array.from(x)),target,false,scales);
    blocks={cut:0,shooting:0,far:0};
    for(let j=0;j<M;j++){
      blocks.cut=Math.max(blocks.cut,Math.abs(sol.states[0][j]-target[j])/scales[0]);
      blocks.far=Math.max(blocks.far,Math.abs(test.end[j])/scales.at(-1));
    }
    for(let n=0;n<1152;n++)for(const v of test.residuals[n])blocks.shooting=Math.max(blocks.shooting,Math.abs(v)/scales[n]);
    if(Math.max(...Object.values(blocks))!==test.norm)throw Error('Original cut, shooting and far norm differ');
  }
  const checkpoint={parameters:sol.parameters"""
    code=once(code,'const checkpoint={parameters:sol.parameters',verify)
    code=once(code,'residual:sol.normalizedResidual,jets:', 'residual:sol.normalizedResidual,blocks,minA:sol.minA,minD:sol.minD,jets:')
    worker.write_text(code)
    for file in (core,worker):
        subprocess.run(['node','--check',file],check=True)


def solve(a,inputs):
    native=a.work/'native-source';chord=a.work/'chord-source'
    instrument(chord/'scripts')
    ext=SCRIPTS/'resume_n4_tail/native_extended'
    subprocess.run([sys.executable,ext/'prepare_recovered_native.py','--source-topic',chord,
        '--dest',native,'--native-cli',a.work/'frozen_flow_batch','--modes','24','--spacing','3',
        '--quadrature','512','--steps','16','--workers','2'],check=True)
    manifest=native/'native-manifest.json';source=a.work/'actual-binding.json';dump(source,inputs['source'])
    cfg=dict(inputs['cfg'],chordMaxCorrections=3,traceFile=str(a.work/'worker-trace.jsonl'))
    config=a.work/'runtime.json';dump(config,cfg)
    events=a.work/'events';events.mkdir()
    root=native/'repro/source-root'
    env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(root),CLOSING_TAIL_CACHE=str(root/'topics/large-amplitude-twist-flex/scripts'),
        VISIBLE_FLEX_NATIVE_MANIFEST=str(manifest),VISIBLE_FLEX_NATIVE_MANIFEST_SHA256=hashfile(manifest),
        VISIBLE_FLEX_NATIVE_RUN_DIR=str(a.work/'native-fields'),VISIBLE_FLEX_SPARSE_PYTHON=sys.executable,
        VISIBLE_FLEX_SPARSE_LINEAR_HELPER=str(SCRIPTS/'nonlinear_tail/m3_sparse_shooting_deliverable/sparse_shooting_linear.py'),
        M3_FULL_GRAPH=str(inputs['graph']),M3_FULL_GRAPH_SHA256=inputs['source']['graph_sha256'],
        M3_FULL_EVENTS=str(events),M3_FULL_SOURCE=str(source))
    env.pop('LD_LIBRARY_PATH',None);env.pop('LD_PRELOAD',None)
    worker=native/'scripts/950f-tail-stage-port-v3.mjs'
    todo=deque([1.]);last=0.;call=0
    with subprocess.Popen(['node','--max-old-space-size=9000',worker,config],env=env,
            stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as proc:
        ready=json.loads(proc.stdout.readline());p=ready['parameters'];port=inputs['port']
        if (ready['event']!='ready' or any(p.get(k)!=v for k,v in port['parameters'].items()) or
                max(abs(a-b)/max(1.,abs(b)) for a,b in zip(ready['linearSlope'],port['linearSlope'],strict=True))>2e-11):
            raise ValueError('The complete physical worker or its 24 original Dirichlet modes differ')
        while todo:
            scale=todo.popleft();call+=1
            req=dict(height=[scale*h for h in inputs['H']],jacobian=scale==1.,audit=scale==1.)
            proc.stdin.write(json.dumps(req,allow_nan=False)+'\n');proc.stdin.flush()
            while True:
                response=json.loads(proc.stdout.readline())
                if response.get('event')!='saved_original_iteration':break
                publish(Path(response['folder']))
            cp=response.get('checkpoint')
            folder=events/f'return-{call:03d}';folder.mkdir()
            packet=dict(config=cfg,request=req,response=response,source=inputs['source'],worker_sha256=hashfile(worker))
            raw=folder/'packet.json.gz'
            raw.write_bytes(gzip.compress((json.dumps(packet,separators=(',',':'),allow_nan=False)+'\n').encode(),mtime=0))
            accepted=response.get('converged') is True
            row=dict(scale=scale,accepted=accepted,failed=response.get('failed'),G=inputs['G'],call=call,
                residual=response.get('residual'),blocks=response.get('blocks'),sha256=hashfile(raw),
                full_original_DN=False,complete_closed_surface=False,source=inputs['source'])
            if accepted:
                if not(0<=row['residual']<cfg['solveTolerance'] and max(row['blocks'].values())<cfg['solveTolerance']
                        and min(response['minA'],response['minD'])>0 and cp['cutHeight']==req['height']
                        and cp['rawNode']==list(range(0,1153,144)) and len(cp['states'])==1153
                        and all(len(x)==48 and all(map(math.isfinite,x)) for x in cp['states'])
                        and cp['rawStates']==[cp['states'][i] for i in cp['rawNode']]):
                    raise ValueError('Incomplete original finite shooting return')
                if scale==1.:
                    J=response['heightJetJacobian'];audit=response['audit']
                    if not (len(J)==74*24 and all(map(math.isfinite,J)) and audit and
                            all(math.isfinite(x) for x in audit.values()) and audit['minLeading']>0 and audit['minD']>0):
                        raise ValueError('Missing full original 74 by 24 response or actual finite tail audit')
                    row.update(full_original_DN=True,audit=audit,mean_jets=[response['jets'][s] for s in ('meanSlopeCorrection','meanSecondCorrection')],
                        nonlinear_slope_minus_linear=max(abs(s-d*h) for s,d,h in zip(response['jets']['slope'],port['linearSlope'],req['height'],strict=True)))
            dump(folder/'return.json',row);publish(folder)
            print(json.dumps(dict(scale=scale,accepted=accepted,G=inputs['G'],residual=row['residual'],full_DN=row['full_original_DN'])),flush=True)
            if accepted:
                last=scale
            else:
                mid=(last+scale)/2
                if mid in (last,scale):
                    raise RuntimeError('No representable intermediate physical height')
                todo.extendleft([scale,mid])
        proc.stdin.write('{"stop":true}\n');proc.stdin.flush();proc.stdin.close()
        if proc.wait()!=0:raise RuntimeError('Original M3 shooting worker did not exit cleanly')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('archive','terminal','work'):
        parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args()
    solve(args,branch_inputs(args.archive,args.terminal))
