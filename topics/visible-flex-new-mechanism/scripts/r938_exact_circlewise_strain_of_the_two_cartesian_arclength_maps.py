"""Exact rational angular Gram bounds for the represented Fourier control tables at selected true labels."""
from fractions import Fraction as Q
import numpy as np


def rational(x):
    return Q.from_float(float(x))


def pair(z):return rational(z.real),rational(z.imag)
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def signed(row):
    out={0:(pair(row[0])[0],Q(0))}
    for i in range(1,len(row)):
        a,b=pair(row[i]);out[i]=(a,b);out[-i]=(a,-b)
    return out


def minimum(clock):
    center=clock[0][0]
    tail=2*sum(abs(a)+abs(b) for k,(a,b) in clock.items() if k>0)
    if center>tail:return center-tail,'Fourier triangle inequality'
    slope=2*sum(k*(abs(a)+abs(b)) for k,(a,b) in clock.items() if k>0)
    degree=max(clock)
    for n in (32,128,512):
        lower=None
        for j in range(n+1):
            t=Q(j,n);u=(1-t*t)/(1+t*t);v=2*t/(1+t*t)
            for a,b in ((u,v),(-v,u),(-u,-v),(v,-u)):
                p,q=Q(1),Q(0);value=center
                for k in range(1,degree+1):
                    p,q=p*a-q*b,p*b+q*a;x,y=clock[k];value+=2*(x*p-y*q)
                lower=value if lower is None else min(lower,value)
        # Each quarter-angle is 2 atan(t), of Lipschitz constant at most 2.
        # Each point in [0,1] is within 1/(2n) of one of the tested rational t.
        reserve=lower-slope/n
        if reserve>0:return reserve,'four rational quadrants at subdivision '+str(n)
    return None,'positive lower bound unresolved on these exact rational samples'


def square(row):
    denom=max(n.denominator for v in row.values() for n in v)
    integer={k:(int(a*denom),int(b*denom)) for k,(a,b) in row.items()}
    out={}
    for j,u in integer.items():
        for k,v in integer.items():
            if j+k<0:continue
            h=mul(u,v);a,b=out.get(j+k,(0,0));out[j+k]=(a+h[0],b+h[1])
    return {k:(Q(a,denom**2),Q(b,denom**2)) for k,(a,b) in out.items()}


def certificate(clock,raw,frame,finite_radius,true_radius_interval):
    """Compare Euclidean Cartesian squared angular speed at this one radial coordinate for every angle."""
    c=signed(clock);source=[signed(z) for z in raw];G=[[rational(x) for x in v] for v in frame]
    low,kind=minimum(c)
    if low is None:return dict(resolved=False,reason=kind)
    m=len(raw[0])-1;world=[]
    for i in range(3):
        world.append({k:tuple(sum(G[i][j]*source[j][k][v] for j in range(3)) for v in (0,1))
                      for k in range(-m,m+1)})
    terms=[square(v) for v in world];norm=square(c);upper=Q(0)
    for k in range(max(max(v) for v in terms+[norm])+1):
        err=[sum(t.get(k,(0,0))[v] for t in terms)-norm.get(k,(0,0))[v] for v in (0,1)]
        upper+=(1 if k==0 else 2)*(abs(err[0])+abs(err[1]))
    dr=rational(finite_radius)
    dlo,dhi=true_radius_interval
    if dlo<=0 or dr<=0:raise ArithmeticError('invalid true shell radius')
    gain=(dr/dlo)**2;loss=(dr/dhi)**2
    debt=gain*upper/low**2+max(abs(loss-1),abs(gain-1))
    return dict(resolved=True,clock_method=kind,positive_lower=str(low),
                cosine_sine_coefficient_norm=str(upper),whole_angular_strain_upper=str(debt),
                qualified_below_one_part_per_million=bool(debt<Q(1,10**6)),
                radial_coordinate_only=True,full_surface_qualified=False)
