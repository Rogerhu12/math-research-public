"""R1180 interval physical primitives. Z denotes 100 times material height.
The full lower half follows by (Y,z)->(-Y,-z); both ends are included.
"""
from fractions import Fraction
from math import factorial
import numpy as np
from r1180_run149_interval import I, interval as c, down, up, rise, int_rise, where, tri


def L(d):
    # Monotone L and L' permit endpoint evaluation even across whole easing cells.
    eps=c('.01')
    def pair(t):
        x=(t/eps).clip(0.,1.)
        u=(t-eps).plus()
        return (eps.sq()*x.power(5)*(.5+x*(-.5+x/7)) + u*(eps+u)/2,
                eps*x.power(4)*(2.5+x*(-3+x))+u)
    a,b=pair(I(d.lo));e,f=pair(I(d.hi))
    return I(np.maximum(0.,a.lo),e.hi), I(np.maximum(0.,b.lo),f.hi), rise(d/eps)


def waist(Z):
    shape=np.broadcast_arrays(Z.lo,Z.hi)[0].shape
    low=np.full((3,)+shape,np.inf); high=np.full((3,)+shape,-np.inf)
    outside=Z.hi>=280.
    for j in range(3):
        low[j]=np.where(outside,0.,low[j]);high[j]=np.where(outside,0.,high[j])
    # On z>=0 only the last two central cells and the four upper small cells exist.
    for left, width, j in ((0,90,2),(90,90,3),(180,25,0),(205,25,1),
                           (230,25,2),(255,25,3)):
        mask=(Z.lo<=left+width)&(Z.hi>=left)
        if not np.any(mask): continue
        h=c(width)/100
        t=(Z-left).clip(0.,float(width))/100
        v=L(t); w=L(t-h+c('.01'))
        accel=c('.15')*(1,-1,-1,1)[j]
        mass=c('.15')*(h-c('.01'))
        prefix=mass*h*(0.,.5,1.,.5)[j]
        speed=mass*(0,1,0,-1)[j]
        row=(prefix+t*speed+accel*(v[0]-w[0]),
             speed+accel*(v[1]-w[1]),accel*(v[2]-w[2]))
        for k,x in enumerate(row):
            low[k]=np.where(mask,np.minimum(low[k],x.lo),low[k])
            high[k]=np.where(mask,np.maximum(high[k],x.hi),high[k])
    return (I(low[0],high[0]).bound(0.,.120151),
            I(low[1],high[1]).bound(-.133501,.133501),
            I(low[2],high[2]).bound(-.150001,.150001))


def section(Z):
    p,dp,d2p=waist(Z)
    s=((Z-290)/100).plus()
    a=L(s);b=L(s-1)
    h=p+(a[0]-b[0]); hp=dp+(a[1]-b[1]); hpp=d2p+(a[2]-b[2])
    level=c('.98')-h
    qf=(2*level-c('.0001')/28).root()
    f=c('.085')+qf
    fp=-hp/qf
    fpp=-hpp/qf-hp.sq()/(qf.power(3))
    return level,hp,hpp,f,fp,fpp


def clock(Z):
    def mass(t):
        q=t/c('.05')
        return c('.05')*int_rise(q)+(t-c('.05')).plus()
    def val(Zp):
        p=(389-Zp)/100
        return (mass(p)-mass(p-c('1.04')))/c('1.04')
    # W is decreasing in material z.
    w=I(val(I(Z.hi)).lo,val(I(Z.lo)).hi).bound(0.,1.)
    w=where(Z.hi<=280.,1.,where(Z.lo>=389.,0.,w))
    p=(389-Z)/100
    ww=-(rise(p/c('.05'))-rise((p-c('1.04'))/c('.05')))/c('1.04')
    ww=where((Z.hi<=280.)|(Z.lo>=389.),0.,ww)
    return w,ww


def sums(v,reverse=False):
    # Error of a binary64 sequential sum is <= gamma_n sum(abs(x)).
    # The factor below also dominates gradual-underflow errors of n additions.
    n=v.lo.shape[0]; eps=np.finfo(float).eps
    if n*eps>=1.e-6: raise ValueError('primitive table is too large for this bound')
    lo=v.lo[::-1] if reverse else v.lo
    hi=v.hi[::-1] if reverse else v.hi
    magnitudes=np.maximum(abs(lo),abs(hi))
    common=up(4*n*eps*up(np.sum(magnitudes,axis=0))+4*n*np.finfo(float).tiny)
    low=down(np.cumsum(lo,axis=0)-common)
    high=up(np.cumsum(hi,axis=0)+common)
    zero=np.zeros_like(low[:1])
    if reverse:
        return I(np.concatenate((low[::-1],zero)),np.concatenate((high[::-1],zero)))
    return I(np.concatenate((zero,low)),np.concatenate((zero,high)))


class Moments:
    def __init__(self,per_unit):
        # Exact dyadic grid in the centi-unit variable, including every material join.
        if per_unit<1 or per_unit&(per_unit-1): raise ValueError('a dyadic grid is required')
        self.n=per_unit
        self.Z=np.arange(389*per_unit+1,dtype=float)/per_unit
        cells=I(self.Z[:-1],self.Z[1:])
        step=c(1)/(100*per_unit)
        w,_=clock(cells); _,_,_,_,fp,_=section(cells)
        self.head=[];self.tail=[];pw=I(np.ones_like(cells.lo))
        for j in range(14):
            self.head.append(sums(step*pw))
            self.tail.append(sums(step*fp*pw,True))
            pw=(pw*w).bound(0.,1.)

    def values(self,Z,theta,f):
        # Integrals from 0 to Z and from Z to 389. Enclose all partial cells,
        # including boxes spanning multiple nodes. The polynomial moments
        # are in [0,1] before multiplication by the derivative f'.
        low=np.clip(np.floor(Z.lo*self.n).astype(int),0,len(self.Z)-1)
        high=np.clip(np.ceil(Z.hi*self.n).astype(int),0,len(self.Z)-1)
        left=I(self.Z[low]);right=I(self.Z[high])
        zone=I(self.Z[low],self.Z[high])
        w,_=clock(zone); _,_,_,_,fp,_=section(zone)
        prefix_len=(Z-left)/100; suffix_len=(right-Z)/100
        H=[]; F=[];pw=I(np.ones_like(Z.lo))
        for j in range(14):
            hh=self.head[j];ff=self.tail[j]
            # The integral range is [0,length] for positive pw. Product with
            # interval fp includes either derivative sign.
            hh=I(hh.lo[low],hh.hi[low])+prefix_len*pw
            ff=I(ff.lo[high],ff.hi[high])+suffix_len*(fp*pw)
            H.append(hh);F.append(ff)
            pw=(pw*w).bound(0.,1.)
        def series(terms,odd,skip0=False):
            nums=list(range(1 if odd else (2 if skip0 else 0),14,2))
            z=I(0.)
            for j in reversed(nums):
                z=terms[j]*c(Fraction((-1)**(j//2),factorial(j)))+theta.sq()*z
            return theta.power(nums[0])*z
        err=I(-2.e-16,2.e-16)
        # |H_j|<=3.89, |F_j|<=3.89*1.07; first omitted power <=.34^14/14!.
        iy=series(H,True)+err; iz=series(H,False)+err
        wy=f-series(F,False,True)+err; wz=series(F,True)+err
        return iy,iz,wy,wz


def easing_inverse(v):
    # Enclose the inverse of the monotone active horizontal derivative, using
    # both endpoints when a candidate bisection comparison is undecided.
    # Binary64 grid bisections on [0,1] are exact for the used 22 iterations.
    v=v.abs()
    target=(v/c('.01')).clip(0.,.5)
    def solve(endpoint,upper):
        lo=np.zeros_like(v.lo); hi=np.ones_like(v.lo)
        for _ in range(22):
            mid=(lo+hi)*.5;t=I(mid)
            value=t.power(4)*(2.5+t*(-3+t))
            if upper:
                hi=np.where(value.lo>endpoint,mid,hi)
                lo=np.where(value.lo>endpoint,lo,mid)
            else:
                lo=np.where(value.hi<endpoint,mid,lo)
                hi=np.where(value.hi<endpoint,hi,mid)
        return hi if upper else lo
    if np.all(v.lo>=.005000000000000002): return I(np.ones_like(v.lo)),v+c('.005')
    u=I(solve(target.lo,False),solve(target.hi,True))
    second=rise(u)
    second=where(v.lo>=.005000000000000002,1.,second)
    dist=c('.01')*u
    # At/above the ramp the inverse is d=v+.005. Union if straddled.
    active=v.hi>=.004999999999999998
    line=v+c('.005')
    dist=I(np.where(active,np.minimum(dist.lo,line.lo),dist.lo),
           np.where(active,np.maximum(dist.hi,line.hi),dist.hi))
    dist=where(v.lo>=.005000000000000002,line,dist)
    return second,dist
