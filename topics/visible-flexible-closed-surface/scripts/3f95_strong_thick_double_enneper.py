"""Whole geometry, held distance and shoulder Gram for the armless double Enneper family.

Every binary operation in the interval path is rounded to both adjacent binary64
values. Transcendental endpoints use rational pi brackets and a Taylor bound.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import json
import math
from pathlib import Path

import numpy as np

down = lambda x: np.nextafter(x, -np.inf)
up = lambda x: np.nextafter(x, np.inf)


class I:
    __array_priority__ = 1000

    def __init__(self, low, high=None):
        self.l = np.asarray(low, dtype=float)
        self.h = self.l if high is None else np.asarray(high, dtype=float)

    @staticmethod
    def co(x):
        return x if isinstance(x, I) else I(x)

    def __add__(self, other):
        o = self.co(other)
        return I(down(self.l + o.l), up(self.h + o.h))

    __radd__ = __add__

    def __neg__(self):
        return I(-self.h, -self.l)

    def __sub__(self, o):
        return self + -self.co(o)

    def __rsub__(self, o):
        return self.co(o) + -self

    def __mul__(self, other):
        o = self.co(other)
        e = [self.l*o.l, self.h*o.h, self.l*o.h, self.h*o.l]
        return I(down(np.minimum.reduce(e)), up(np.maximum.reduce(e)))

    __rmul__ = __mul__

    def __truediv__(self, other):
        o = self.co(other)
        assert np.all(o.l > 0)
        return self * I(down(1/o.h), up(1/o.l))

    def __getitem__(self, key):
        return I(self.l[key], self.h[key])

    def square(self):
        both = self.l*self.h <= 0
        return I(np.where(both, 0, down(np.minimum(self.l*self.l, self.h*self.h))),
                 up(np.maximum(self.l*self.l, self.h*self.h)))

    def sqrt(self):
        assert np.all(self.h >= 0)
        return I(down(np.sqrt(np.maximum(0, self.l))), up(np.sqrt(self.h)))


def rat(x):
    y = float(x)
    return I(down(y), up(y))


# Machin's formula with the 50-term alternating bounds verifies this bracket.
def atan_bounds(n):
    terms = [Q((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(51)]
    return sum(terms[:-1]), sum(terms)


a0, a1 = atan_bounds(5)
b0, b1 = atan_bounds(239)
PILO = Q(3141592653589793238462643383279502884197, 10**39)
PIHI = PILO + Q(1, 10**39)
assert PILO < 16*a0-4*b1 < 16*a1-4*b0 < PIHI
PI = I(rat(PILO).l, rat(PIHI).h)
R = Q(1, 2)
L = Q(29, 20)


def small_trig(x, cosine=False):
    """Horner Taylor for |x|<1.58, with a common absolute remainder."""
    o = 0 if cosine else 1
    z = x.square()
    coeff = [rat(Q((-1)**j, math.factorial(2*j+o))) for j in range(12)]
    q = coeff[-1]
    for c in coeff[-2::-1]:
        q = q*z+c
    if not cosine:
        q = q*x
    assert np.max(np.maximum(abs(x.l), abs(x.h))) < 1.58
    err = rat(Q(158, 100)**24/math.factorial(24)).h
    return q + I(-err, err)


def trig_table(m, k, cosine):
    """A midpoint at (2j+1)k*pi/(2m) followed by a unit-Lipschitz cell remainder."""
    j = np.arange(m, dtype=np.int64)
    numerator = (2*j+1)*k
    if cosine:
        numerator = numerator + m
    reduced = numerator % (4*m)
    sign = np.where(reduced <= 2*m, 1., -1.)
    x = reduced % (2*m)
    x = np.minimum(x, 2*m-x)
    center = small_trig(I(x)*PI/(2*m))*I(sign)
    rad = (PI*k/(2*m)).h
    return (center + I(-rad, rad))[None, :]


def smooth(x):
    return x*x*x*(10+x*(-15+6*x))


def meridian(n):
    x = I(np.arange(n+1))/n
    ang = PI*smooth(x)/2
    c = small_trig(ang, True)
    s = small_trig(ang)
    # Both theta and sin(theta) increase over the exact interval.
    # Round each partial sum, not only the final prefix.
    def integral(g, inc):
        lo = np.zeros(n+1)
        hi = np.zeros(n+1)
        step = rat(L)/n
        il = (g[:-1] if inc else g[1:])*step
        ih = (g[1:] if inc else g[:-1])*step
        for j in range(n):
            lo[j+1] = down(lo[j]+il.l[j])
            hi[j+1] = up(hi[j]+ih.h[j])
        return I(lo, hi)
    ir, iz = integral(c, False), integral(s, True)
    z0 = iz[-1]
    return x, c, s, rat(R)+ir, z0-iz, z0


def shoulder_poly(k, fac):
    h = fac*R**k
    d = L*fac*k*R**(k-1)
    dd = L*L*fac*k*(k-1)*R**(k-2)
    return [h, h+d/5, h+2*d/5+dd/20, Q(0), Q(0), Q(0)]


def values(ctrl, x):
    ret = []
    for step in range(3):
        q = list(map(rat,ctrl))
        for _ in range(len(q)-1):
            q = [(1-x)*a+x*b for a,b in zip(q,q[1:])]
        ret.append(q[0])
        ctrl = [(len(ctrl)-1)*(b-a)/L for a,b in zip(ctrl,ctrl[1:])]
    return ret


def dot(v,w):
    return sum((x*y for x,y in zip(v,w)), I(0))


def norm2(v):
    return sum((x.square() for x in v), I(0))


def cross(v,w):
    return [v[(j+1)%3]*w[(j+2)%3]-v[(j+2)%3]*w[(j+1)%3] for j in range(3)]


def calc(n=1024, m=512):
    x,c,s,r,z,z0 = meridian(n)
    trig = {(k,t):trig_table(m,k,t) for k in (1,3,5,6) for t in (False, True)}
    chi,si = trig[6,True],trig[6,False]
    C,S = trig[3,True],trig[3,False]
    result = []
    w = Q(8,25)
    # Enclose the positive-x upper t=R+8L/25 witness by monotonicity.
    j = int(w*n)
    def at(arr):
        return I(min(arr.l[j],arr.l[j+1]),max(arr.h[j],arr.h[j+1]))
    p = values(shoulder_poly(5, Q(9,20)**2/5), rat(w))[0]
    b = values(shoulder_poly(3, 2*Q(9,20)/3),rat(w))[0]
    X = at(r)-p
    Z = at(z)+b
    maxima = {}
    for label,alpha in [('upper',Q(9,20)),('lower',Q(27,200))]:
        pctrl = shoulder_poly(5,alpha*alpha/5)
        bctrl = shoulder_poly(3,2*alpha/3)
        signs = {}
        def slope(name,y,top=False):
            q = np.max(y.h) if top else np.min(y.l)
            if name in signs:
                q = (max if top else min)(q,signs[name])
            signs[name] = float(q)
        K = rat(Q(31,10))
        for j in range(0,n,16):
            k = min(n,j+16)
            a = I(x.l[j:k],x.h[j+1:k+1])[:,None]
            r0 = I(r.l[j:k],r.h[j+1:k+1])[:,None]
            zc = I(z.l[j+1:k+1],z.h[j:k])[:,None]
            r1 = I(c.l[j+1:k+1],c.h[j:k])[:,None]
            zm = I(s.l[j:k],s.h[j+1:k+1])[:,None]
            Bp = 15*PI*a.square()*(1-a).square()/rat(L)
            rr = [r0,r1,-zm*Bp]
            zz = [zc,-zm,-r1*Bp]
            pp = values(pctrl,a)
            bb = values(bctrl,a)
            def jet(i,nu):
                rr0,zz0,pc,bc=rr[i],zz[i],pp[i],bb[i]
                if nu==0:
                    return [rr0-pc*chi,pc*si,zz0+bc*C]
                if nu==1:
                    return [5*pc*si,rr0+5*pc*chi,-3*bc*S]
                return [-rr0+25*pc*chi,-25*pc*si,-9*bc*C]
            P,V,U,A,B,D = [jet(*ij) for ij in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
            N = cross(V,U)
            area = norm2(N).sqrt()
            e,g,f = norm2(V),norm2(U),dot(V,U)
            l,h,nn = dot(A,N),dot(B,N),dot(D,N)
            slope('area_lower',area)
            slope('norm_upper',norm2(P).sqrt(),True)
            slope('support_lower',dot(P,N)/area)
            for sign in (-1,1):
                d1,d2,f12 = K*area*e+sign*l,K*area*g+sign*nn,K*area*f+sign*h
                slope('curvature_test_first',d1)
                slope('curvature_test_second',d2)
                slope('curvature_test_determinant',d1*d2-f12.square())
            # At the upper terminal orientation the horizontal axis is unchanged
            # (sixfold) and the vertical harmonic changes sign. Lower cap stays
            # fixed and takes its reflected z. Both halves are even in azimuth.
            xx = r0*trig[1,True]-pp[0]*trig[5,True]
            yy = r0*trig[1,False]+pp[0]*trig[5,False]
            zp = zc-bb[0]*C if label=='upper' else -(zc+bb[0]*C)
            slope('held_distance_lower',norm2([xx-X,yy,zp-Z]).sqrt())
        result.append((label,signs))
    # Exact planar Weierstrass cores. Their alpha upper bound is .45.
    q=rat(Q(9,20)*R**2)
    rad=rat(R)*(1+q.square()/5)
    bh=rat(2*Q(9,20)*R**3/3)
    center = dict(norm_upper=float((rad.square()+(z0+bh).square()).sqrt().h),
                  support_lower=float(((z0-bh)*(1-q.square())/(1+q.square())-2*q*rad).l),
                  curvature_upper=float(rat(4*Q(9,20)*R).h),
                  held_distance_lower=float((X-rad).l))
    assert center['norm_upper']<1.43 and center['support_lower']>.32
    assert center['curvature_upper']<3.1 and center['held_distance_lower']>.205
    for name,v in result:
        assert v['area_lower']>0 and v['norm_upper']<1.43 and v['support_lower']>.32,(name,v)
        assert min(v[k] for k in v if k.startswith('curvature_test'))>0,(name,v)
        assert v['held_distance_lower']>.205,(name,v)
    assert (rat(Q(8,25))*rat(Q(31,10))).h<1
    assert (2*rat(Q(143,100))*rat(Q(1,10))).h<.32
    return dict(radial=n,angles=m,phase='all by exact rotations of separate halves',arithmetic='binary64 outward; rational Bernstein and trig remainders',
                source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),shoulders=dict(result),cores=center,
                nucleus_height=[float(z0.l),float(z0.h)],waist_radius=[float(r.l[-1]),float(r.h[-1])],
                witness=[float(X.l),float(X.h),float(Z.l),float(Z.h)],D_upper=2.86,reach_lower=.32,held_lower=.205,
                fixed_lower_half=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--radial',type=int,default=1024)
    ap.add_argument('--angles',type=int,default=512)
    o=ap.parse_args()
    print(json.dumps(calc(o.radial,o.angles),sort_keys=True))
