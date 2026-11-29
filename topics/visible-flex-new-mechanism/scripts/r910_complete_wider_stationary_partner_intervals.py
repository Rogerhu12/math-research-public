"""Directed enclosures for every widened R910 stationary partner at actual moving points."""
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np
from r871_enneper_interval_equations import I,DEN,val,union
from r893_complete_stationary_partner_intervals import clearance,sine_node
from r910_entire_wider_stationary_shell_and_hard_jets import (
    STATIC_RADIUS,ROUNDING,TRUE_RIM,TRUE_RB,ZTOP,MARK_HEIGHT,MARKS,BELT,DROP)

WIDTH=Q(BELT)
DEPTH=Q(DROP)
AMP=35*DEPTH/(32*WIDTH)


def clamp01(z):
    return I(max(0,min(DEN,z.lo)),max(0,min(DEN,z.hi)))


def offsets(sn,cs):
    """Bounds for the complete physical r,z offset on a true angle interval."""
    w0=val(1-WIDTH**2).sqrt()
    s=val(WIDTH**2)-cs.sq()
    gap=I(max(0,s.lo),max(0,s.hi))
    d=gap/(sn+w0)
    a=w0*2
    radial=AMP/(WIDTH**6)*d.sq().sq()*(a.sq()*a/4+d*(3*a.sq()/5+d*(a/2+d/7)))
    v=clamp01((val(WIDTH)-cs)/(2*WIDTH))
    def at(x):
        # Monotonicity: B'(v) = 140 v^3 (1-v)^3.
        v=Q(x,DEN)
        return DEPTH*v**4*(1+(1-v)*(4+(1-v)*(10+20*(1-v))))
    return radial,union(at(v.lo),at(v.hi))


def series_table(n,tau,mark_divisions):
    if n<2 or n%2 or mark_divisions<1:raise ValueError('invalid full stationary partition')
    pi=union(Q(3141592653589793238462643383279,10**30),Q(3141592653589793238462643383280,10**30))
    S,c,rb,ri,zt,H=map(val,(STATIC_RADIUS,ROUNDING,TRUE_RB,TRUE_RIM,ZTOP,MARK_HEIGHT))
    @lru_cache(maxsize=None)
    def pair(i,n):
        sn=sine_node(min(i,n-i),n)
        a=n//2-i
        cs=sine_node(abs(a),n)
        return sn,cs if a>=0 else -cs
    def cells():
        for i in range(n):
            c0=pair(i,n)[1];c1=pair(i+1,n)[1]
            if c1.lo<=WIDTH*DEN and c0.hi>=-WIDTH*DEN:
                yield from ((8*i+j,8*n) for j in range(8))
            else:
                yield i,n
    integ=val(0);boxes=[];labels=[]
    rads=[-val(tau),val(tau)]
    def expose(label,r,z,centers):
        labels.append(label)
        row=[]
        for a in (r,z,*centers):
            row.extend((np.nextafter(float(Q(a.lo,DEN)),-np.inf),
                        np.nextafter(float(Q(a.hi,DEN)),np.inf)))
        boxes.append(row)
    def revolved(label,r,z,s,c):
        centers=[]
        for delta in rads:
            centers.extend((r+delta*s,z+delta*c))
        expose(label,r,z,centers)
    revolved(['flat top'],union(rb,ri),zt,val(0),val(1))
    for i,den in cells():
        sl,cl=pair(i,den);sr,cr=pair(i+1,den)
        s=union(sl,sr);v=union(cl,cr)
        increment=(pi/den)*s.sqrt()
        heights=union(integ,integ+increment)
        dr,dz=offsets(s,v)
        r=ri+S*s+2*c*s.sqrt()+dr;z=zt-S*(1-v)-c*heights-dz
        revolved(['shoulder',i,den],r,z,s,v)
        integ=integ+increment
    zb=zt-2*S-c*integ-val(DEPTH)
    revolved(['full bottom reference disk'],union(0,ri),zb,val(0),val(-1))
    for im,(cx,cy,radius) in enumerate(MARKS):
        cx,cy,r0=map(val,(cx,cy,radius))
        # Every square touches only one nonflat support. Outside the disk h=0.
        edges=[val(Q(2*j,mark_divisions)-1)*r0 for j in range(mark_divisions+1)]
        for i in range(mark_divisions):
            dx=union(edges[i],edges[i+1])
            for j in range(mark_divisions):
                dy=union(edges[j],edges[j+1])
                q=1-(dx.sq()+dy.sq())/r0.sq()
                if q.hi<=0:continue
                q=I(max(0,q.lo),min(DEN,q.hi));rt=q.sqrt()
                x=cx+dx;y=cy+dy
                z=zb-H*q.sq()*rt
                coef=-5*H*q*rt/r0.sq()
                hx=coef*dx;hy=coef*dy
                norm=(1+hx.sq()+hy.sq()).sqrt()
                r=(x.sq()+y.sq()).sqrt()
                centers=[]
                for delta in rads:
                    a=x-delta*hx/norm;b=y-delta*hy/norm
                    centers.extend(((a.sq()+b.sq()).sqrt(),z-delta/norm))
                expose(['marked bottom',im,i,j,mark_divisions],r,z,centers)
    return dict(boxes=np.asarray(boxes),labels=labels,base_partition=n,equatorial_partition=8*n,mark_partition=mark_divisions,
                exact_bottom_height_times_2pow88=zb.pack(),radius=float(tau))


