"""The thirteen supported q151 radial slope controls, all relative to the same frozen base profile."""
import hashlib
import json
from fractions import Fraction as F

import numpy as np

# Each triple gives the kind and exact rational material support in thousandths.
WINDOWS = (
    ('absolute',50,250), ('relative',100,280), ('absolute',100,280),
    ('absolute',18,100), ('absolute',150,285), ('absolute',200,285),
    ('absolute',30,160), ('absolute',65,220), ('absolute',45,120),
    ('absolute',120,200), ('absolute',200,250), ('absolute',30,70),
    ('absolute',240,285),
)
SUPPORT = [(kind,F(a,1000),F(b,1000)) for kind,a,b in WINDOWS]
BASE = 'e4591df0fd113d235ea9f5f8cefab4a5aed3b6e2ebdc5048b73f3e230963ca6e'
PORT = '7bde99a871b4abac6fc398c49c2d60843b80fdb1518145c56d407461a716e81c'

def metric_key(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def specification(cells,coefficients):
    if metric_key(cells)!=BASE or len(coefficients)!=len(SUPPORT):
        raise ValueError('Expected the frozen e459 log profile and thirteen coefficients')
    rows=[[kind,str(l),str(u),str(F(float(alpha)))] for (kind,l,u),alpha in zip(SUPPORT,coefficients)]
    return dict(base_metric=BASE,log_bernstein=cells,macro_affine=dict(basis='64*s^3*(1-s)^3',relative_direction='minus_frozen_w_times_basis',windows=rows))

def modification(r,w0,wp0,coefficients):
    """Return delta w and delta w_r without composing windows with one another."""
    dw=np.zeros_like(r);dwp=np.zeros_like(r)
    for coeff,(kind,left,right) in zip(coefficients,SUPPORT,strict=True):
        if not coeff:continue
        l=float(left);u=float(right);mask=(l<r)&(r<u)
        s=(r[mask]-l)/(u-l)
        b=64*s**3*(1-s)**3
        bp=192*s**2*(1-s)**2*(1-2*s)/(u-l)
        if kind=='relative':
            dw[mask]-=coeff*w0[mask]*b
            dwp[mask]-=coeff*(wp0[mask]*b+w0[mask]*bp)
        else:
            dw[mask]+=coeff*b;dwp[mask]+=coeff*bp
    return dw,dwp

def install_background(model,coefficients):
    """Return its original background for metric derivatives in the fixed thirteen directions."""
    background=model.background
    def actual(t):
        r,w0,A=background(t)
        wp0=A*w0/r
        dw,dwp=modification(r,w0,wp0,coefficients)
        changed=(dw!=0)|(dwp!=0)
        if not changed.any():return r,w0,A
        w=w0+dw
        if np.any(w[changed]<=0):raise FloatingPointError('The positive-slope normalized chart lost its domain')
        a=A.copy();a[changed]=r[changed]*(wp0[changed]+dwp[changed])/w[changed]
        return r,w,a
    model.background=actual
    return background
