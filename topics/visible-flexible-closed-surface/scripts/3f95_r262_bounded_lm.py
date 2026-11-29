#!/usr/bin/env python3
"""Numerically replay the original G12 source packets using bounded storage.

Keep only SHA-256 per source query block. Produce each original packet through
the unchanged evaluator and trig cache, serialize with the historical NPZ method,
check repeated packet bytes, and return fresh arrays through the same NPZ reader.
The same C2 adapter and complete single-band nonlinear LM solve are retained.
"""
import argparse
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import sys

import numpy as np


def load(path):
    spec=importlib.util.spec_from_file_location(path.stem,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def packet_provider(original,counts):
    class Recomputed(original):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,**kwargs)
            self.digests={}
            self.identity=json.dumps(self.src.source_identity,sort_keys=True)
        def __call__(self,z,N):
            if json.dumps(self.src.source_identity,sort_keys=True)!=self.identity:
                raise ValueError('Source identity changed')
            zz=np.asarray(z)
            head=json.dumps({'N':int(N),'shape':zz.shape,'dtype':zz.dtype.str},sort_keys=True).encode()
            key=hashlib.sha256(head+b'\0'+zz.tobytes()).hexdigest()
            packet,target=super().__call__(z,N)
            if packet.dtype!=np.float64 or target.dtype!=np.float64:
                raise ValueError('Expected original binary64 source and metric')
            stream=io.BytesIO()
            np.savez(stream,packet=packet,target=target)
            digest=hashlib.sha256(stream.getbuffer()).hexdigest()
            counts['largest_archive_bytes']=max(counts['largest_archive_bytes'],len(stream.getbuffer()))
            if key in self.digests:
                if digest!=self.digests[key]:
                    raise ArithmeticError('Recomputation changed original packet bytes')
                counts['matching_repeated_blocks']+=1
            else:
                self.digests[key]=digest
                counts['distinct_blocks']+=1
            stream.seek(0)
            with np.load(stream,allow_pickle=False) as archive:
                p,b=archive['packet'],archive['target']
            if p.tobytes()!=packet.tobytes() or b.tobytes()!=target.tobytes():
                raise ArithmeticError('NPZ round trip changed a source value')
            return p,b
    return Recomputed


def main():
    parser=argparse.ArgumentParser(description=__doc__,add_help=False)
    parser.add_argument('--scripts',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a,unused=parser.parse_known_args()
    s=a.scripts.resolve()
    cache=load(s/'2ecf-m12-h2-inplace-cached-lm.py')
    h2=s/'2ecf-m12-h2-inplace-direct-lm.py'
    adapter=s/'2ecf-m12-h2-c2-inplace-lm.py'
    if sha(h2)!=cache.CORE_SHA or sha(adapter)!=cache.C2_SHA:
        raise ValueError('Changed historical H2 core or C2 transfer adapter')
    trig=[]
    counts={'distinct_blocks':0,'matching_repeated_blocks':0,'largest_archive_bytes':0}
    def patch_core(core):
        original=core.load
        def position_module(name,path):
            module=original(name,path)
            if name=='m12_original_warm_core':
                cache.cache_tail_apply(module.TailQueries,trig)
                module.WholePosition=packet_provider(module.WholePosition,counts)
            return module
        core.load=position_module
        return core
    warm='--transfer-receipt' in sys.argv
    if warm:
        entry=load(adapter)
        original=entry.load
        def core_module(label,path):
            core=original(label,path)
            return patch_core(core) if label=='frozen_M12_H2_core' else core
        entry.load=core_module
        sys.argv=[str(adapter),'--h2-core',str(h2),*sys.argv[1:]]
    else:
        entry=patch_core(load(h2))
        sys.argv=[str(h2),*sys.argv[1:]]
    entry.main()
    result=json.loads(a.out.read_text())
    result['script_sha256']=sha(Path(__file__))
    result['schema']='3f95-original-M12-C2-inplace-H2-recomputed-packets-v1'
    result['underlying_C2_source_sha256']=sha(adapter) if warm else None
    result['underlying_G12_core_sha256']=sha(h2)
    result['source_packet_recomputation']=counts
    result['original_trig_cache_receipts']=trig
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps({'field_sha256':result['field_sha256'],'source_packet_recomputation':counts,
        'independent_before':result['independent_observer_before'],
        'independent_after':result['independent_observer_after']}),flush=True)


if __name__=='__main__':
    main()
