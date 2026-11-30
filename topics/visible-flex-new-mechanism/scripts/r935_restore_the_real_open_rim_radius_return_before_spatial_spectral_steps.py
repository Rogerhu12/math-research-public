"""Restore the measured 47-step shell after the physical-radius trial and retain its actual partners."""
from hashlib import sha256
import json
from pathlib import PurePosixPath
from zipfile import ZipFile
import numpy as np

from r885_complete_named_scientific_operands import raw,sha
from r935_restore_the_measured_synchronized_cap_and_frames_before_a_new_radius import receive
from r935_independent_spatial_wings_and_complete_ordered_contacts import Pair


def restore(F,c,files):
    W,budget,hist,src=receive(F,c,files[:-1])
    m=c['radius_terminal'];p=files[-1]
    if p.stat().st_size!=m['size'] or sha256(p.read_bytes()).hexdigest()!=m['sha256']:
        raise ValueError('different terminal archive of the physical-radius search')
    with ZipFile(p) as z:
        names=[f for f in z.namelist() if PurePosixPath(f).name=='summary.json']
        if len(names)!=1:raise ValueError('expected the physical-radius summary')
        a=json.loads(z.read(names[0]))
    original=sha(raw(W.tag()))
    if (a['initial_scene']!=original or a['scene']!=original or a['material']!=F.tag() or
        not np.array_equal(a['cap_q'],W.q) or a['accepted'] or a['trials'] or
        [sum(a['calls'].values()),sum(a['costs'].values())]!=m['charged']):
        raise ValueError('mismatched terminal pose, scientific counts or original registered map')
    held=a['held'][-1]
    if held['scene']!=original:raise ValueError('the independent radius-return shell differs')
    S=Pair(W,W);hist=[held['whole']['peak'],*hist]
    info=dict(scene=original,source=m,restored=src,steps=src['inherited_steps'],radius_trials=0,
              independent_hemispheres_initially_identical=True)
    return S,budget,list({sha(raw(h)):h for h in hist}.values()),info
