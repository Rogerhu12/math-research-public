"""Enclose the height, radial support and point diameter of the exact surface of revolution."""
import json,sys
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r940_construct_a_whole_rotating_reference_for_the_frozen_g_before_bending_the_actual_elliptic_cap import exact_perimeter
from r940_screen_the_true_two_ended_gauss_codazzi_flux_and_freeze_a_matched_area_bounded_curvature_target_on_the_elliptic_sphere import I,true_target,dej,square_root

def sq(a):
    hi=max(abs(a.l),abs(a.h))**2
    low=Q(0) if a.l<=0<=a.h else min(abs(a.l),abs(a.h))**2
    return I(low,hi)

def main():
    data=np.load(sys.argv[1])
    k,cs,L,z=true_target(data,data['radius_controls'],exact_perimeter())
    R=exact_perimeter();r=Q(19,20);lam=Q(3,25);h=Q(2,5)
    v=[5*(b-a)/((k[i+6]-k[i+1])*L) for i,(a,b) in enumerate(zip(cs,cs[1:]))]
    def speed(vbox):
        g=1-sq(vbox)
        return square_root(I(max(Q(0),g.l),min(Q(1),g.h)))
    vz=R*lam**2*z*z*z/3
    yy=I(h+Q(2,25)*speed(I(0,vz.h)).l,h+Q(2,25))
    C=I(R.l,cs[0].h)
    D2=sq(C).h+yy.h**2
    mins=(C*speed(I(0,vz.h))-I(0,yy.h)*I(0,vz.h)-r).l
    knot_min=Q(1)
    nv=0
    for i in range(5,len(k)-6):
        a,b=k[i],k[i+1]
        if a==b:continue
        if i<len(k)-7:
            vk=dej(k[1:-1],v,a,i-1)
            knot_min=min(knot_min,(1+vk).l,(1-vk).l)
        # Each midpoint contour uses the already proved |C'|<=1, |C''|<=1/r.
        for j in range(96):
            width=L*(b-a)/96
            x=a+(b-a)*Q(2*j+1,192)
            cur=dej(k,cs,x,i)+I(-width/2,width/2)
            if i==len(k)-7:
                vel=I(-1)
            else:
                raw=dej(k[1:-1],v,x,i-1)+I(-width/(2*r),width/(2*r))
                vel=I(max(Q(-1),raw.l),min(Q(1),raw.h))
            t=speed(vel);yn=yy+width*t
            Y=I(yy.l,yn.h)
            mins=min(mins,(cur*t-vel*Y-r).l)
            D2=max(D2,sq(cur).h+sq(Y).h)
            yy=yn;nv+=1
    D2=max(D2,Q(3,10)**2+yy.h**2)
    mins=min(mins,yy.l-r)
    rep=dict(cells=nv,regular_knot_speed_margin=float(knot_min),D_upper=(2*square_root(I(0,D2))).bounds()[1],
             isotropic_inner_support=(I(mins)).bounds()[0],physical_pole_height=yy.bounds(),focal_radius=.95)
    print('COMPLETE_EXACT_ROTATING_REFERENCE_CANONICAL_SPHERE',json.dumps(rep),flush=True)
    Path(sys.argv[2]).write_text(json.dumps(rep,indent=2))
    if knot_min<=0:raise ArithmeticError('regular knot at or beyond a horizontal tangent')
if __name__=='__main__':main()
