"""Price every circumference arc and all nonnegative angular weights on one fixed radial target."""
import json
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import arb,ctx
from joined_material import member
from curvature_radial_weight import CurvatureMetric,controls,diff_controls,exact_double
from true_radial_curvature import exact,interval,low,high


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True);ctx.prec=160
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as z:
        knots=list(map(exact_double,z['knots']));cc=list(map(exact_double,z['coeff']))
        points=[Fraction(float(t)) for t in z['knots']]
    R=(arb.pi()-arb(31)/1500-arb(3)/25*(1+arb(1)/300)+arb(31)/5+arb(6)/25)/arb.pi()
    gamma=arb(144)/10000*5*R**2
    cc[-3:]=CurvatureMetric.last(R,knots,lambda y:arb(y).log());d=diff_controls(cc,knots,3)
    dd=diff_controls(d,knots[1:-1],2);ddd=diff_controls(dd,knots[2:-2],1)
    def field(t,j):
        base=1+gamma*t
        c=cp=cpp=arb(0)
        if j>=0:
            c=controls(cc,knots,3,j,t);cp=controls(d,knots[1:-1],2,j-1,t);cpp=controls(dd,knots[2:-2],1,j-2,t)
        a=arb(5).log()+2*base.log()+c;ap=2*gamma/base+cp;app=-2*(gamma/base)**2+cpp
        return (a/2).exp(),ap,-2*(-a).exp()*(ap+t*app)/R**2
    # The weak circular patch is centered on a true mirror and has half-length 3.10.
    # This proof needs only the open circular arc.
    j=len(cc)-1;r0=arb(3)/5;L=arb(300);u0=Fraction(399,400);span=1-u0
    assert u0>points[j]
    jp=0.;slope=1.e20;velocity=0.;length=arb(0);angle=arb(0)
    for i in range(192):
        lo=u0+span*i/192;hi=u0+span*(i+1)/192
        t=interval(lo,hi);wt,ap,K=field(t,j)
        base=1+gamma*t;app=-2*(gamma/base)**2+controls(dd,knots[2:-2],1,j-2,t)
        a3=4*(gamma/base)**3+ddd[j-3]
        Kt=-2/(R**2*wt**2)*(2*app+t*a3-ap*(ap+t*app))
        if not Kt>0:raise ArithmeticError(('K monotonicity',str(t),str(Kt)))
        slope=min(slope,low(Kt));jl=-(1+t*ap)/R
        det=1-(L*jl)**2
        if not det>0:raise ArithmeticError('rotational annulus rank')
        jp=max(jp,high(abs(L*jl)))
        # K(1)=0 by the exact endpoint jets. This entire half-open interval has K<0.
        travel=L*exact(high(abs(K))).sqrt()/det.sqrt()
        step=R*wt*exact(hi-lo)/(exact(lo).sqrt()+exact(hi).sqrt())
        length+=step;angle+=step*travel;velocity=max(velocity,high(travel))
    t=exact(u0);wt,ap,K=field(t,j);J=t.sqrt()*wt;jl=-(1+t*ap)/R
    meridian=L*J*K/(1-(L*jl)**2).sqrt()
    if not(angle<arb(31)/10 and abs(meridian)*r0>1):raise ArithmeticError('no strict exclusion')
    ans=dict(t='399/400',K_t_lower=slope,upper_abs_300_Jl=jp,meridian_distance=[low(length),high(length)],
             angle_reached_upper=high(angle),max_angular_characteristic_speed=velocity,
             curvature_at_final=[low(K),high(K)],forced_meridian_principal_curvature=[low(meridian),high(meridian)],
             forced_reach_upper=high(1/abs(meridian)),radius_excluded='3/5',cells=192)
    (out/'forced-negative-circular-Cauchy-window-of-the-spline-target.json').write_text(json.dumps(ans))
    print('FORCED_CIRCULAR_NEGATIVE_GAUSS_WINDOW_AT_THE_FIXED_FLAT_SEAT',json.dumps(ans),flush=True)


if __name__=='__main__':main()
