"""Fingerprint the actual host and literal 16-span R452 producer without altering its numerical operations."""
import argparse
import ctypes
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import platform
import sys
from types import SimpleNamespace

import numpy as np
import scipy


def digest_array(a):
    return hashlib.sha256(np.ascontiguousarray(a,dtype='<f8').view(np.uint8)).hexdigest()


def digest_file(path):
    with path.open('rb') as file:
        return hashlib.file_digest(file,'sha256').hexdigest()


def emit(stage,**data):
    print(json.dumps(dict(stage=stage,**data),allow_nan=False),flush=True)


def runtime():
    import scipy.linalg
    # Loading SciPy's standard BLAS module makes both resident BLAS libraries visible.
    libraries={}
    for line in Path('/proc/self/maps').read_text().splitlines():
        filename=line.split()[-1]
        path=Path(filename)
        if 'openblas' not in path.name.lower() or not path.is_file() or filename in libraries:
            continue
        lib=ctypes.CDLL(str(path))
        desc=dict(filename=path.name,sha256=digest_file(path))
        for key in ('config','corename'):
            for func in ('scipy_openblas_get_'+key+'64_','scipy_openblas_get_'+key,'openblas_get_'+key):
                read=getattr(lib,func,None)
                if read:
                    read.argtypes=[]
                    read.restype=ctypes.c_char_p
                    desc[key]=read().decode()
                    break
        libraries[filename]=desc
    processor=next((l.split(':',1)[1].strip() for l in Path('/proc/cpuinfo').read_text().splitlines()
                    if l.startswith('model name')),'unreported')
    cfg=np.__config__.CONFIG.get('Build Dependencies',{}).get('blas',{})
    core=np._core._multiarray_umath
    emit('actual-R452-numerical-runtime',python=sys.version,numpy=np.__version__,scipy=scipy.__version__,
         processor=processor,glibc=platform.libc_ver(),dispatch=list(core.__cpu_dispatch__),
         cpu_features={k:v for k,v in core.__cpu_features__.items() if v},
         blas=[libraries[k] for k in sorted(libraries)],numpy_blas_build=cfg.get('openblas configuration'),
         forced={k:os.environ.get(k) for k in ('OPENBLAS_CORETYPE','OPENBLAS_NUM_THREADS','NPY_DISABLE_CPU_FEATURES')})
    # The samples are exact binary-rational literals. Report only scalar hashes.
    x=np.arange(-1008,1009,dtype=float)/128
    signed=np.arange(-1008,1009,dtype=float)*2.**-19
    emit('physical-elementary-fingerprints',sin=digest_array(np.sin(x)),cos=digest_array(np.cos(x)),
         hypot=digest_array(np.hypot(x,signed[::-1])),norm=float(np.linalg.norm(x)).hex())


def fit(output):
    path=Path(__file__).with_name('3f95_short_waist_cooriented_full_xyz.py')
    spec=spec_from_file_location('original_cooriented_fit',path)
    m=module_from_spec(spec)
    spec.loader.exec_module(m)
    initialize=m.Grid.__init__
    def stamped(self,*args,**kwargs):
        initialize(self,*args,**kwargs)
        emit('actual-R452-input-grid',points=len(self.l),root_sha=digest_array(args[1].bs),
             knots_sha=digest_array(self.S.arc.edges),length=float(self.S.L).hex(),cartesian_six=[digest_array(z) for z in self.init],
             inverse_reference_tangent_lengths=[digest_array(self.l),digest_array(self.m)])
    m.Grid.__init__=stamped
    old=m.lsmr
    def solve(*args,**kwargs):
        x=old(*args,**kwargs)
        emit('actual-R452-sparse-solve',rhs=digest_array(args[1]),solution=digest_array(x[0]),iters=x[2])
        return x
    m.lsmr=solve
    m.run(SimpleNamespace(spans=16,degree=13,steps=8,rad=33,angles=74,warm=None,out=output))
    emit('actual-R452-archive-fingerprint',source=digest_file(path),archive=digest_file(output))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--out',type=Path)
    o=p.parse_args()
    runtime()
    if o.out:
        fit(o.out)
