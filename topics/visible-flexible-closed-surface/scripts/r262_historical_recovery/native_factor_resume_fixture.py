"""Compare a native factor, direction and scale before and after restoring a checkpoint."""
import hashlib
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

import numpy as np
import lean_native_assembly as slim
import keep_native_factor as keep


def main():
    scripts=slim.io.SOURCE.parent
    journal=slim.load(scripts/'3f95_r262_native_band_journal.py','factor_fixture_journal')
    keep.install(importlib.util,journal,slim.io)
    native=slim.load(scripts/'3f95_r262_paged_original_lapack.py','r262_original_paged_journal')
    core=native.module(scripts,'2ecf-m12-h2-inplace-direct-lm.py')
    rng=np.random.default_rng(913256)
    nr,nc=79,9
    n,width=nr*nc,6*nc
    H=np.asfortranarray(rng.normal(size=(width,n))*.0002)
    H[0]+=2.
    S=rng.normal(size=(nc,6,nr))*.1
    S[:,0]+=1.
    gradient=rng.normal(size=(nr,nc))
    expected=core.factor_solve(np.array(H,order='F'),S,1e-5,gradient)
    with TemporaryDirectory() as t:
        j=journal.Journal(Path(t),'native-factor-full-replay-fixture')
        raw=j.open(H.shape)
        raw[:]=H
        j.done=67
        j.flush()
        original=j.record()
        journal.atomic(j.root/'complete-physical-assembly.json',dict(original_band=original,original_assembly={'fixture':True}))
        j.factoring()
        first=native.solve(core,raw,S,1e-5,gradient)
        def check(result):
            return all(a.tobytes(order='A')==b.tobytes(order='A') for a,b in zip(expected[:3],result[:3]))
        if not check(first):raise ArithmeticError('The native factorization changed')
        j=journal.Journal(Path(t),'native-factor-full-replay-fixture')
        saved=SimpleNamespace()
        if not keep.resume(saved,j,67):raise ValueError('Missing native factor')
        j.factoring()
        later=native.solve(core,saved.normal_band,S,1e-5,gradient.copy())
        if not check(later):raise ArithmeticError('The actual factor changed after reopening')
        bad=gradient.copy()
        bad[20,2]=np.nextafter(bad[20,2],np.inf)
        try:
            native.solve(core,saved.normal_band,S,1e-5,bad)
        except ValueError:
            pass
        else:
            raise AssertionError('A changed physical gradient was accepted')
        print(json.dumps(dict(degrees=n,factor_bytes=expected[1].nbytes,
            initial_and_resumed_factor_direction_scale=True,
            native_direction_sha256=hashlib.sha256(later[0].tobytes()).hexdigest(),
            foreign_gradient_rejected=True)))


if __name__=='__main__':
    main()
