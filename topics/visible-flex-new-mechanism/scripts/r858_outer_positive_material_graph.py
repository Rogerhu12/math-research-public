"""A rigorous canonical outer realization on the same actual R734 positive-slope material."""
from fractions import Fraction as Q
from decimal import Context, Decimal
from functools import lru_cache

from r857_complete_finite_shoulder_position_bounds import R,rng,rational,square
from r858_continuous_ordered_normal_ball_blocks import (
    add,constants,hull,interval,scale,smooth,sub,bounds)
from r858_full_depth_trial_jets import lit,linear_time,log_range

CUT=Q(1,512)
OLD=lit(.22)
T0=lit(.82)


def exp_range(x):
    ctx=Context(prec=64)
    l=ctx.next_minus(ctx.exp(Decimal.from_float(float(x.lo))))
    r=ctx.next_plus(ctx.exp(Decimal.from_float(float(x.hi))))
    return interval(Q(l),Q(r))


def source_edges(L):
    x=L/OLD
    return [L*u for u in (Q(1,2),(1+x)/2,Q(1,2)+x,Q(3,4)-x,Q(3,4)+x,1-x,1-x/2,Q(1))]


def slope(a,b,L):
    d=linear_time(a,b)
    h=constants(.5)
    u=scale(d,rational(1/L));x=L/OLD
    for c,w,k in (((1+x)/2,x/2,-.5),(Q(3,4)-x,2*x,1.),(1-x,x/2,-.5)):
        h=add(h,scale(smooth(scale(sub(u,constants(rational(c))),rational(1/w))),k))
    h0=R(max(0.,float(h[0].lo)),min(1.,float(h[0].hi)))
    ln=log_range(d[0])
    ell=log_range(rng(256.))-2*ln
    W=exp_range(5*ln-log_range(rng(32.))+h0*ell)
    Wp=W*((5-2*h0)/d[0]+h[1]*ell)
    return W,Wp


def remainder(d):
    if d==0:return rng(0.),rng(0.),rng(0.)
    L=2*d
    high=rational(80*L*L)+16*rational(L)*log_range(rational(1024/L**2))
    return interval(0,64*d**3),R(-high.hi,high.hi),interval(0,16*d**4)


class TrueTail:
    """Choose the exact axial spatial graph; record its new source integrals separately."""
    def __init__(self,kind,book,identity,depth=14,subdivisions=4):
        if kind not in ('R851','R855') or depth<1 or subdivisions<1:
            raise ValueError('unknown parent or insufficient tail partition')
        self.kind=kind;self.book=book;self.identity=identity
        self.depth=depth;self.subdivisions=subdivisions
        self.RB=lit(1.02) if kind=='R851' else Q(1)
        self.ZTOP=lit(-.61) if kind=='R851' else lit(-.30)
        self.sim=self.RB/OLD;self.B=self.sim*CUT/(1-T0)

    @lru_cache(None)
    def cuts(self):
        cells=[]
        for n in range(self.depth):
            L=CUT/2**n
            for a,b in zip(source_edges(L),source_edges(L)[1:]):
                for j in range(self.subdivisions):
                    cells.append((L,a+(b-a)*j/self.subdivisions,a+(b-a)*(j+1)/self.subdivisions))
        return cells

    @lru_cache(None)
    def piece(self,a,b,L):
        def compute():
            w,wp=slope(a,b,L)
            return [bounds(v) for v in (w,wp,w*rational(b-a))]
        k=[self.identity,self.kind,str(L),str(a),str(b)]
        value=self.book.unit('R858_actual_positive_material_piece_and_integral',k,compute)
        return tuple(R(*d) for d in value)

    @lru_cache(None)
    def primitive(self,d):
        small=CUT/2**self.depth
        _,_,v=remainder(min(d,small))
        for L,a,b in self.cuts():
            if d>a:v=v+self.piece(a,min(d,b),L)[2]
        return v

    def field(self,a,b):
        if not T0<=a<=b<=1:raise ValueError('not an actual outer material interval')
        l=CUT*(1-b)/(1-T0);r=CUT*(1-a)/(1-T0)
        small=CUT/2**self.depth
        rows=[]
        if l<=small:rows.append(remainder(min(small,r))[:2])
        for L,x,y in self.cuts():
            low=max(l,x);high=min(r,y)
            if low<=high:
                rows.append(self.piece(low,high,L)[:2])
        if not rows:raise ValueError('uncovered material radius')
        w,wp=(hull(z) for z in zip(*rows,strict=True))
        integ=R(self.primitive(l).lo,self.primitive(r).hi)
        rr=rational(self.RB)-rational(self.sim)*interval(l,r)
        z=rational(self.ZTOP)-rational(self.sim)*integ
        null=rng(0.)
        return ((rr,rational(self.B),null,null,null,null,null),
                (z,rational(self.B)*w,null,-rational(self.B**2/self.sim)*wp,null,null,null))
