"""Resume a completed native DPB factor and solution before nonlinear observation."""
from pathlib import Path
import hashlib
import json
import os

import numpy as np


def array_sha(a):
    a=np.ascontiguousarray(a)
    return hashlib.sha256(memoryview(a).cast('B')).hexdigest()


class RetainedFactor:
    def __init__(self,journal,record):
        self.journal=journal
        self.record=record


def resume(assembly,journal,rows):
    path=journal.root/'native-factor-complete.json'
    if not path.is_file() or (journal.root/'checked-original-direction-six-trials-missed.json').is_file():
        return False
    saved=json.loads(path.read_text())
    if not journal.band.exists():
        return False
    rec=saved['original_band']
    if saved['binding']!=journal.root.name or rec['done']!=rows:
        raise ValueError('Foreign native factor checkpoint')
    journal.done=rec['done']
    journal.shape=tuple(rec['shape'])
    assembly.receipt=saved['original_assembly']
    assembly.normal_band=RetainedFactor(journal,saved)
    return True


def install(api,jmodule,io):
    loader=api.spec_from_file_location
    active={}
    original_factoring=jmodule.Journal.factoring
    def start(self):
        active['journal']=self
        return original_factoring(self)
    jmodule.Journal.factoring=start
    def hooked(name,path,*args,**kwargs):
        spec=loader(name,path,*args,**kwargs)
        if name!='r262_original_paged_journal':
            return spec
        run=spec.loader.exec_module
        def load(mod):
            run(mod)
            calculate=mod.solve
            if os.environ.get('R262_TILED_NATIVE_FACTOR')=='1':
                import native_band_file_columns
                calculate=native_band_file_columns.solve
            def solve(core,band,bands,lam,gradient):
                j=active['journal']
                keys=dict(binding=j.root.name,lambda_step=float(lam),gradient_sha256=array_sha(gradient),h2_sha256=array_sha(bands))
                bundle=j.root/'native-direction-and-scale.npz'
                if isinstance(band,RetainedFactor):
                    info=band.record
                    if any(info.get(k)!=v for k,v in keys.items()) or jmodule.sha(bundle)!=info['direction_archive_sha256']:
                        raise ValueError('Foreign saved native direction')
                    with j.band.open('rb') as f:
                        if io.streamed(f)!=info['factor_sha256']:
                            raise ValueError('Incomplete saved native factor')
                    factor=np.memmap(j.band,mode='r',dtype='float64',shape=j.shape,order='F')
                    with np.load(bundle,allow_pickle=False) as z:
                        direction,scale=z['direction'],z['scale']
                    print('reusing authenticated original native DPB solve',info['factor_sha256'],flush=True)
                    return direction,factor,scale,info['linear_solve']
                direction,factor,scale,report=calculate(core,band,bands,lam,gradient)
                if factor.ctypes.data!=band.ctypes.data:
                    raise ArithmeticError('The returned factor does not share the native band')
                band.flush()
                os.fsync(j.file.fileno())
                with j.band.open('rb') as f:
                    factor_sha=io.streamed(f)
                tmp=bundle.with_suffix('.writing')
                with tmp.open('wb') as f:
                    np.savez_compressed(f,direction=direction,scale=scale)
                    f.flush()
                    os.fsync(f.fileno())
                os.replace(tmp,bundle)
                original=json.loads((j.root/'complete-physical-assembly.json').read_text())
                info=dict(**keys,**original,direction_archive_sha256=jmodule.sha(bundle),factor_sha256=factor_sha,linear_solve=report)
                jmodule.atomic(j.root/'native-factor-complete.json',info)
                print('saved original native DPB before nonlinear observation',factor_sha,flush=True)
                return direction,factor,scale,report
            mod.solve=solve
        spec.loader.exec_module=load
        return spec
    api.spec_from_file_location=hooked
