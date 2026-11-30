"""Generate the actual M24 operator of the low-curvature q20 tail on all 1152 spans."""
import argparse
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
GEOMETRY=SCRIPTS/'geometry_605683e0_cone'
sys.path.insert(0,str(GEOMETRY))
from full_branch import install as install_original
from physical_worker import materialize, PREFIX
from resume import digest, once

CONFIG=GEOMETRY/'reach_tenth_tail.json'
PHYSICAL='6d838a020a439d130010569986af80a980550bc4781219ede80044fecc94fa9b'
GRAPH='e84793443f7cb7a9f53a9da613e09cf825d9b26f40b65453ff9bb1bb73eee2e7'
MERIDIAN='9180a0b616e7b1555810ccc12e1503c1b92157693de1dac4331740471227068e'


def write(file, value):
    file.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')


def install_physical(source,work):
    s=source/'scripts'
    materialize(s,CONFIG,work/'reconstructed-cone',[.295])
    base=s/(PREFIX+'base.mjs'); weights=s/(PREFIX+'weighted.mjs')
    assert digest(base)=='70f307aae197bc0e2892ab0915093a6281311f8f04a519667c4d84545001a67f'
    assert digest(weights)=='03e86290902b80c0325fe7f21987159e7a10714bb73e43033ad67783f5721f2c'
    assert digest(s/'950f-tail-subdivision.mjs')=='e44317579d483147aa7fe73b086aba059695aa0f675b831c178902a2c0cb62e6'
    packed=s/(PREFIX+'new-tail-packed.mjs');physical=s/(PREFIX+'new-tail-weights.mjs')
    packed.write_text('import {PackedPointCache} from '+json.dumps((HERE/'packed_cache.mjs').as_uri())+';\n'+once(
        base.read_text(),'const cache=new Map();entry.point=x=>','const cache=new PackedPointCache();entry.point=x=>'))
    original="'./"+base.name+"'"
    code=weights.read_text()
    assert code.count(original)==2
    physical.write_text(code.replace(original,"'./"+packed.name+"'"))
    for file in (packed,physical):subprocess.run(['node','--check',file],check=True)
    return physical


def graph_run(source,work):
    physical=install_physical(source,work)
    subprocess.run(['node','--no-use-std-math-pow','--expose-gc','--max-old-space-size=128','--max-semi-space-size=4',
                    HERE/'new_metric_graph.mjs',source,CONFIG,work/'graph',physical],check=True)


def install_nonlinear(source,work):
    physical=install_physical(source,work);s=source/'scripts'
    worker=install_original(s);core=s/(PREFIX+'all-core.mjs')
    loader="""import { readFileSync as readNewFile } from 'node:fs';
import { gunzipSync as unzipNewGraph } from 'node:zlib';
import { createHash as hashNewGraph } from 'node:crypto';
function recoveredLowCurvatureGraph(){
 const bytes=readNewFile(process.env.Q20_NEW_GRAPH);
 if(hashNewGraph('sha256').update(bytes).digest('hex')!==process.env.Q20_NEW_GRAPH_SHA)throw Error('Different low-curvature full graph');
 const encoded=JSON.parse(unzipNewGraph(bytes));
 function rows(a,n){
  if(a.length!==n)throw Error('Incomplete native stable graph');
  return a.map(s=>{const b=Buffer.from(s,'base64');if(b.byteLength!==24*8)throw Error('Incomplete native mode row');
   return Float64Array.from({length:24},(_,i)=>b.readDoubleLE(8*i));});
 }
 return {graphs:rows(encoded.graphs,1153),gains:rows(encoded.gains,1152)};
}
"""
    code='import {fingerprint} from '+json.dumps((HERE/'frequency_fingerprint.mjs').as_uri())+';\n'+loader+core.read_text()
    code=once(code,'buildStableStageGraphs(physical,stages,{modes:M,spacing,linearFar,linearSteps})','recoveredLowCurvatureGraph()')
    code=once(code,'const ev=evaluate(states,target,true,scales);last=ev;',"""const ev=evaluate(states,target,true,scales);
   if(it===0 || ev.norm<(opts.tolerance??1e-10)){
     const receipt={iteration:it,norm:ev.norm,minA:ev.minA,minD:ev.minD,...fingerprint(ev,states,target,scales,graphs[depth])};
     globalThis.newMetricFJ=receipt;
     if(globalThis.saveNewMetricFJ)globalThis.saveNewMetricFJ(receipt,states,target);
   }
   last=ev;""")
    code=once(code,'history,normalizedResidual:last.norm,minA:last.minA,minD:last.minD,',
              'history,normalizedResidual:last.norm,minA:last.minA,minD:last.minD,fullFJ:globalThis.newMetricFJ,')
    core.write_text(code)
    code=once(worker.read_text(),'./'+PREFIX+'weighted.mjs','./'+physical.name)
    code=once(code,'blocks,minA:sol.minA','blocks,fullFJ:sol.fullFJ,minA:sol.minA')
    code=once(code,'const D=[];',"""if(process.env.Q20_NEW_AUDIT_PACKET){
 const bytes=fs.readFileSync(process.env.Q20_NEW_AUDIT_PACKET);
 assert.equal(createHash('sha256').update(bytes).digest('hex'),process.env.Q20_NEW_AUDIT_SHA);
 const packet=JSON.parse(zlib.gunzipSync(bytes));const cp=packet.response.checkpoint;
 assert.equal(packet.response.converged,true);assert.ok(packet.response.residual<1e-9);
 assert.equal(cp.states.length,1153);assert.deepEqual(cp.cutHeight,packet.request.height);
 assert.equal(cp.parameters.constructor,'cone_605683e0_v1');assert.equal(cp.parameters.curvatureBound,cfg.curvatureBound);
 const result=dn.audit({states:cp.states},cfg.auditSteps);
 console.log(JSON.stringify({audit:result,packet_sha256:process.env.Q20_NEW_AUDIT_SHA,stages:1152,steps:cfg.auditSteps}));process.exit(0);
}
globalThis.saveNewMetricFJ=(receipt,states,target)=>{
 const finalPath=process.env.Q20_NEW_FJ;
 const data={receipt,target:Array.from(target),states:states.map(v=>Array.from(v))};
 fs.writeFileSync(finalPath+'.tmp',zlib.gzipSync(JSON.stringify(data)));fs.renameSync(finalPath+'.tmp',finalPath);
};\nconst D=[];""")
    worker.write_text(code)
    for file in (core,worker):subprocess.run(['node','--check',file],check=True)
    return worker


def signed_cut(dat,port_provenance):
    provenance=json.loads(port_provenance.read_text())
    assert provenance['tail_config_sha256']==PHYSICAL and provenance['cartesian_sha256']==digest(dat)
    assert provenance['rCut']==.295 and provenance['wCut']==.06395095586840946
    assert provenance['physical_shoulder'] and provenance['new_core_sha256']
    with np.load(dat,allow_pickle=False) as z:
        theta=z['theta'];assert theta.shape==(4096,) and np.allclose(theta,2*np.pi*np.arange(4096)/4096,rtol=0,atol=2e-14)
        for key in ('F','Fr','Ftheta','Frr','Frtheta','Fthetatheta'):
            assert z[key].shape==(4096,3) and np.isfinite(z[key]).all()
        h=-2*(np.fft.rfft(z['F'][:,2])/4096)[2:49:2].real
    return h,provenance


def solve(source,work,cartesian,provenance,scale,audit,tag):
    graph=work/'graph/graph.json.gz';port=json.loads((work/'graph/linear-port.json').read_text())
    assert digest(graph)==GRAPH==port['graph_sha256'] and digest(work/'graph/geometry.json')==MERIDIAN
    assert port['config_sha256']==PHYSICAL and port['modes']==24 and port['stages']==1152
    if cartesian:
        h,cut=signed_cut(cartesian,provenance); h=h*scale
    else:
        assert provenance is None and scale==1;h=np.zeros(24);cut=None
    run=work/tag;run.mkdir(exist_ok=True,parents=True)
    worker=install_nonlinear(source,run)
    cfg=json.loads(CONFIG.read_text());cfg.update(traceFile=str(run/'trace.jsonl'),iterationCheckpointFile=str(run/'last-iteration.json.gz'))
    config=run/'native-config.json';write(config,cfg)
    root=source/'repro/source-root';env=dict(os.environ,Q20_NEW_GRAPH=str(graph),Q20_NEW_GRAPH_SHA=GRAPH,
        Q20_NEW_FJ=str(run/'native-FJ-states.json.gz'),VISIBLE_FLEX_SOURCE_ROOT=str(root),
        CLOSING_TAIL_CACHE=str(root/'topics/large-amplitude-twist-flex/scripts'),
        VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND='fourier',VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND='tangent')
    req=dict(height=h.tolist(),jacobian=True,audit=audit);write(run/'request.json',req)
    with (run/'worker.log').open('w') as err,subprocess.Popen(['node','--no-use-std-math-pow','--max-old-space-size=1500',
         worker,config],env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=err,text=True) as proc:
        line=proc.stdout.readline()
        if not line:raise RuntimeError('Native worker failed before ready. See '+str(run/'worker.log'))
        ready=json.loads(line);write(run/'ready.json',ready);p=ready['parameters']
        assert p['constructor']=='cone_605683e0_v1' and p['depth']==1152 and p['physicalDepth']==8
        assert ready['cut']['radius']==.295 and ready['cut']['backgroundSecond']==0 and ready['cut']['backgroundSlope']==cfg['wCut']
        assert all(p[k]==v for k,v in json.loads(CONFIG.read_text()).items() if k not in ('depth','maxIterations'))
        assert np.max(np.abs(np.asarray(ready['linearSlope'])-port['D']))<4e-12
        proc.stdin.write(json.dumps(req)+'\n');proc.stdin.flush()
        line=proc.stdout.readline()
        if not line:raise RuntimeError('Native worker stopped before returning DN. See '+str(run/'worker.log'))
        result=json.loads(line)
        packet=run/'native-response.json.gz';body=(json.dumps(dict(request=req,response=result),separators=(',',':'),allow_nan=False)+'\n').encode()
        with packet.open('wb') as f:
            with gzip.GzipFile(filename='',fileobj=f,mode='wb',mtime=0) as z:z.write(body)
        proc.stdin.write('{"stop":true}\n');proc.stdin.flush();proc.wait(timeout=45)
    if not result.get('converged'):raise ValueError('Native nonlinear solve failed: '+str(result.get('error',result.get('residual'))))
    J=np.asarray(result['heightJetJacobian']); states=np.asarray(result['checkpoint']['states'])
    assert J.shape==(1776,) and np.isfinite(J).all() and states.shape==(1153,48) and np.isfinite(states).all()
    assert result['residual']<1e-9 and max(result['blocks'].values())==result['residual']
    FJ=result['fullFJ'];assert FJ['rows']==55344 and FJ['flow_jacobian_entries']==1152*48*48 and FJ['norm']==result['residual']
    if audit:assert result['audit'] and all(map(math.isfinite,result['audit'].values()))
    D=np.diag(J.reshape(74,24)[:24])
    summary=dict(config_sha256=PHYSICAL,graph_sha256=GRAPH,cartesian_provenance=cut,scale=scale,zero=cartesian is None,
        fullFJ=FJ,residual=result['residual'],minA=result['minA'],minD=result['minD'],blocks=result['blocks'],
        native_slope_diagonal=D.tolist(),linear_high_accuracy_slope=port['D'],DN_entries=J.size,audit=result['audit'],
        mean_height=result['meanHeightToCut'],mean_slope=result['jets']['meanSlope'],mean_second=result['jets']['meanSecond'],
        packet_sha256=digest(packet))
    if cartesian is None:
        assert np.count_nonzero(states)==0 and result['minA']==1 and result['minD']==1
        summary['continuous_zero_field']='Q=L=0 on the analytic rotational solution. A=D=S²=1 at every material radius and real angle.'
    write(run/'summary.json',summary);print(json.dumps(summary),flush=True)


def audit_only(source,work):
    baseline=work/'zero-dn';old=json.loads((baseline/'summary.json').read_text())
    packet=baseline/'native-response.json.gz';assert digest(packet)==old['packet_sha256'] and old['zero']
    graph=work/'graph/graph.json.gz';assert digest(graph)==GRAPH
    run=work/'zero-audit';run.mkdir(parents=True,exist_ok=True)
    worker=install_nonlinear(source,run);root=source/'repro/source-root'
    env=dict(os.environ,Q20_NEW_GRAPH=str(graph),Q20_NEW_GRAPH_SHA=GRAPH,Q20_NEW_AUDIT_PACKET=str(packet),
        Q20_NEW_AUDIT_SHA=old['packet_sha256'],VISIBLE_FLEX_SOURCE_ROOT=str(root),CLOSING_TAIL_CACHE=str(root/'topics/large-amplitude-twist-flex/scripts'),
        VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND='fourier',VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND='tangent')
    with (run/'worker.log').open('w') as err:
        r=subprocess.run(['node','--no-use-std-math-pow','--max-old-space-size=1500',worker,CONFIG],
            env=env,stdout=subprocess.PIPE,stderr=err,text=True,check=True)
    result=json.loads(r.stdout)
    assert result['packet_sha256']==old['packet_sha256'] and result['steps']==32 and result['stages']==1152
    assert result['audit'] and all(map(math.isfinite,result['audit'].values()))
    write(run/'summary.json',result);print(json.dumps(result),flush=True)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source-topic',type=Path,required=True);p.add_argument('--work',type=Path,required=True)
    p.add_argument('--task',choices=['graph','zero-dn','zero-audit','cut-dn'],required=True)
    p.add_argument('--cartesian',type=Path);p.add_argument('--cut-provenance',type=Path);p.add_argument('--scale',type=float,default=1)
    a=p.parse_args();source=a.source_topic.resolve();work=a.work.resolve();work.mkdir(exist_ok=True,parents=True)
    assert digest(CONFIG)==PHYSICAL and 0<a.scale<=1
    if a.task=='graph':graph_run(source,work);return
    if a.task=='zero-audit':audit_only(source,work);return
    assert bool(a.cartesian)==bool(a.cut_provenance)==(a.task=='cut-dn')
    solve(source,work,a.cartesian,a.cut_provenance,a.scale,a.task!='zero-dn',a.task)


if __name__=='__main__':main()
