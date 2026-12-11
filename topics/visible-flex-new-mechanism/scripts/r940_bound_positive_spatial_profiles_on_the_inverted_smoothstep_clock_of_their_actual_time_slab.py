"""Refine genuine quarter-torus coordinate profiles on exact binary time bins."""
from functools import lru_cache
from fractions import Fraction
import numpy as np
from flint import arb
from correlated_start_area import root_time

def coefficient_boxes(times,C,den,t0,t1,start,count):
    ticks=list(map(lambda x:Fraction(float(x)),times))
    l0=Fraction(float(t0));r0=Fraction(float(t1))
    # The stored Bezier time coordinate is the cubic smoothstep of actual material time.
    left=l0+(r0-l0)*root_time(None,Fraction(int(start),count))[0]
    right=l0+(r0-l0)*root_time(None,Fraction(int(start)+1,count))[1]
    cuts=[left,*[t for t in ticks if left<t<right],right]
    def at(t):
        import bisect
        j=min(len(ticks)-2,max(0,bisect.bisect_right(ticks,t)-1))
        u=(t-ticks[j])/(ticks[j+1]-ticks[j])
        n,d=u.numerator,u.denominator
        return np.array([Fraction((d-n)*int(x)+n*int(y),d*den)
                         for x,y in zip(C[j].flat,C[j+1].flat)],object)
    v=np.stack([at(t) for t in cuts])
    return list(zip(v.min(axis=0),v.max(axis=0)))


@lru_cache(maxsize=32768)
def print_bound(value,upper):
    x=arb(value.numerator)/value.denominator
    y=np.nextafter(float(x.upper() if upper else x.lower()),np.inf if upper else -np.inf)
    if not (arb(float(y))>x if upper else arb(float(y))<x):raise ArithmeticError('coefficient rounding')
    return format(y,'.17g')


def write_profiles(file,ts,times,C,den,bins):
    with open(file,'w') as h:
        for phase,ids in sorted(bins.items()):
            count=256 if phase==0 else 16
            for i in sorted(set(map(int,ids))):
                if not 0<=i<count:raise ArithmeticError('clock bin')
                bounds=coefficient_boxes(times,C,den,ts[phase],ts[phase+1],i,count)
                args=[str(phase),str(i)]
                for lo,hi in bounds:
                    args.extend([print_bound(lo,False),print_bound(hi,True)])
                h.write(' '.join(args)+'\n')
