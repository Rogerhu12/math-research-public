"""Exact piecewise radial polynomials for the thirteen-control tail, including overlap with the relative window."""
from fractions import Fraction as F
from math import comb, lcm
import numpy as np

from affine_macro_model import BASE, SUPPORT, metric_key, specification
from bernstein_laurent import Poly
from fixed_laurent import FixedPoly

EDGES=tuple(sorted(set(v for _,a,b in SUPPORT for v in (a,b))))

def decode(spec, field):
    if spec.get('base_metric')!=BASE or metric_key(spec)!=field['geometry'].item():
        raise ValueError('Field and complete affine metric differ')
    cells=spec['log_bernstein']; C=field['coefficients'].copy()
    if specification(cells,C)!=spec:
        raise ValueError('Unsupported windows or inconsistent exact control coefficients')
    return cells,list(map(F,C))

def atoms(l,u):
    x=[l]+[v for v in EDGES if l<v<u]+[u]
    return zip(x,x[1:])

def restricted(p,left,width):
    """Compose the exact local power polynomial with z=left+width*t, t in [0,1]."""
    if left==0 and width==1:return p
    n=len(p.a);matrix=[]
    for k in range(n):
        matrix.append([F(0) if j<k else comb(j,k)*left**(j-k)*width**k for j in range(n)])
    den=lcm(*(v.denominator for row in matrix for v in row))
    A=np.array([[v.numerator*(den//v.denominator) for v in row]for row in matrix],dtype=object)
    return Poly(A@p.a,p.den*den)

def to_fixed(p):
    v=np.array([[F(a,p.den) for a in row]for row in p.a],dtype=object)
    return FixedPoly.rational(v)

def scalar_range(p):
    if p.a.shape[1]!=1:raise ValueError('Expected a radial scalar')
    n=len(p.a)-1
    c=[sum(F(comb(i,k)*p.a[k,0],comb(n,k)*p.den) for k in range(i+1)) for i in range(n+1)]
    return min(c),max(c)

def background(l,u,k,R,controls):
    """Return exact w and w_r on an atom; variable t=(r-l)/(u-l)."""
    l,u,R=map(F,(l,u,R));d=u-l
    if any(l<v<u for v in EDGES):raise ValueError('Split at every support endpoint')
    rad=Poly.rational([[l],[d]])
    zz=rad*rad*(1/R**2)
    w0=k*rad*(1-F(2,3)*zz+F(1,5)*zz*zz); w=w0
    for (kind,a,b),alpha in zip(SUPPORT,controls,strict=True):
        if not alpha or u<=a or l>=b:continue
        s=(rad-a)*(1/(b-a));v=s*(1-s);B=64*v*v*v
        w=w-alpha*w0*B if kind=='relative' else w+alpha*B
    return w,w.radial_derivative(d)

def regular_bounds(l,u,k,R,controls):
    lo=[];hi=[];lp=[];hp=[]
    for a,b in atoms(l,u):
        w,wp=background(a,b,k,R,controls);wa,wb=scalar_range(w);da,db=scalar_range(wp)
        candidates=[wval/rad for wval in (wa,wb) for rad in (a,b)]
        lo.append(min(candidates));hi.append(max(candidates));lp.append(da);hp.append(db)
    return min(lo),max(hi),min(lp),max(hp)
