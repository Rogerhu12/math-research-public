"""R942 matched old and symmetric added turns on the same physical arclength."""
from functools import lru_cache
from math import comb
import numpy as np
from continuous_dwell_material_jets import Jet, sqrt, tanh
from continuous_dwell_arc_primitives import Polynomial, integral
from nonplanar_dwell_arc import LiftedArc as OriginalArc, lower_positive_control, even_order, RADIUS

INDICES = (3, 28, 8, 23, 15, 16, 5, 26, 11, 20, 13, 18)
DEGREE = 30


def net(coefficients):
    return Jet(*[np.stack([getattr(c, key) for c in coefficients]) for key in ("v", "d", "dd")])


def coefficients(jet):
    return [Jet(v, d, dd) for v, d, dd in zip(jet.v, jet.d, jet.dd)]


def linear_map(matrix, jet):
    return Jet(*[matrix @ a for a in (jet.v, jet.d, jet.dd)])


@lru_cache(maxsize=None)
def elevation(n, N):
    return np.array([[comb(n, j)*comb(N-n, i-j)/comb(N, i) if 0 <= i-j <= N-n else 0.
                      for j in range(n+1)] for i in range(N+1)])


@lru_cache(maxsize=None)
def restrict_four(n):
    # Each row is a convex de Casteljau evaluation of the original net.
    def split(rows):
        left = []; right = []
        while len(rows) > 1:
            left.append(rows[0]); right.append(rows[-1])
            rows = (rows[:-1]+rows[1:])*.5
        return np.stack(left+[rows[0]]), np.stack([rows[0]]+right[::-1])
    first = split(np.eye(n+1))
    return np.concatenate([part for half in first for part in split(half)])


def upper(x):
    # The normalization uses a real reference only; it cancels algebraically.
    y = linear_map(restrict_four(len(x.v)-1), x)
    order = even_order(len(y.v)+1)
    eps = 1.e-15
    ref = np.maximum(eps, np.max(abs(y.v.real), axis=0))
    t = (y/ref)**order
    total = Jet(np.sum(t.v, axis=0)+(eps/ref)**order,
                np.sum(t.d, axis=0), np.sum(t.dd, axis=0))
    return ref*(total**(1/order))


@lru_cache(maxsize=None)
def product_rows(n, m):
    rows = []
    for k in range(n+m+1):
        i = np.arange(max(0,k-m),min(k,n)+1)
        j = k-i
        weight = np.array([comb(n,int(a))*comb(m,int(b))/comb(n+m,k) for a,b in zip(i,j)])
        rows.append((i,j,weight))
    return rows


def product(x, y):
    vals=[]; ds=[]; dds=[]
    for i,j,w in product_rows(len(x.v)-1,len(y.v)-1):
        weight=w[:,None]
        vals.append(np.sum(weight*x.v[i]*y.v[j],axis=0))
        ds.append(np.sum(weight*(x.d[i]*y.v[j]+x.v[i]*y.d[j]),axis=0))
        dds.append(np.sum(weight*(x.dd[i]*y.v[j]+2*x.d[i]*y.d[j]+x.v[i]*y.dd[j]),axis=0))
    return Jet(np.stack(vals),np.stack(ds),np.stack(dds))


def whole_integral(x):
    return Jet(*[np.mean(v,axis=0) for v in (x.v,x.d,x.dd)])


def derivative(x):
    n=len(x.v)-1
    return Jet(*[n*np.diff(v,axis=0) for v in (x.v,x.d,x.dd)])


class SymmetricArc(OriginalArc):
    def __init__(self,base,free,endpoint_mass,length,old_word,new_word,phase):
        super().__init__(base,free,endpoint_mass,length,old_word,phase)
        old=Jet(*self.P.cf)
        W=[0*self.span for _ in range(DEGREE+1)]
        if len(new_word) not in (6,8,10,12):
            raise ValueError("incorrect number of symmetric interior modes")
        for m,raw in zip(INDICES,new_word):
            h=phase*tanh(raw)
            W[m-1]=W[m-1]+h
            W[m]=W[m]-h
        w=net(W)
        uw=upper(w); vw=upper(derivative(w))
        # C and S are complete integrals of the actual polynomial slopes.
        cross=whole_integral(product(old,w)); square=whole_integral(product(w,w))
        s0=self.integral_square
        avail=endpoint_mass/(2*length+endpoint_mass)-s0
        if np.any(avail.v.real <= 0):
            raise ArithmeticError("lost R942 physical squared-slope budget")
        density=lower_positive_control([Jet(v,d,dd) for v,d,dd in zip(*base.P.cf)])
        extra=free*density/(3*base.k)
        room=sqrt(extra*(2*RADIUS+extra))/(RADIUS*(RADIUS+extra))
        terms=(16*uw**2,(4*vw/(self.span*room))**2,(4*cross/avail)**2,2*square/avail)
        self.gamma=1/sqrt(1+sum(terms))
        self.response_terms=tuple(v.v.real for v in terms)
        self.cross_integral=cross
        self.added_square=square
        self.squared_room=avail
        # When the complete added word, including angular and design directions,
        # is zero, the old finite position and both original derivatives apply.
        if not (np.any(w.v) or np.any(w.d) or np.any(w.dd)):
            return
        P=linear_map(elevation(len(old.v)-1,DEGREE),old)+self.gamma*w
        p=coefficients(P)
        self.P=Polynomial(p)
        self.Pv=Polynomial(coefficients(derivative(P)))
        i_coeff=integral(coefficients(product(P,P)))
        self.I=Polynomial(i_coeff)
        self.J=Polynomial(integral(p))
        self.integral_square=i_coeff[-1]
        self.c=self.span/(1-self.integral_square)
        self.half_cost=self.c*self.integral_square
        self.new_length=self.span+2*self.half_cost
        # OriginalArc supplies the old bound. The old derivative share never
        # exceeds aQ/4; the added derivative uses its own actual enclosure.
        old_derivative_bound=self.span*room/4
        derivative_bound=old_derivative_bound+self.gamma*vw
        self.curvature_bound=sqrt(1/(RADIUS+extra)**2+4*derivative_bound**2/self.span**2)
