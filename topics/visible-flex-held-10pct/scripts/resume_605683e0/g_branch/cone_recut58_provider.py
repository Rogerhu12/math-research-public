"""Restore the last real 58-span nonlinear DN when a new prefix height first needs the worker."""
import gzip
import json
from pathlib import Path
import subprocess

from resume import TERMINAL,digest,matching_node_path,once,read,write
from couple_recut import PREFIX,materialize,worker_for


def prepare(archive,terminal,transport,topic,dest,env):
    row=read(transport/'return.json')
    spatial=read(transport/'seed.json.gz')
    source=read(transport/'source.json')
    cfg=read(transport/'config.json')
    pkt=read(terminal/'actual/response_0002.json.gz');r=pkt['response'];cp=r['checkpoint']
    if (row['sha256']!=digest(transport/'seed.json.gz') or row['depth']!=58 or
            spatial['depth']!=58 or spatial['full_depth']!=1152 or spatial['source_height_scale']!=1
            or source['config_sha256']!=digest(transport/'config.json') or r['physicalSpans']!=58
            or r['originalSpans']!=1152 or r['originalFarReached'] is not False or len(cp['states'])!=59
            or cp['rawNode']!=[0] or cp['rawStates']!=[cp['states'][0]]):
        raise ValueError('Expected actual returned cone restriction at 58 physical spans')
    out=dest/'native-provider';out.mkdir()
    scripts=topic/'scripts'
    materialize(scripts,transport/'config.json',out/'metric',[.24])
    if (read(out/'metric/config-0p24.json')!=cfg or digest(scripts/(PREFIX+'weighted.mjs'))!=source['weighted_sha256']
            or digest(scripts/(PREFIX+'base.mjs'))!=source['base_sha256']):
        raise ValueError('Different cone metric')
    worker=worker_for(topic)
    code=once(worker.read_text(),'./closing_weighted_tail.mjs','./'+PREFIX+'weighted.mjs')
    code=once(code,'process.env.Q20_FULL_HEIGHT','process.env.CONE_NATIVE_INITIAL_HEIGHT')
    worker=scripts/(PREFIX+'coupled-58-from-response2.mjs');worker.write_text(code)
    subprocess.run(['node','--check',worker],check=True)
    H=pkt['request']['height']
    transported=dict(spatial,H=H,states=cp['states'],rawNode=cp['rawNode'],rawStates=cp['rawStates'],
                     normalizedResidual=r['residual'],source='actual native response_0002 of 46376693197',
                     source_packet_sha256=digest(terminal/'actual/response_0002.json.gz'))
    f=out/'seed.json.gz';f.write_bytes(gzip.compress((json.dumps(transported,separators=(',',':'),allow_nan=False)+'\n').encode(),mtime=0))
    write(out/'height.json',H)
    config=out/'config.json';write(config,dict(cfg,initialCheckpoint=str(f),maxIterations=32))
    old=read(archive/TERMINAL)
    env.update(PATH=matching_node_path(out,old['response']['checkpoint']['parameters']),
               Q20_LITERAL_GATE=str(out/'literal-first-FJ.json'),Q20_SPATIAL_DEPTH='58',Q20_SPATIAL_SHA=digest(f),
               CONE_NATIVE_INITIAL_HEIGHT=str(out/'height.json'),
               VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND='fourier',VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND='tangent')
    return worker,config


def open_actual(make_native,expected,port):
    native=make_native()
    if (any(native.ready['parameters'].get(k)!=v for k,v in port['parameters'].items())
            or any(native.cut[k]!=port['cut'][k] for k in ('radius','backgroundSlope','backgroundSecond','E','Ep'))
            or native.linearD.tolist()!=port['linearSlope']):
        native.close()
        raise ValueError('Physical parameters of the newly opened DN changed')
    old=expected['response']
    got=native.solve(expected['request']['height'],jacobian=True,audit=False)
    for k in ('residual','jets','heightJetJacobian','minA','minD','meanHeightToCut'):
        if got[k]!=old[k]:
            native.close()
            raise ValueError('Original 58-span second response changed: '+k)
    if got['checkpoint']['states']!=old['checkpoint']['states']:
        native.close()
        raise ValueError('Original 58-span second state changed in transit')
    native.calls=2
    print(json.dumps(dict(event='original_DN_response2_replayed',residual=got['residual'],full_state_shape=[59,48],
                          boundary_jacobian_shape=[74,24])),flush=True)
    return native
