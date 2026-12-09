"""Directed positive-latitude flux tests using the actual weak arcs of the fixed ellipse."""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r940_construct_a_whole_rotating_reference_for_the_frozen_g_before_bending_the_actual_elliptic_cap import exact_perimeter
from r940_screen_the_true_two_ended_gauss_codazzi_flux_and_freeze_a_matched_area_bounded_curvature_target_on_the_elliptic_sphere import I, true_target, dej, square_root

def ceil_dy(v):
    den=1<<60
    return Q(-((-v.numerator*den)//v.denominator),den)

def main():
    data=np.load(sys.argv[1]);R=exact_perimeter();k,c,L,z=true_target(data,data['radius_controls'],R)
    a,b,offset=Q(73,20),Q(3,5),Q(26,25)
    required=2*(a+offset)/10
    v=[5*(y-x)/(L*(k[i+6]-k[i+1])) for i,(x,y) in enumerate(zip(c,c[1:]))]
    w=[4*(y-x)/(L*(k[i+6]-k[i+2])) for i,(x,y) in enumerate(zip(v,v[1:]))]
    arcs=[]
    for j in range(1,145):
        delta=Q(j,96)
        # rho(psi)=offset+(ab)^2/[b^2+(a^2-b^2)sin^2(psi)]^(3/2).
        denominator=square_root(I(b*b+(a*a-b*b)*delta**2)).h
        theta=2*delta*(offset+a*a/denominator)/R.h
        arcs.append((delta,theta))
    tv=(c[0]-R).absmax();sh=Q(2,25)
    integral_sq=sh*(R.h*Q(3,25)**2*z.h**3/(3*R.l))**2
    best=None
    for i in range(5,len(k)-6):
        start,end=k[i:i+2]
        if start>=Q(4,5):break
        for j in range(64):
            x=start+(end-start)*Q(j,64);width=L*(end-start)/64
            cv=dej(k,c,x,i);dv=dej(k[1:-1],v,x,i-1);dd=dej(k[2:-2],w,x,i-2)
            ell=sh+L*x
            intK=-(dv/cv).h-integral_sq
            # Lower bound for theta ( -r^2 C'' - TV ) + r^2 integral K - ell - r (2 delta).
            budget=-required**2*dd.h-tv
            if budget>0:
                for delta,theta in arcs:
                    score=theta*budget+required**2*intK-ell-required*(2*delta)
                    if best is None or score>best[0]:
                        best=(score,dict(free_coordinate=float(x),ell=float(ell),angular_half_normal=float(delta),
                             interval_theta_lower=float(theta),r=float(required),k_gauss=( -dd/cv).bounds(),
                             total_radial_variation_upper=float(tv),integrated_K_lower=float(intK),
                             strict_violation_lower=I(score).bounds()[0]))
            mid=x+(end-start)/128
            cm=dej(k,c,mid,i);vm=dej(k[1:-1],v,mid,i-1)
            cmin=cm.l-width/2
            vmax=vm.absmax()+width*Q(10,19)
            if cmin<=0:raise ArithmeticError('missing positive radius')
            tv=ceil_dy(tv+width*vmax)
            integral_sq=ceil_dy(integral_sq+width*(vmax/cmin)**2)
    rep=dict(depth_tests=64*16,arcs=len(arcs),result=best[1] if best else None,
             excluded=bool(best and best[0]>0))
    print('DIRECTED_TRUE_ELLIPTIC_WAIST_POSITIVE_LATITUDE_FLUX',json.dumps(rep),flush=True)
    Path(sys.argv[2]).write_text(json.dumps(rep,indent=2))
if __name__=='__main__':main()
