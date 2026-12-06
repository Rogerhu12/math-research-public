"""Enclose every positive same-metric cap shape in one proper pole-frame placement."""
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx


def I(x):
    if isinstance(x,arb):return x
    x=F(x);return arb(x.numerator)/x.denominator


def upper(x):
    return math.nextafter(float(x.upper()),math.inf)


def low(x):
    return math.nextafter(float(x.lower()),-math.inf)


def angle_and_speed(t,e,L):
    def g(v):return v**3*(1-v/2)
    def rate(v):return v**2*(3-2*v)
    if t<=e:
        v=I(t/e);return L*I(e)*g(v),rate(v)
    if t>=1-e:
        v=I((1-t)/e);return arb.pi()/2-L*I(e)*g(v),rate(v)
    return L*(I(t)-I(e)/2),arb(1)


def run(out):
    out.mkdir(exist_ok=True,parents=True);ctx.prec=144
    e=F.from_float(.024);rn=I(F.from_float(1.025));L=arb.pi()/(2*(1-I(e)))
    # One fixed polar frame for every bearing. The actual cap is a surface of revolution.
    n=52*64;marks=[F(34,52),F(45,52),F(0)]
    knots=sorted(set([F(i,n) for i in range(n+1)]+[e,1-e]+marks),reverse=True)
    floor=2*(I(F.from_float(3.8))+I(F.from_float(1.035)))
    if not floor/10>I(F('0.9669')):raise ArithmeticError('diameter lower bound')
    ans=[]
    for radius in [F('0.9669'),F('0.9854'),F(1)]:
        B=1/I(radius);turn=arb(0);err=arb(0);ar=arb(0);rows=[];pieces=[]
        for hi,lo in zip(knots,knots[1:]):
            ah,vh=angle_and_speed(hi,e,L);al,vl=angle_and_speed(lo,e,L)
            ds=rn*L*I(hi-lo)
            # Radius of the complete circle is the actual remaining meridian integral of sin(theta).
            # Monotonicity supplies its interval over this entire new real slab.
            si0=max(arb(0),al.sin().lower());si1=min(arb(1),ah.sin().upper())
            dr=ds*si0.union(si1);R=ar.union(ar+dr)
            ar+=dr
            km=vh.union(vl)/rn
            # rho >= rn cos(theta) follows from theta' <= 1/rn along the last arc.
            # A positive lower bound is all the reciprocal-curvature budget needs. Include the flat tip.
            ka=arb(0) if hi==1 else max(arb(0),ah.cos().lower())/R.upper()
            if not (R.upper()>0 and km.is_finite() and R.is_finite()):raise ArithmeticError('invalid meridian cell')
            # Endpoint hull radii have finite mantissas. The analytic speed is nonnegative, including
            # either flat endpoint, even when outward enlargement of its hull crosses zero.
            kmlo=max(arb(0),km.lower());kmhi=km.upper()
            # Along the initial meridian T, S0 T=km T. The largest norm of (St-S0)T
            # allowed by (K/B)I<=St<=BI is max(B-km, km-K/B), including rotated eigenvectors.
            w=max((B-kmlo).upper(),(kmhi-kmlo*ka/B).upper(),arb(0))
            # Integrate the angular velocity and the induced tangent displacement. The Lipschitz
            # inequality |Q(s') V-Q(s)V| <= angle also bounds the remaining in-slab increment.
            angle_end=(turn+w*ds).upper()
            middle=min(turn,arb.pi().upper())/2
            base=min(arb(2),2*middle.sin().upper()) if turn<arb.pi().lower() else arb(2)
            err=(err+min(2*ds,ds*base+w*ds**2/2).upper()).upper()
            turn=angle_end
            if lo in marks:
                rows.append(dict(t=str(lo),frame_angle_upper=upper(turn),same_pose_point_error_upper=upper(err)))
            pieces.append([str(lo),str(hi),upper(w),upper(turn),upper(err)])
        if len(rows)!=3:raise ValueError('two genuine material marks and complete rim are required')
        ans.append(dict(radius=str(radius),common_initial_diameter_lower=low(floor),marks=rows))
        (out/f'cap-pose-complete-rational-meridian-{radius.numerator}-{radius.denominator}.json').write_text(json.dumps(pieces))
        print('ONE_SHARED_POLE_FRAME_FOR_THE_TWO_FREE_TRUE_NOSE_MARKS',json.dumps(ans[-1]),flush=True)
    (out/'all-realizations-of-the-positive-cap-by-one-pole-pose.json').write_text(json.dumps(ans,indent=1)+'\n')


if __name__=='__main__':run(Path(sys.argv[1]))
