"""True nested periodic quintic refinement, with exact coefficient roundoff.

The rational i/n knots are the defining model. This is not interpolation at
samples. Legendre and Fourier columns are injected without reinterpretation.
Every new dyadic coefficient is compared with the exact rational two-scale
coefficient; the reported C0 transfer bound covers the entire space and time.
"""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from math import comb
from pathlib import Path

import numpy as np


def upward(q):
    y = float(q)
    return float(np.nextafter(y, np.inf)) if Q.from_float(y) < q else y


def prolong(c, spans, modes, time_degree):
    oldt, oldn, olda, xyz = c.shape
    oldm = (olda-1)//2
    ratio = spans // oldn
    if (xyz != 3 or olda != 2*oldm+1 or spans != ratio*oldn or ratio < 1
            or ratio & (ratio-1) or modes < oldm or time_degree+1 < oldt):
        raise ValueError('spaces must be nested by dyadic meridian refinement and added angular/time columns')
    exact = np.array([Q.from_float(float(v)) for v in c.ravel()],dtype=object).reshape(c.shape)
    n = oldn
    while n < spans:
        nxt = np.full((oldt,2*n,olda,3),Q(0),dtype=object)
        for j in range(n):
            for l in range(7):
                # N_i^n(q)=B_5(nq+5-i), hence k=2i+l-5.
                nxt[:,(2*j+l-5)%(2*n)] += exact[:,j]*Q(comb(6,l),32)
        exact = nxt
        n *= 2
    expanded = np.full((time_degree+1,spans,2*modes+1,3),Q(0),dtype=object)
    expanded[:oldt,:,0] = exact[:,:,0]
    expanded[:oldt,:,1:oldm+1] = exact[:,:,1:oldm+1]
    expanded[:oldt,:,modes+1:modes+oldm+1] = exact[:,:,oldm+1:]
    refined = np.array([float(v) for v in expanded.ravel()]).reshape(expanded.shape)
    error = np.array([abs(Q.from_float(float(v))-q) for v,q in zip(refined.ravel(),expanded.ravel(),strict=True)],dtype=object).reshape(expanded.shape)
    # |P_k(t)|<=1; |cos|,|sin|<=1; the periodic B-spline weights
    # are nonnegative with sum 1. L1 in XYZ bounds Euclidean norm.
    bound = Q(0)
    for k in range(time_degree+1):
        bound += max(sum(error[k,r].ravel(),Q(0)) for r in range(spans))
    report = dict(old_shape=list(c.shape),new_shape=list(refined.shape),
                  C0_transfer_error_upper=upward(bound),
                  exact_error_numerator=str(bound.numerator),exact_error_denominator=str(bound.denominator),
                  coefficient_difference_max=upward(max(error.ravel())),
                  mathematical_rule='exact-rational-cardinal-two-scale-mask-binomial-6-over-32',
                  pointwise_interpolation=False)
    return refined,report


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--field',type=Path)
    p.add_argument('--out',type=Path)
    p.add_argument('--spans',type=int,default=48)
    p.add_argument('--modes',type=int,default=13)
    p.add_argument('--time-degree',type=int,default=5)
    p.add_argument('--fixture',action='store_true')
    o=p.parse_args()
    if o.fixture:
        rng=np.random.default_rng(418)
        c=rng.normal(size=(4,24,19,3))*.003
    else:
        with np.load(o.field,allow_pickle=False) as z:
            if (str(z['metric'])!='R395-original-angular-mean' or str(z['parent'])!='13b7ec9a-cooriented'
                    or not bool(z['periodic'])):
                raise ValueError('foreign physical field')
            c=z['c'].copy();saved={k:z[k].copy() for k in z.files if k!='c'}
    d,report=prolong(c,o.spans,o.modes,o.time_degree)
    report.update(parent=hashlib.sha256(np.asarray(c,dtype='<f8').tobytes()).hexdigest(),
                  field=hashlib.sha256(np.asarray(d,dtype='<f8').tobytes()).hexdigest())
    if o.fixture:
        spec=importlib.util.spec_from_file_location('waist',Path(__file__).with_name('3f95_root_complete_waist_positions.py'))
        b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
        a0=b.Space(c.shape[1],(c.shape[2]-1)//2,c.shape[0]-1)
        a1=b.Space(o.spans,o.modes,o.time_degree)
        qs=np.r_[np.linspace(0,1,73),np.arange(24)/24,np.nextafter(np.arange(24)/24,1.)]
        us=np.linspace(.017,2*np.pi-.011,31)
        hs=np.linspace(0,b.END,9)
        errors=[]
        for order in range(3):
            x0=np.einsum('hk,xr,ua,kraC->hxuC',a0.time(hs),a0.bs(qs,order),b.angular(us,a0.modes),c,optimize=True)
            x1=np.einsum('hk,xr,ua,kraC->hxuC',a1.time(hs),a1.bs(qs,order),b.angular(us,a1.modes),d,optimize=True)
            errors.append(float(np.max(abs(x1-x0))))
        report['actual_q_jet_discrepancy']=errors
        if max(errors)>1e-8:raise ArithmeticError(('periodic refinement orientation',errors))
    else:
        saved.update(spans=o.spans,modes=o.modes,time_degree=o.time_degree)
        np.savez(o.out,c=d,**saved)
    print(json.dumps(dict(stage='actual-periodic-waist-refinement',**report)),flush=True)


if __name__=='__main__':main()
