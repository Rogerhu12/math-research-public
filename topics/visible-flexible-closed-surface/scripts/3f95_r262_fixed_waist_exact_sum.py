"""Recover a rate-one fixed-target field as the exact sum of its two Cartesian tensors.

The discovery archive defines both its moving physical contribution and the metric
frozen at its initial phase. The subsequent fixed archive supplies an independent
moving contribution. Conversion to the common cardinal space stays rational.
"""
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import lcm
from pathlib import Path
import json

import numpy as np


def local(name):
    path=Path(__file__).with_name(name+'.py')
    spec=spec_from_file_location(name,path)
    module=module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def dilation_weights(factor):
    """Coefficients of (1+z+...+z**(factor-1))**6 divided by factor**5."""
    if factor<1:
        raise ValueError('positive cardinal dilation required')
    numbers=[1]
    for _ in range(6):
        new=[0]*(len(numbers)+factor-1)
        for k,count in enumerate(numbers):
            for j in range(factor):
                new[k+j]+=count
        numbers=new
    return [Fraction(v,factor**5) for v in numbers]


def rational_values(c):
    if c.dtype==object:
        if any(not isinstance(v,Fraction) for v in c.flat):
            raise ValueError('inhomogeneous exact control array')
        return c
    if c.dtype.kind!='f' or c.dtype.itemsize!=8 or not np.isfinite(c).all():
        raise ValueError('expected finite binary64 controls')
    return np.vectorize(lambda v:Fraction(float(v)),otypes=[object])(c)


def combine(*tensors):
    if not tensors or any(c.ndim!=4 or min(c.shape)<1 or c.shape[-1]!=3
                          or c.shape[2]%2!=1 for c in tensors):
        raise ValueError('expected complete time/radial/Fourier/Cartesian tensors')
    spans=lcm(*(c.shape[1] for c in tensors))
    layers=max(c.shape[0] for c in tensors)
    modes=max((c.shape[2]-1)//2 for c in tensors)
    out=np.full((layers,spans,2*modes+1,3),Fraction(0),dtype=object)
    for c in tensors:
        c=rational_values(c)
        n=c.shape[1];m=(c.shape[2]-1)//2;factor=spans//n
        weights=dilation_weights(factor)
        for i in range(n):
            for k,w in enumerate(weights):
                j=(factor*i+k-5*(factor-1))%spans
                # Sine slots follow all cosines of the destination, not those
                # of this source. Legendre slots are already nested.
                out[:len(c),j,:m+1]+=w*c[:,i,:m+1]
                out[:len(c),j,1+modes:1+modes+m]+=w*c[:,i,1+m:1+2*m]
    return out


def load(factory,exterior,reference,discovery,fixed):
    factory,exterior,reference,discovery,fixed=map(Path,
            (factory,exterior,reference,discovery,fixed))
    native=local('3f95_r262_r447_candidate_diameter').load_field(
        factory,exterior,reference,discovery)
    frozen_factory=Path(__file__).with_name('3f95_r262_frozen_discovery_family.py')
    inputs=[factory,discovery,reference,exterior,exterior,reference]
    parent_sha=digest(discovery)
    expected={
        'parent_kind':'complete-registered-world-family-Cartesian-time',
        'parent_archive':parent_sha,'metric_archive':parent_sha,
        'parent_physical':native.physical,'metric':native.original.metric_id,
        'parent_factory':digest(frozen_factory),
        'parent_inputs':json.dumps([digest(p) for p in inputs],separators=(',',':')),
        'parent_identity':json.dumps(native.identity,sort_keys=True,separators=(',',':')),
        'correction_frame':'Q(h) Cartesian at u-h',
        'basis_rotation_rate_source':digest(Path(__file__).with_name('3f95_r262_corotating_rate.py'))}
    with np.load(fixed,allow_pickle=False) as z:
        if native.rate!=1. or float(z['basis_rotation_rate'])!=1. or not bool(z['periodic']):
            raise ValueError('different physical frame or periodicity')
        if float(z['phase_end'])!=native.space.time_endpoint or not np.array_equal(z['roots'],native.m.bs):
            raise ValueError('different phase interval or meridian')
        if 'fixed_target_refinement' in z and str(z['fixed_target_refinement'].item()).lower()!='true':
            raise ValueError('the second archive is not a fixed-metric correction')
        for key,value in expected.items():
            if key not in z or str(z[key].item())!=value:
                raise ValueError('different fixed field input: '+key)
        c=z['c']
        if c.shape!=(int(z['time_degree'])+1,int(z['spans']),1+2*int(z['modes']),3):
            raise ValueError('control shape does not match the actual archive')
        increment=sha256(np.ascontiguousarray(c,dtype='<f8').tobytes()).hexdigest()
        exact=combine(native.controls,c)
    identity=dict(native_physical=native.space.parent.physical,
        discovery_family=native.physical,discovery_archive=parent_sha,
        discovery_coefficients=native.original.definition['full_c_sha256'],
        fixed_archive=digest(fixed),fixed_increment=increment,fixed_metric=native.original.metric_id,
        rotation_rate=1,common_shape=list(exact.shape),
        basis='uniform periodic cardinal quintic, Legendre in normalized time, cosines then sines',
        source=digest(__file__))
    return native,exact,identity


def fixture():
    from math import comb,factorial
    def forward(c,q,order):
        n=c.shape[1]
        ans=np.full((len(c),c.shape[2],3),Fraction(0),dtype=object)
        x=n*q
        floor_x=x.numerator//x.denominator
        for j in range(floor_x,floor_x+6):
            z=x+5-j
            b=sum((-1)**k*comb(6,k)*max(Fraction(0),z-k)**(5-order) for k in range(7))
            ans+=Fraction(n**order,factorial(5-order))*b*c[:,j%n]
        return ans
    def make(degrees,n,m,seed):
        a=np.empty((degrees,n,2*m+1,3),dtype=float)
        for t,r,h,d in np.ndindex(a.shape):
            value=(t+3)*(13*r-5*h+7*d+seed)+r*h+3*h*d+r*r
            a[t,r,h,d]=value/8192.
        return a
    coarse,other=make(2,3,2,17),make(4,4,3,-27)
    fine=combine(coarse,other)
    if fine.shape!=(4,12,7,3):
        raise ArithmeticError('common space')
    # Both raw knot sides, all knot values including the periodic seam,
    # and a strict interior of every fine span. Compute the cells directly
    # with the truncated-power formula; no dilation weights enter forward.
    checks=0
    for q in sorted(set(Fraction(k,12) for k in range(13))|
                    set(Fraction(3*k+2,36) for k in range(12))|
                    set(Fraction(k,12)+u*Fraction(1,2**35) for k in range(13) for u in (-1,1))):
        for d in (0,1,2):
            a,b=forward(rational_values(coarse),q,d),forward(rational_values(other),q,d)
            expected=b.copy()
            expected[:2,:3]+=a[:,:3]
            expected[:2,4:6]+=a[:,3:5]
            actual=forward(fine,q,d)
            if not np.array_equal(expected,actual):
                raise ArithmeticError(('exact cardinal/Legendre/Fourier comparison',str(q),d))
            checks+=actual.size
    return dict(common_shape=list(fine.shape),exact_value_first_second_comparisons=checks)


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('--fixture',action='store_true')
    for name in ('factory','exterior','reference','discovery','fixed'):
        p.add_argument('--'+name,type=Path)
    a=p.parse_args()
    if a.fixture:
        print(json.dumps(fixture(),allow_nan=False))
    else:
        if any(getattr(a,k) is None for k in ('factory','exterior','reference','discovery','fixed')):
            p.error('all five archives/source arguments are required')
        _,_,identity=load(a.factory,a.exterior,a.reference,a.discovery,a.fixed)
        print(json.dumps(identity,sort_keys=True,allow_nan=False))
