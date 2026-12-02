"""Swap only the position quadrature of the frozen meridian; keep every analytical derivative."""
from functools import lru_cache
import numpy as np
from accurate_meridian import positions
from reference_audit import rot
from phase_kinematics import FrozenShell

class CorrectedField:
    def __init__(self,original):self.original=original
    def __getattr__(self,k):return getattr(self.original,k)
    @lru_cache(maxsize=1024)
    def delta(self,yt):
        y=np.array(yt);r,z,*_=self.original.F.meridian(y);v=positions(y)
        return np.stack((v[:,0]-r,np.zeros_like(y),v[:,1]-z),axis=-1)[:,None,:]
    def jets(self,y,u):
        data=list(self.original.jets(y,u));d=self.delta(tuple(y))
        data[0]+=d;data[2]+=rot(d);data[5]+=rot(rot(d))
        return tuple(data)

class AccurateShell(FrozenShell):
    def __init__(self,source,path,order=768):
        super().__init__(source,path,order);self.field=CorrectedField(self.field)
