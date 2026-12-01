"""Preserve the genuine position passed to the original nonlinear observer."""
import hashlib
import os
from pathlib import Path
import tempfile

import numpy as np


def capture(path,basis,coeff):
    with tempfile.NamedTemporaryFile(prefix='actual-trial-',suffix='.npz',dir=path,delete=False) as f:
        tmp=Path(f.name)
        try:
            np.savez_compressed(f,coefficients=coeff,unit_knots=basis.knots,planar_modes=basis.pm,vertical_modes=basis.zm)
            f.flush()
            os.fsync(f.fileno())
        except BaseException:
            tmp.unlink(missing_ok=True)
            raise
    try:
        with tmp.open('rb') as data:
            identity=hashlib.file_digest(data,'sha256').hexdigest()
        target=path/('nonlinear-trial-'+identity+'.npz')
        if not target.exists():
            os.rename(tmp,target)
            print('original nonlinear observer position',identity,flush=True)
    finally:
        tmp.unlink(missing_ok=True)


def install(api,directory):
    directory=Path(directory)
    directory.mkdir(parents=True,exist_ok=True)
    loader=api.spec_from_file_location
    def observe_module(name,path,*args,**kwargs):
        spec=loader(name,path,*args,**kwargs)
        if name!='3f95_r262_external_training' or Path(path).name!='3f95_r262_external_training.py':
            return spec
        run=spec.loader.exec_module
        def initialize(mod):
            run(mod)
            build=mod.observatory
            def factory(stream):
                evaluate=build(stream)
                def observed(basis,nodes,weights,background,coeff,N,block=24):
                    capture(directory,basis,coeff)
                    return evaluate(basis,nodes,weights,background,coeff,N,block)
                return observed
            mod.observatory=factory
        spec.loader.exec_module=initialize
        return spec
    api.spec_from_file_location=observe_module
