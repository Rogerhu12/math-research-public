"""Bounded per-geometry cache of unchanged radial and angular factors used by Q151Geometry._shoulder."""
from collections import OrderedDict
from functools import lru_cache
from types import FunctionType, MethodType

import numpy as np


def attach_shoulder_factors(geometry, max_bytes=64*2**20):
    original=geometry._shoulder.__func__
    scope=original.__globals__
    source_inverse,source_fourier,source_core=(scope[k] for k in ('_inverse_phi','_fourier','_core'))
    representation=geometry.rep
    geometry_data=geometry.data
    tables=OrderedDict()
    stats=dict(hits=0,misses=0,table_bytes=0,peak_table_bytes=0,limit_bytes=int(max_bytes))
    def readonly(result):
        for a in result if isinstance(result,tuple) else (result,):a.flags.writeable=False
        return result

    class Radial:
        jets=representation.jets
        @lru_cache(48)
        def value(self,shape,encoded,order):
            return readonly(representation(np.frombuffer(encoded,np.float64).reshape(shape),order))
        def __call__(self,x,k):
            if x.dtype!=np.float64:return representation(x,k)
            return self.value(x.shape,x.tobytes(),k)

    class Geometry:
        L=geometry.L
        data=geometry_data
        rep=Radial()

    @lru_cache(768)
    def inverse_value(us,ub,es,eb):
        return readonly(source_inverse(np.frombuffer(ub,np.float64).reshape(us),np.frombuffer(eb,np.float64).reshape(es)))
    def inverse(u,e):
        if u.dtype!=np.float64 or e.dtype!=np.float64 or e.size!=1 or u.size>128:
            return source_inverse(u,e)
        return inverse_value(u.shape,u.tobytes(),e.shape,e.tobytes())

    @lru_cache(384)
    def core_value(shape,encoded):
        theta=np.frombuffer(encoded,np.float64).reshape(shape)
        return readonly(source_core(theta,geometry_data['core_frequencies'],geometry_data['core_coefficients']))
    def core(theta,freq,coeff):
        if theta.dtype!=np.float64 or theta.size>128 or freq is not geometry_data['core_frequencies'] or coeff is not geometry_data['core_coefficients']:
            return source_core(theta,freq,coeff)
        return core_value(theta.shape,theta.tobytes())

    lookup={'sin':np.sin,'cos':np.cos}
    def trig(name,a):
        if a.dtype!=np.float64 or a.nbytes>2**20 or max_bytes<=0:return lookup[name](a)
        key=(name,a.shape,a.tobytes())
        if key in tables:
            stats['hits']+=1;tables.move_to_end(key);return tables[key]
        stats['misses']+=1
        v=readonly(lookup[name](a));cost=2*a.nbytes+256
        while tables and stats['table_bytes']+cost>max_bytes:
            _,old=tables.popitem(last=False);stats['table_bytes']-=2*old.nbytes+256
        if cost<=max_bytes:
            tables[key]=v;stats['table_bytes']+=cost
            stats['peak_table_bytes']=max(stats['peak_table_bytes'],stats['table_bytes'])
        return v

    class TrigCache:
        def sin(self,a):return trig('sin',a)
        def cos(self,a):return trig('cos',a)
        def __getattr__(self,name):return getattr(np,name)

    def with_globals(func, **change):
        g=dict(func.__globals__);g.update(change)
        return FunctionType(func.__code__,g,func.__name__,func.__defaults__,func.__closure__)
    fourier=with_globals(source_fourier,np=TrigCache())
    optimized=with_globals(original,_fourier=fourier,_core=core,_inverse_phi=inverse)
    holder=Geometry()
    def shoulder(self,s,u):
        if self is not geometry or self.rep is not representation or self.data is not geometry_data:
            return original(self,s,u)
        return optimized(holder,s,u)
    geometry._shoulder=MethodType(shoulder,geometry)
    return stats
