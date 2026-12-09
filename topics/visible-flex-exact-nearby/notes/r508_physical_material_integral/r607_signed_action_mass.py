"""Signed R607 action, endpoint slope, and curvature secant from the saved wave tape."""
import hashlib
import json
import sys
from decimal import Decimal as D, getcontext
from pathlib import Path

import numpy as np

getcontext().prec = 60
ROOT = (4.671418214845624, 6.230920331077978)


def number(x):
    if isinstance(x, (np.floating, float)):
        return D.from_float(float(x))
    return D(x)


class Box:
    def __init__(self, a, b=None):
        self.lo = number(a)
        self.hi = self.lo if b is None else number(b)
        if self.lo > self.hi:
            raise ValueError((self.lo, self.hi))

    def __add__(self, other):
        b = box(other)
        return Box((self.lo+b.lo).next_minus(), (self.hi+b.hi).next_plus())

    __radd__ = __add__

    def __neg__(self):
        return Box(self.hi.copy_negate(), self.lo.copy_negate())

    def __sub__(self, other):
        return self + (-box(other))

    def __rsub__(self, other):
        return box(other) + (-self)

    def __mul__(self, other):
        b = box(other)
        v = [i*j for i in (self.lo, self.hi) for j in (b.lo, b.hi)]
        return Box(min(v).next_minus(), max(v).next_plus())

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = box(other)
        if b.lo <= 0 <= b.hi:
            raise ValueError('zero divisor')
        return self * Box((1/b.hi).next_minus(), (1/b.lo).next_plus())

    def sqrt(self):
        if self.hi < 0:
            raise ValueError('negative root')
        return Box(max(D(0), self.lo).sqrt().next_minus(), self.hi.sqrt().next_plus())

    def exp(self):
        return Box(self.lo.exp().next_minus(), self.hi.exp().next_plus())

    def cut(self, other):
        return Box(max(self.lo, other.lo), min(self.hi, other.hi))

    def mag(self):
        return max(self.lo.copy_abs(), self.hi.copy_abs())


def box(x):
    return x if isinstance(x, Box) else Box(x)


def span(a, b):
    return Box(min(a.lo,b.lo),max(a.hi,b.hi))


def sq(a):
    v = a*a
    return Box(max(D(0), v.lo), v.hi)


def positive_bounds(a):
    return Box(max(D(0), a.lo), max(D(0), a.hi))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(root, receipt):
    pieces = []
    for i, _, _, sha in receipt["parts"]:
        files = list(root.rglob(f"r607-integrated-wave-{i}.npz"))
        if len(files) != 1 or digest(files[0]) != sha:
            raise ValueError(f"wave tape {i}")
        with np.load(files[0]) as f:
            pieces.extend(f["bounds"])
    if len(pieces) != receipt["totalSplitRows"]:
        raise ValueError("wave tape row count")
    files = list(root.rglob("r607-wave-clock.json"))
    if len(files)!=1 or digest(files[0]) != receipt["metricSHA256"]:
        raise ValueError("metric clock")
    frames = json.loads(files[0].read_text())
    starts = np.asarray([f["l"] for f in frames])
    sides = [[], []]
    for row in pieces:
        l, r, side = row[:3]
        f = frames[np.searchsorted(starts,l,side="right")-1]
        if not f["l"] <= l < r <= f["r"] or f["side"] != side:
            raise ValueError("clock/tape alignment")
        sides[int(side)].append((row,f))
    return sides


def shape_ratio(m, M, B, C, half):
    # Scale: half is half of the normalized curvature angle difference.
    u = box(half.hi)
    x = box(min((B*u).hi, ((M-m)/2).hi))
    d = x/(m+x)
    low = (1-sq(d))/sq(1+box(min((B*u/2).hi,(C*sq(u)/3).hi))/m)
    a = (1+(1+2*B*u/m).sqrt())/2
    high = sq(box(min(a.hi, (1+C*sq(u)/(3*m)).hi)))
    return Box(max(1/sq(M/m).hi,low.lo).next_minus(), min(sq(M/m).hi,high.hi))


def side_price(rows, side, far, observe=None):
    # Distances use the exact binary64 reference center; the R612 root
    # displacement from it is strictly smaller than 3e-12 on both sides.
    sign = 1 if side == 0 else -1
    root = box(ROOT[side])
    params = [
        ('20.35','20.54','1.00700424143398','1.00700424391063','.653927','1.233977','21.352','22228'),
        ('2.1964','2.27355','.91952739486138','.91952739743839','.877642','1.109188','4.591','8506')]
    mu0,mu1,q0,q1,m,M,B,C = map(box,params[side])
    qbar=Box(q0.lo,q1.hi)
    rows=sorted(rows,key=lambda x:sign*x[0][0])
    if any((a[0][1] != b[0][0] if sign==1 else a[0][0] != b[0][1]) for a,b in zip(rows,rows[1:])):
        raise ValueError('discontinuous half clock')
    A=box(0); L=box(0); ZL=box(0); T=box(0)
    base=box(0); weighted=box(0); plus=box(0); minus=box(0)
    parts=[box(0) for _ in range(3)]
    uniform=Box('-.259','.259')
    for row,f in rows:
        l,r,_,ql,qh,hl,hh,pl,ph,bl,bh=row
        left,right=(box(l)-root,box(r)-root) if sign==1 else (root-box(r),root-box(l))
        if right.hi < D('-3e-12'):
            continue
        ta=positive_bounds(left+Box('-3e-12','3e-12'))
        tb=positive_bounds(right+Box('-3e-12','3e-12'))
        dt=box(r)-box(l)
        if ta.lo==0:
            dt=Box(min(dt.lo,tb.lo),min(dt.hi,tb.hi))
        z=Box(ql,qh).sqrt()
        dz=dt*z
        if tb.hi<D('.0008'):
            # Bounds for z/sqrt(t) through the true root, including its uncertainty.
            I=positive_bounds(tb*tb.sqrt()-ta*ta.sqrt())*2/3*Box(mu0.lo,mu1.hi).sqrt()
            dz=dz.cut(I)
        An=A+dz; As=span(A,An)
        H=Box(hl,hh); Ln=(L+-sign*H*dt).cut(uniform); logK=span(L,Ln)
        kap=logK.exp(); Zn=ZL+dz*kap; Zs=span(ZL,Zn)
        q2=Box(*f['q2']); Tn=T+dt*As*q2; Ts=span(T,Tn)
        # Old root power integral, taken once separately, covers 0..0008.
        # Double counting an intersected seam is safe for every absolute price.
        if tb.hi>=D('.0008'):
            q=Box(ql,qh); qp=sign*Box(*f['qt'])
            if q.lo<=0 or As.lo<=0 or Zs.lo<=0 or (pl==0 and ph==0):
                raise ValueError('positive action or signed P missing')
            x=(3*Ts/(2*q*z)).cut(3*As*qp/(2*q*z)-1)
            coeff=box(5)/36/sq(As)
            p0=coeff*(2*x+sq(x))-q2/(4*sq(q))-H*sign*qp/(4*sq(q))+Box(bl,bh)/q
            p0=p0.cut(Box(pl,ph)-coeff)
            half=3*Zs/qbar
            ratio=sq(kap*As/Zs)*shape_ratio(m,M,B,C,half)
            rad=box(5)/36*sq(box('4.59'))
            if (As/box('.59')).hi>=D('.342'):
                rad=box(max(rad.hi,(box(5)/36*sq(box('3.142')/(2*far))).hi))
            rterm=coeff*(1-ratio)
            # ell/z = D/r <= 1/.8139352; 1/r <=1.370091.
            v=z*(p0+rterm)*Box('.8139352','1.370091')-z*Box(0,(box('1.230')*rad).hi)
            if observe is not None:
                observe(As, z, dt, v)
            b=dt*v.mag()
            base+=b; weighted+=b/z.sqrt()
            plus+=dt*max(D(0),v.hi); minus+=dt*max(D(0),-v.lo)
            for j,factor in enumerate([p0.mag(),rterm.mag(),rad.hi]):
                parts[j]+=dt*z*factor
        A,L,ZL,T=An,Ln,Zn,Tn
    return [str(v.hi) for v in [base,weighted,plus,minus,*parts]], [str(v) for v in [A.lo,A.hi,L.lo,L.hi]]


def main(folder, receipt):
    rows=read(folder,json.loads(receipt.read_text()))
    other=[]
    for data in rows:
        # Every true half covers these complete positive-q cells; omit the first
        # and last cells to make both interval end conventions immaterial.
        data=sorted(data,key=lambda item:item[0][0])
        lower=box(0)
        for w,_ in data[1:-1]:
            if w[3]>0:
                lower+=(box(w[1])-box(w[0]))*box(w[3]).sqrt()
        other.append(box(lower.lo)/box('1.370091'))
    print("R607_SIGNED_REAL_MASS",json.dumps([side_price(data,side,other[1-side]) for side,data in enumerate(rows)]))


if __name__=="__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]))
