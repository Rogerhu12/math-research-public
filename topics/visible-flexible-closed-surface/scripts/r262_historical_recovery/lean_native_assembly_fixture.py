"""Compare every native band byte against a separate detached assembly."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace

import numpy as np
from scipy.sparse import csr_matrix

import lean_native_assembly as slim


scripts=slim.io.SOURCE.parent
journal=slim.load(scripts/'3f95_r262_native_band_journal.py','journal')
assembly=slim.load(scripts/'2ecf-m12-complete-gram-assembly-only.py','assembly')
external=slim.load(scripts/'3f95_r262_external_training.py','external')
rows=67
radial_controls=15
pm=np.arange(-3,4)*3+1
zm=np.arange(4)*3
modes=np.r_[pm,zm]
channels=len(modes)
linear=SimpleNamespace(N=64,block=24,bandwidth=5,nodes=np.arange(rows))
linear.shape=(rows*linear.N*3,radial_controls*channels)
linear.basis=SimpleNamespace(pm=pm,zm=zm,modes=modes,nb=radial_controls,na=channels)
rng=np.random.default_rng(20261201)
radial=np.zeros((rows,radial_controls))
for index in range(rows):
    first=index//8
    radial[index,first:first+6]=rng.normal(size=6)
linear.B0=csr_matrix(radial)
linear.B1=csr_matrix(radial*2.73)
linear.factors={int(k):(rng.normal(size=(6,radial_controls)),rng.normal(size=(6,radial_controls))) for k in np.unique(abs(modes))}
linear.Xs=rng.normal(size=(rows,linear.N,3))
linear.Xt=rng.normal(size=(rows,linear.N,3))
linear.bb=.5+rng.random((rows,linear.N))
linear.weight=rng.normal(size=(rows,linear.N))
linear.sig='nonzero-fixture'
linear.hashes={}
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    linear.dir=root/'native'
    linear.dir.mkdir()
    for index,first in enumerate(range(0,rows,linear.block)):
        fields={key:getattr(linear,key)[first:first+linear.block] for key in ('Xs','Xt','bb','weight')}
        linear.hashes[index]=tuple(external.digest(field) for field in fields.values())
        np.savez_compressed(linear.dir/f'batch-{index:04d}.npz',**fields,index=index,binding=linear.sig)
    original=assembly.CompleteGramNormalAssemblyOnly(linear)
    expected=hashlib.sha256(original.normal_band.tobytes(order='F')).hexdigest()
    spool=journal.Journal(root,'standalone-nonzero-fixture')
    slim.capture(linear,spool,scripts,['fixture'],handoff=False)
    worker=subprocess.run([sys.executable,'-u',str(Path(slim.__file__).resolve()),str(spool.root),'--only-assemble'],check=True)
    report=json.loads(spool.state.read_text())
    if report['sha256']!=expected or report['done']!=rows:
        raise ArithmeticError('Native band changed under separate capture and process')
    print(json.dumps(dict(rows=rows,native_band_bytes=original.normal_band.nbytes,sha256=expected,all_bytes_equal=True)))
