"""Reuse the material tangent at the identical field and coordinate frame across hand controls."""
from collections import OrderedDict
from copy import deepcopy
from types import SimpleNamespace

import numpy as np

from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_predict_correct_4f20805d import LoadedControl


class MaterialTangentCache:
    """One G5 source stream owns these entries. Contact, pose and loaded spectra are evaluated separately."""
    def __init__(self,stream,capacity=2):
        self.source=stream
        self.capacity=capacity
        self.entries=OrderedDict()
        self.computations=0
        self.material_hits=0
        self.direction_hits=0

    def __getattr__(self,name):
        return getattr(self.source,name)

    @staticmethod
    def key(x,W):
        return (tuple(x.shape),raw(x),tuple(W.shape),raw(W))

    def tangent(self,x,W):
        key=self.key(x,W)
        if key in self.entries:
            self.material_hits+=1
            h,checks=self.entries.pop(key)
            self.entries[key]=(h,checks)
            return h,deepcopy(checks)
        matrix,checks=self.source.tangent(x,W)
        check(matrix.shape==(W.shape[1],W.shape[1]) and np.isfinite(matrix).all(),
              'Incomplete fine material tangent at the requested shell field')
        # Private, read-only storage prevents a caller assembling the loaded matrix from changing a retained entry.
        saved=np.array(matrix,copy=True);saved.flags.writeable=False
        self.entries[key]=(saved,deepcopy(checks))
        if len(self.entries)>self.capacity:self.entries.popitem(last=False)
        self.computations+=1
        return matrix,checks

    def summary(self):
        return dict(cache_capacity=self.capacity,buffer_bytes=sum(m.nbytes for m,c in self.entries.values()),
                    material_assemblies=self.computations,same_field_material_hits=self.material_hits,
                    mixed_direction_uses_of_same_field_fine_material=self.direction_hits,
                    retained_fields=[k[1] for k in self.entries])


class PathControl(LoadedControl):
    def local_matrix(self,predictor,x,d,guard,validated):
        fine=self.fine_material_rule
        cache=fine.stream
        key=cache.key(x,self.W)
        if predictor is fine or key not in cache.entries:
            return super().local_matrix(predictor,x,d,guard,validated)
        # Keep the mixed-rule objective/gradient and line search. Only its direction receives
        # the higher-order shell derivative at this exact x/W. The base method always rebuilds
        # the finger term using the current angle, active material nodes and finger travels.
        saved_rule=SimpleNamespace(name=fine.name,stream=cache)
        before=cache.material_hits
        matrix,entry=super().local_matrix(saved_rule,x,d,guard,validated)
        if matrix is not None:
            check(cache.material_hits==before+1,'The retained physical material derivative was not used')
            cache.direction_hits+=1
            entry=dict(entry,requested_direction_rule=predictor.name,
                       direction_material_source='exact cached fine shell Hessian at equal x and W',
                       material_x_sha256=key[1],material_W_sha256=key[3],
                       current_angle_radians=float(self.theta),
                       current_contact_reassembled=True,loaded_spectrum_reused=False)
        return matrix,entry
