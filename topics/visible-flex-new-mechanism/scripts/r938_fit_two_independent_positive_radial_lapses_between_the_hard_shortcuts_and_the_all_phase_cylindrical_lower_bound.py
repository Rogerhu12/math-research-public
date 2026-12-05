"""Two independent compact radial lapse weights select a whole reference between the actual hard distance bounds."""
from fractions import Fraction as F
import numpy as np
from flint import arb
import r938_select_two_positive_radial_metric_segments_with_an_exact_prismatic_middle_latitude_and_three_shape_mean_anchors as base


def gate(t):
    x=np.clip(t,0.,1.)
    return 64*(x*(1-x))**3


def primitive(t):
    x=np.clip(t,0.,1.)
    return 64*x**4*(.25+x*(-.6+x*(.5-x/7.)))


class Clock(base.PortMetric):
    def __init__(self,edges,c,L,recipe,weights):
        self.weights=tuple(map(float,weights))
        w0,w1=self.weights
        if min(1.,c.v)+min(0.,w0,w1)<=0:
            raise ValueError('The new physical meridian lapse must remain positive on both legs')
        super().__init__(edges,c,L,recipe)
        left=F(float(c.s0))-F(float(self.l));right=F(float(self.h))-F(float(c.s1))
        self.extra=[F(float(w0))*left*16/35,F(float(w1))*right*16/35]
        p,q=self.extra
        self.ends=[self.ends[0],self.ends[1]+p,self.ends[2]+p,self.ends[3]+p+q]

    def length(self,s):
        old=super().length(s)
        for (l,h),w in zip(((self.l,self.c.s0),(self.c.s1,self.h)),self.weights):
            old=old+w*(h-l)*primitive((s-l)/(h-l))
        return old

    def lapse(self,s):
        old=super().lapse(s)
        for (l,h),w in zip(((self.l,self.c.s0),(self.c.s1,self.h)),self.weights):
            old=old+w*gate((s-l)/(h-l))
        return old


def propose(edges,c,L,recipe,phase,shortcut):
    first=base.PortMetric(edges,c,L,recipe)
    total=float(first.length(L))
    h0=(c.s0-first.l)*16/35;h1=(first.h-c.s1)*16/35
    eps=1e-6;lo=float(F(phase['best_registration_lower']))/np.sqrt(1+eps)
    hi=float(arb(shortcut['short_upper']).upper())/np.sqrt(1-eps) if shortcut['has_upper'] else total+.14
    if hi<lo:return []
    out=[]
    for fraction in (.22,.5,.78):
        target=lo+fraction*(hi-lo)
        for allocation in (.22,.42,.60,.78):
            amount=target-total
            w0=amount*allocation/h0;w1=amount*(1-allocation)/h1
            if min(1.,c.v)+min(0.,w0,w1)>.08:out.append((w0,w1))
    if lo<=total<=hi:out.append((0.,0.))
    return out


def admits(M,phase,short):
    L=base.a(F(float(M.L))+M.ends[-1]-F(float(M.xr))*F(float(M.L)))
    eps=arb(1)/1000000
    lo=base.a(F(phase['best_registration_lower']))
    hi=arb(short['short_upper']) if short['has_upper'] else None
    return bool(lo<=(1+eps).sqrt()*L and (hi is None or (1-eps).sqrt()*L<=hi))
