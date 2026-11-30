"""Use the accepted two-turn shoulder's complete Cartesian ring in the original 1152-span BVP."""
import argparse
import gzip
import json
import math
import os
from pathlib import Path
import subprocess

import numpy as np
from new_metric_dn import CONFIG, GRAPH, MERIDIAN, PHYSICAL, digest, install_nonlinear, write

STATE='a2ce66e463cfd04a72255780e438a15c76381cb7d033ec8bed7627e8c6b4858c'
QUINTIC='149e23ccfa7bbc5233fe692a3ca70300ea7591df5bf193db58d69172a443eed6'


def true_cut(port):
    meta=json.loads((port/'port.json').read_text());f=port/'cut-cartesian.npz'
    assert meta['source_cfg_sha256']==PHYSICAL and meta['cartesian_sha256']==digest(f)
    assert meta['source_state_sha256']==STATE and meta['source_quintic_sha256']==QUINTIC
    assert meta['source_modes']==10 and abs(meta['source_q']-.14125)<1e-15
    assert meta['cut_r']==.295 and meta['cut_w']==.06395095586840946 and meta['signed_height_sign']==-1
    assert meta['physical_angle_count']==4096 and meta['orders']==list(range(2,97,2))
    with np.load(f,allow_pickle=False) as z:
        assert np.array_equal(z['theta'],2*np.pi*np.arange(4096)/4096)
        for name in ('X','Xr','Xt','Xrr','Xrt','Xtt'):
            assert z[name].shape==(4096,3) and np.isfinite(z[name]).all()
        for name,key in [('X','H'),('Xr','Hr'),('Xrr','Hrr')]:
            h=2*(np.fft.rfft(-z[name][:,2])/4096).real[2:97:2]
            assert np.array_equal(h,np.asarray(meta[key]))
    assert meta['original_native_H_difference']<1e-13 and abs(meta['H'][0]+.001211673359738851)<1e-17
    return meta


def gz(file,v):
    tmp=file.with_suffix('.tmp')
    with tmp.open('wb') as f:
        with gzip.GzipFile(filename='',mode='wb',fileobj=f,mtime=0) as z:
            z.write((json.dumps(v,allow_nan=False,separators=(',',':'))+'\n').encode())
    tmp.replace(file)


def run(source,work,port,max_calls):
    run=work/'actual-14125';run.mkdir(parents=True,exist_ok=True);meta=true_cut(port)
    height=np.asarray(meta['H'][:24]); graph=work/'graph/graph.json.gz'
    assert digest(graph)==GRAPH and digest(work/'graph/geometry.json')==MERIDIAN
    worker=install_nonlinear(source,run)
    cfg=json.loads(CONFIG.read_text());cfg.update(traceFile=str(run/'trace.jsonl'),iterationCheckpointFile=str(run/'last-iteration.json.gz'))
    config=run/'native-config.json';write(config,cfg)
    root=source/'repro/source-root';env=dict(os.environ,Q20_NEW_GRAPH=str(graph),Q20_NEW_GRAPH_SHA=GRAPH,
        Q20_NEW_FJ=str(run/'last-actual-FJ.json.gz'),VISIBLE_FLEX_SOURCE_ROOT=str(root),
        CLOSING_TAIL_CACHE=str(root/'topics/large-amplitude-twist-flex/scripts'),
        VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND='fourier',VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND='tangent')
    requested=[.00001,.00003,.00007,.00012,.0002,.00035,.0006,.001,.002,.004,.008,.016,.03,.06,.12,.25,.5,1.]
    last=0.;attempt=0;accepted=[];failure=None
    with (run/'worker.log').open('w') as err,subprocess.Popen(['node','--no-use-std-math-pow','--max-old-space-size=2400',worker,config],
            env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=err,text=True) as proc:
        ready=json.loads(proc.stdout.readline());write(run/'ready.json',ready);params=ready['parameters']
        assert params['depth']==1152 and params['physicalDepth']==8 and ready['cut']['radius']==meta['cut_r'] and ready['cut']['backgroundSlope']==meta['cut_w']
        assert all(params[k]==v for k,v in json.loads(CONFIG.read_text()).items() if k not in ('depth','maxIterations'))
        while requested and attempt<max_calls:
            scale=requested.pop(0);attempt+=1
            definitive=(not accepted or scale==1)
            req=dict(height=(height*scale).tolist(),jacobian=definitive,audit=definitive)
            proc.stdin.write(json.dumps(req)+'\n');proc.stdin.flush()
            line=proc.stdout.readline()
            if not line:raise RuntimeError('Worker stopped before science return')
            row=json.loads(line);cp=row.get('checkpoint');ok=bool(row.get('converged'));F=row.get('fullFJ')
            if ok:
                assert F and F['rows']==55344 and F['flow_jacobian_entries']==2654208 and F['norm']==row['residual']<1e-9
                assert max(row['blocks'].values())==row['residual'] and row['minA']>0 and row['minD']>0
                assert cp['cutHeight']==req['height'] and np.asarray(cp['states']).shape==(1153,48) and np.isfinite(cp['states']).all()
                if definitive:
                    assert len(row['heightJetJacobian'])==1776 and np.isfinite(row['heightJetJacobian']).all()
                    assert row['audit'] and all(map(math.isfinite,row['audit'].values()))
                last=scale;accepted.append(scale)
            file=run/f'call-{attempt:03d}.json.gz'
            gz(file,dict(config_sha256=PHYSICAL,cut_sha256=meta['cartesian_sha256'],scale=scale,request=req,response=row))
            discrepancy=None
            if ok:
                discrepancy=dict(max_slope_gap_to_scaled_prefix=float(np.max(abs(np.asarray(row['jets']['slope'])-scale*np.asarray(meta['Hr'][:24])))),
                                 max_second_gap_to_scaled_prefix=float(np.max(abs(np.asarray(row['jets']['second'])-scale*np.asarray(meta['Hrr'][:24])))))
            event=dict(attempt=attempt,scale=scale,accepted=ok,residual=row.get('residual'),minA=row.get('minA'),minD=row.get('minD'),
                       DN=definitive and ok,audit=row.get('audit'),gap=discrepancy,FJ=F,sha256=digest(file),failure=row.get('error',row.get('failed')))
            with (run/'calls.jsonl').open('a') as f:f.write(json.dumps(event,allow_nan=False)+'\n')
            print(json.dumps(event,allow_nan=False),flush=True)
            if not ok:
                failure=event
                if scale-last<=max(1e-8,.002*max(last,1e-8)):break
                requested[:0]=[(last+scale)/2,scale]
            write(run/'return.json',dict(accepted_scales=accepted,last_accepted=last,full_amplitude=last==1,
                  input_source_modes=10,tail_modes=24,cut_sha256=meta['cartesian_sha256'],last_failure=failure,latest=event))
        proc.stdin.write('{"stop":true}\n');proc.stdin.flush();proc.wait(timeout=45)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source-topic','work','port'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--max-calls',type=int,default=25)
    a=p.parse_args();run(a.source_topic.resolve(),a.work.resolve(),a.port.resolve(),a.max_calls)


if __name__=='__main__':main()
