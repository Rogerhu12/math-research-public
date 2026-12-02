"""Evaluate the unchanged analytic R9009 field with a consistent meridian primitive.

No coefficient, material map definition, or fixed metric is altered.  Only
old per-upper-limit GL64 position evaluation is replaced.  The original
analytical radial derivatives already represent the true integral.
"""
from functools import lru_cache
import numpy as np
from accurate_meridian import positions
from reference_audit import rot
from window_fixed_fit import WindowField

class AccurateWindowField(WindowField):
    @lru_cache(maxsize=2048)
    def meridian_delta(self, yt):
        y=np.asarray(yt);r,z,*_=self.F.meridian(y);p=positions(y)
        return np.stack((p[:,0]-r,np.zeros_like(y),p[:,1]-z),axis=-1)[:,None,:]
    def jets(self,y,u):
        q=list(super().jets(y,u));d=self.meridian_delta(tuple(y))
        q[0]=q[0]+d;q[2]=q[2]+rot(d);q[5]=q[5]+rot(rot(d))
        return tuple(q)
