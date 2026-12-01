"""Reopen an exact ordered chain of physical corrections with a common initial surface."""
import hashlib
import json
from fractions import Fraction
from importlib import import_module
from pathlib import Path

import numpy as np

L=import_module('3f95_r262_same_initial_physical_layers')


class BasisView:
    """Expose the immutable allocation basis while evaluating the actual parent."""
    def __init__(self,parent,native):
        self.parent=parent
        self.controls=native.controls
        self.basis=native.basis
        self.rate=native.rate
        self.identity={**parent.identity,'source_time_domain':native.identity['source_time_domain']}

    def __getattr__(self,name):
        return getattr(self.parent,name)


view=BasisView


def chain(definition, native, inputs=()):
    path=Path(definition).resolve()
    meta=json.loads(path.read_bytes())
    if L.digest(inputs[1])!=meta['parent_archive']:raise ValueError('wrong native archive')
    parent=native
    if 'parent_definition' in meta:
        p=path.parent/meta['parent_definition']
        if p.resolve()==path or L.digest(p)!=meta['parent_definition_sha']:
            raise ValueError('physical predecessor differs')
        parent=chain(p,native,inputs)
    if meta['parent_physical']!=parent.physical:raise ValueError('foreign preceding surface')
    direction=None
    if meta['method']=='zero-time-Legendre':
        p=path.parent/meta['layer_file']
        if L.digest(p)!=meta['layer_archive']:raise ValueError('layer archive differs')
        with np.load(p,allow_pickle=False) as z:
            direction=z['direction']
            if str(z['base'])!=native.identity['full_coefficients'] or str(z['direction_sha'])!=hashlib.sha256(direction.astype('<f8').tobytes()).hexdigest():
                raise ValueError('physical displacement or underlying original basis differs')
    made=L.Family(view(parent,native),direction,Fraction(*meta['alpha']),meta['method'],Fraction(*meta['width']))
    if made.physical!=meta['physical']:raise ValueError('composition digest mismatch')
    return made


def load_family(definition,*inputs):
    native=L.local('3f95_r262_frozen_discovery_family').load_family(*inputs)
    return chain(definition,native,inputs)
