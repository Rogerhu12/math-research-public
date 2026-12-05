"""Compute original endpoint receiver traces directly on both genuine reflection axes."""
import numpy as np
from flint import arb

def values(s,z,axis):
    h=arb(float(s.h));S=arb(float(s.S));r=arb(float(s.rolling));B=arb(float(s.B));O=arb(float(s.O))
    if axis:
        ra=B-r;rm=S/h-r
        m=(arb(float(z))-O)/ra;u=(1-m*m).sqrt()
        return [ra*u,-m/u,-1/(u**3*ra),arb(0),arb(0),u*rm]
    bulk=arb(float(s.b));ra=bulk-r;m=(arb(float(z))-O)/ra
    cg=arb(float(s.c));width=arb(float(s.width));g=arb(float(s.g))
    if not (m>0 and m<cg-width):raise ArithmeticError('The true strong upper cut is outside the constant meridian')
    u=(1-m*m).sqrt();v=arb(float(s.v));sn=v.sin();cs=v.cos()
    # E(v,h^2)=v-sum a_j h^(2j) integral sin^(2j). The positive tail
    # is at most v*h^(2n+2)/(1-h^2); include the deposited x0 as well.
    total=v;power=arb(1);moment=v;coef=arb(1)/2
    for j in range(1,101):
        moment=(2*j-1)*moment/(2*j)-sn**(2*j-1)*cs/(2*j)
        power*=h*h;total-=coef*power*moment;coef*=arb(2*j-1)/(2*j+2)
    tail=v*power*h*h/(1-h*h)
    x0=(S*(total-tail).union(total)).union(arb(float(s.x0)))
    alpha=g.asin();omega=(cg-width).acos()
    # Include both the finite positive rule of the archived curve and the
    # exact primitive on the retained joining interval.
    alo=alpha.union(arb(float(np.arcsin(s.g))));ahi=omega.union(arb(float(np.arccos(s.c-s.width))))
    def poly(P,x):
        y=arb(0)
        for p in P[::-1]:y=y*x+p
        return y
    coeff=[arb(float(x)) for x in s.P];finite=arb(0)
    for w,q in zip(s.qw,s.qx):
        c=(alo+(ahi-alo)*arb(float(q))).cos()
        t=(c-cg+width)/width
        if not (t>0 and t<1):raise ArithmeticError('A finite taper quadrature node reaches a clipped branch')
        finite+=arb(float(w))*c*poly(coeff,t)
    finite*=ahi-alo
    # The cosine-power primitives are computed successively at both true limits.
    def primitives(t):
        p=[t,t.sin()]
        for j in range(2,len(coeff)+2):p.append(t.cos()**(j-1)*t.sin()/j+arb(j-1)*p[j-2]/j)
        return p
    from math import comb
    exact=arb(0)
    # Compute each primitive separately at a single algebraic limit and
    # take the union of the true and rounded-rule versions below.
    l,up=primitives(alpha),primitives(omega)
    for j,pc in enumerate(coeff):
        for k in range(j+1):
            exact+=pc*comb(j,k)*(width-cg)**(j-k)*(up[1+k]-l[1+k])/width**j
    x=x0-bulk*g+(bulk-r)*u+exact.union(finite)
    return [x,-m/u,-1/(u**3*ra),arb(0),arb(0),u*ra]
