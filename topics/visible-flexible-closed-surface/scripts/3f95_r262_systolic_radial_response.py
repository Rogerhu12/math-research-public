"""Complete physical C2 radial response on chart 2 of the actual R461 input."""
from fractions import Fraction
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
import numpy as np


def rise(x):
    t=np.clip(x,0.,1.)
    return (t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2,60*t*(1-t)*(1-2*t))


def shoulder(v):
    a,av,avv=rise(10*(v-.5))
    b,bv,bvv=rise(10*(1-v))
    return a*b,10*(av*b-a*bv),100*(avv*b-2*av*bv+a*bvv)


class Family:
    def __init__(self,parent,amount):
        self.parent=parent;self.m=parent.m;self.space=parent.space;self.original=parent.original
        self.amount=Fraction(amount)
        if parent.physical!='93b111b587060a1b09e5738d0c5945dd656b836055b71752f0874fbbff770b87' or not -Fraction(2,10**6)<=self.amount<=0:
            raise ValueError('expected the R461 field and its enclosed deformation bracket')
        self.identity=dict(source=sha256(Path(__file__).read_bytes()).hexdigest(),
            actual_parent=parent.physical,initial_metric=self.original.metric_id,
            amplitude=str(self.amount),chart=2,time_domain=[0.,self.space.time_endpoint])
        self.physical=sha256(json.dumps(self.identity,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        for k in ('material_angular_nodes','material_radial_nodes','collar','mark','manifest','rf','flat'):
            if hasattr(parent,k):setattr(self,k,getattr(parent,k))

    def six(self,j,x,u,h):
        old=self.parent.six(j,x,u,h)
        if j!=2 or h==0.:return old
        t=float(h)/self.space.time_endpoint
        if not 0<=t<=1:raise ValueError('outside registered time domain')
        x=np.asarray(x,float);u=np.asarray(u,float)
        z,zv,zvv=shoulder(x)
        cr=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
        ct=np.column_stack((-np.sin(u),np.cos(u),np.zeros_like(u)))
        d=np.stack([w[:,None,None]*angular[None,:,:] for w,angular in
            ((z,cr),(zv,cr),(z,ct),(zvv,cr),(zv,ct),(-z,cr))])
        return old+float(self.amount)*t*d


def load_family(amount,*inputs):
    parent=import_module('3f95_r262_frozen_discovery_family').load_family(*inputs)
    return Family(parent,Fraction(amount))

