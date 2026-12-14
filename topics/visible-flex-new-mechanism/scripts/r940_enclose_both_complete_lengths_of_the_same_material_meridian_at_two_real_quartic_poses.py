"""Integrate the full physical x-axis meridian at the initial time and time 38.5."""
from fractions import Fraction
from functools import lru_cache
import math
import sys
from flint import arb,arb_poly

import r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change as base


def as_ball(value):
    return arb(value.numerator)/value.denominator


def integrate_speed(poly,whole_width):
    derivatives=[poly]
    for k in range(4):
        derivatives.append(derivatives[-1].derivative())
    budget=arb('1e-10')
    leaves=0

    def visit(a,b,depth):
        nonlocal leaves
        h=b-a;m=(a+b)/2
        mid=as_ball(m);step=as_ball(h)
        region=mid+arb(0,float(h)/2)
        value,d1,d2,d3,d4=[z(region) for z in derivatives]
        if value>0:
            g=value.sqrt()
            # Triangle upper bound on the fourth derivative of sqrt(poly).
            bound=abs(d4)/(2*g)+(abs(d1*d3)+3*abs(d2*d2)/4)/g**3
            bound+=9*abs(d1*d1*d2)/(4*g**5)+15*abs(d1**4)/(16*g**7)
            error=(step**5)*bound/2880
            if error<budget*step/whole_width:
                q0=poly(as_ball(a));q1=poly(mid);q2=poly(as_ball(b))
                assert min(q0,q1,q2)>0
                simpson=step*(q0.sqrt()+4*q1.sqrt()+q2.sqrt())/6
                leaves+=1
                return simpson+arb(0,float(error.upper())*1.0000000001+1e-30)
        if depth>=15:
            raise ArithmeticError('subdivision depth insufficient')
        return visit(a,m,depth+1)+visit(m,b,depth+1)
    value=visit(Fraction(0),Fraction(1),0)
    return value,leaves


def squared_speed(P):
    # P contains actual position control polynomials in local x. At x=-1
    # we obtain the six quintic Bernstein coefficients in radial f.
    t=arb_poly([0,1]);s=arb_poly([1,-1]);Q=arb_poly([])
    velocity_errors=[]
    for coordinate in P:
        values=[p(-base.one)*base.q.scale for p in coordinate]
        assert len(values)==6
        mids=[v.mid() for v in values]
        errors=[abs(v-m).upper() for v,m in zip(values,mids)]
        velocity_errors.append(5*max(a+b for a,b in zip(errors,errors[1:])))
        values=mids
        d=sum((5*math.comb(4,k)*(values[k+1]-values[k])*(t**k)*(s**(4-k))
               for k in range(5)),arb_poly([]))
        Q+=d*d
    return Q,sum((v*v for v in velocity_errors),arb(0)).sqrt()


def main():
    base.initialize(sys.argv[4])
    raw=base.full(0)
    lengths=[arb(0),arb(0)];leaves=[0,0]
    for k in range(102):
        rows=base.quartics(raw,0,k)[2]
        for i,(link,time) in enumerate(((0,Fraction(0)),(38,Fraction(1,2)))):
            weights=[math.comb(4,j)*time**j*(1-time)**(4-j) for j in range(5)]
            pos=[[sum((as_ball(w)*control[axis][n] for w,control in zip(weights,rows[link]) if w),base.Poly([0]))
                  for n in range(6)] for axis in range(3)]
            Q,err=squared_speed(pos)
            length,count=integrate_speed(Q,arb(1))
            length+=arb(0,1)*err
            lengths[i]+=length
            leaves[i]+=count
        if k%15==0:
            print('MERIDIAN_CELL',k,leaves,flush=True)
    hi,lo=lengths
    price=1000000*(hi**2-lo**2)/(hi**2+lo**2)
    print('COMPLETE_MERIDIAN',str(hi),str(lo),'price_ppm',str(price),'leaves',leaves,flush=True)
    assert price>arb('30.64')


if __name__=='__main__':
    main()
