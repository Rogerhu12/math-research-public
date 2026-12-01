"""Reload a precise two-sided azimuthal graph field and its original metric."""
import importlib.util
import json
import hashlib
from pathlib import Path
import numpy as np

spec=importlib.util.spec_from_file_location('graph',Path(__file__).with_name('3f95_strong_waist_rich_polar_graph_cone.py'))
G=importlib.util.module_from_spec(spec);spec.loader.exec_module(G)
C=G.C

def load_family(position,reference,overlay,archive,*,expected_archive=None,expected_coefficient=None):
    archive=Path(archive)
    with np.load(archive,allow_pickle=False) as z:
        co=z['c'];ks=z['ks']
        b=G.Radial(float(z['left']),float(z['right']),int(z['spans']))
        if co.shape!=(2,b.spans-1,len(ks)) or not np.isfinite(co).all():raise ValueError('invalid polar graph')
        f=G.Family(position,reference,overlay,b,co,ks)
        if str(z['previous'])!=f.previous.physical or str(z['reference'])!=f.original.metric_id:raise ValueError('unrelated complete parent or target')
        if str(z['source'])!=C.F.sha(Path(G.__file__)):raise ValueError('changed scientific evaluator')
        cid=hashlib.sha256(co.tobytes()).hexdigest();raw=C.F.sha(archive)
        if expected_archive and raw!=expected_archive:raise ValueError('different archive')
        if expected_coefficient and cid!=expected_coefficient:raise ValueError('different physical coefficients')
        f.identity=dict(parent=f.previous.physical,geometry_source=str(z['source']),metric=f.original.metric_id,
            archive=raw,coefficient=cid,left=b.left.hex(),right=b.right.hex(),spans=b.spans,frequencies=ks.tolist())
        f.physical=hashlib.sha256(json.dumps(f.identity,sort_keys=True).encode()).hexdigest()
        return f


