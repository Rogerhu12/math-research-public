"""Tight analytic primitive over all meridian cells using rigorous Simpson remainder."""
from fractions import Fraction as F
from mpmath import iv
from finite_window_tube_interval import pack
from meridian_simpson_interval import fourth_derivative_bound

def sharpen(geometry,n):
    iv.dps=32;M=iv.mpf
    ystep=M(1)/n
    bound=fourth_derivative_bound()
    eps=M(bound.numerator)/bound.denominator*ystep**5/2880
    def values(x,left):
        fc=M('-.5014824793677607') if left else M('.7931279734076653')
        k=M('.06410821791077513') if left else M(0)
        v=2*iv.pi*x if left else iv.pi*(2*x-1)
        si,co=iv.sin(v),iv.cos(v)
        ph=iv.pi*x*x*(3-2*x)+fc*si**3+k*si**3*co
        vp=6*iv.pi*x*(1-x)+6*iv.pi*fc*si**2*co+2*iv.pi*k*(3*si**2*co**2-si**4)
        ell=1+(iv.sqrt(vp**2+M(1)/4)-4)/10
        return ell*iv.sin(ph),ell*iv.cos(ph)
    pos=[M(17)/100,M(61)/1000];store=[[],[]]
    for i in range(n):
        left=i<n//2
        if i in (0,n//2):v0=values(M(i)/n,left)
        v1=values((M(i)+M(1)/2)/n,left);v2=values(M(i+1)/n,left)
        for k in (0,1):
            nextpos=pos[k]+ystep*(v0[k]+4*v1[k]+v2[k])/6+M([-1,1])*eps
            err=abs(geometry[4+k][i,0].a)
            err=max(err,abs(geometry[4+k][i,0].b))
            # Linear interpolation error of the integrated coordinate is
            # bounded by sup |X''| h^2/8 on this same closed cell.
            wiggle=M(float(err))*ystep**2/8
            store[k].append(M([min(pos[k].a,nextpos.a),max(pos[k].b,nextpos.b)])+M([-1,1])*wiggle)
            pos[k]=nextpos
        v0=v2
    return [pack(row)[:,None] for row in store]+geometry[2:]
