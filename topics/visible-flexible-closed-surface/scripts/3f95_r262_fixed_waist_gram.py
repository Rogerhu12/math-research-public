"""Compare a true nonzero fixed-family correction with its separately frozen discovery metric."""
import argparse
from copy import copy
from hashlib import sha256
from importlib.util import module_from_spec,spec_from_file_location
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import BSpline


def local(name):
    path=Path(__file__).with_name(name+'.py')
    spec=spec_from_file_location(name,path)
    module=module_from_spec(spec);spec.loader.exec_module(module)
    return module


G=local('3f95_r262_6c751_frozen_gram')
E=local('3f95_r262_fixed_waist_exact_sum')
C=local('3f95_r262_fixed_waist_certify')


class TwoArchivePosition:
    def __init__(self,native,increment,physical):
        self.native=native
        self.original=native.original
        self.physical=physical
        self.increment=increment
        self.space=copy(native.space)
        d,n,a,_=increment.shape
        self.modes=(a-1)//2
        self.space.spans=n;self.space.modes=self.modes;self.space.time_degree=d-1
        self.space.bs=BSpline(np.arange(-5,n+6,dtype=float)/n,np.eye(n)[np.arange(n+5)%n],
                              5,extrapolate='periodic')

    def six(self,j,x,u,h):
        u=np.asarray(u,dtype=float);x=np.asarray(x,dtype=float)
        raw=self.native.six(j,x,u,h).copy()
        w=np.polynomial.legendre.legvander(2*h/self.space.time_endpoint-1,len(self.increment)-1)[0]
        coeff=np.tensordot(w,self.increment,axes=(0,0))
        radial=self.space.factors(j,x)
        cosine,sine=np.cos(h),np.sin(h)
        rotation=np.array([[cosine,sine,0.],[-sine,cosine,0.],[0.,0.,1.]])
        for k,(a,b) in enumerate(self.native.basis.JET):
            angular=self.native.basis.angular(u-h,self.modes,b)
            raw[k]+=np.einsum('xr,ua,rac->xuc',radial[a],angular,coeff,optimize=True)@rotation
        return raw


def prove(o):
    native,values,identity=E.load(o.factory,o.exterior,o.reference,o.discovery,o.fixed)
    if o.expected_metric and o.expected_metric!=identity['fixed_metric']:
        raise ValueError('supplied frozen metric differs from the exact fixed archive target')
    whole=C.control_digest(values)
    definition=dict(native_physical=identity['native_physical'],corotation_rate=1,
        canonical_basis=identity['basis'],shape=list(values.shape),exact_controls=whole)
    physical=sha256(json.dumps(definition,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    model=SimpleNamespace(controls=values,rate=1.,space=native.space)
    obj=G.Gram(o.exterior,o.arc,model,o.angles,o.nt,reference_controls=native.controls)
    obj.self_rank=True
    with np.load(o.fixed,allow_pickle=False) as z:increment=z['c'].copy()
    direct=TwoArchivePosition(native,increment,physical)
    point=G.direct_check(obj,direct)
    print(json.dumps(dict(stage='separate-physical-archives-vs-exact-periodic-sum',**point,
        discovery_archive=identity['discovery_archive'],fixed_archive=identity['fixed_archive'],
        fixed_metric=identity['fixed_metric']),allow_nan=False),flush=True)
    identities=dict(field=whole,archive=identity['fixed_archive'],physical=physical,
        fixed_metric=identity['fixed_metric'],original_inputs=identity,
        target_uses_discovery_initial_only=True,time_interpolation_order=2*obj.half_order)
    if o.fixture:return dict(**point,**identities)
    return G.cover(obj,o.rad,o.levels,o.goal,identities)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('factory','exterior','reference','discovery','fixed'):
        p.add_argument('--'+k,required=True,type=Path)
    for k,v in [('rad',256),('angles',288),('nt',48),('arc',16000),('levels',5)]:
        p.add_argument('--'+k,type=int,default=v)
    p.add_argument('--expected-metric');p.add_argument('--goal',default='.008')
    p.add_argument('--fixture',action='store_true')
    print(json.dumps(prove(p.parse_args()),allow_nan=False),flush=True)
