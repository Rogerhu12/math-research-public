"""Whole two-disk assembly reflected across the moving perpendicular bisector of its straight B-rim bridge."""
import json
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from flint import ctx

import r940_evaluate_a_whole_flat_outer_annulus_and_four_planar_open_seats_on_a_finitely_bending_mixed_curvature_translation_disk as native
import r940_enclose_the_periodic_rectifying_strip_against_its_other_half_rims_both_mirrors_and_both_ordered_receiver_balls_throughout_the_motion as band

Q=band.Q
P=(Q(.99)*Q(3.2)).tanh()
PM=(Q(.99)*Q(3.21)).tanh()
QM=Q(.004)/Q(.3)*(Q(.3)*Q(.86)).tanh()
L=F(31,10)
T0=F(327,100)
MAX_X=F(33,10)


def bound(a,b):
    return band.box(a.lower(),b.upper())


def positive_primitive(u,e,rate,amp):
    """Enclosures for integral of (sqrt(1-amp^2 tanh^2), amp tanh) from 0 to u."""
    assert u>=0
    r=Q(rate); E=Q(e); t=Q(min(u,e))
    B=(1-amp*amp).sqrt()
    sh=(r*t).sinh()
    az=amp*(r*t).cosh().log()/r
    ax=(B*(B*sh).asinh()+amp*(amp*sh/(1+(B*sh)**2).sqrt()).atan())/r
    base=amp*(r*E).tanh();peak=amp*(r*(E+Q(.01))).tanh()
    width=Q(max(F(0),min(u-e,F(1,50))))
    tail=Q(max(F(0),u-e-F(1,50)))
    ax+=width*bound((1-peak*peak).sqrt(),(1-base*base).sqrt())+tail*(1-base*base).sqrt()
    az+=width*bound(base,peak)+tail*base
    return ax,az


def vec_norm(x,y,z):
    values = (x, y, z)
    if not all(t.is_finite() for t in values):
        raise ArithmeticError(('nonfinite input coordinate', [str(t) for t in values]))
    value = sum((abs(t).upper() ** 2 for t in values), Q(0)).sqrt()
    if not value.is_finite():
        raise ArithmeticError(('nonfinite upper norm', [str(t) for t in values]))
    return value


def caps_and_bridge_bounds():
    # r=1 is strict for the complete extended native graph and for cross-disk pairs.
    co=(1-P*P).sqrt();a,z=positive_primitive(T0,F(16,5),.99,Q(1))
    eta=co*a+P*z+Q(L/2)
    origin_n=Q(F(2,25))
    q=bound(-QM,QM)
    fmax=QM
    spanY=band.interval(F(-1),F(1))
    f=bound(Q(0),fmax)
    b=bound((1-QM*QM).sqrt(),Q(1))
    dmax=Q(0); imax=Q(0); checked=0
    for sign in (-1,1):
        for j in range(264):
            left=MAX_X*F(j,264);right=MAX_X*F(j+1,264)
            a0,z0=positive_primitive(left,F(16,5),.99,Q(1))
            a1,z1=positive_primitive(right,F(16,5),.99,Q(1))
            ax=sign*bound(a0,a1);zz=bound(z0,z1)+f
            # Overshoot only on [3.2,3.22]; the terminal constant continues exactly.
            p0=(Q(.99)*Q(min(left,F(16,5)))).tanh()
            p1=PM if (right>=F(16,5) and left<=F(161,50)) else (Q(.99)*Q(min(right,F(16,5)))).tanh()
            p=sign*bound(p0,p1)
            c=(1-p*p).sqrt();w=bound((1-(PM*QM)**2).sqrt(),Q(1))
            nx=-p*b/w;ny=-c*q/w;nz=c*b/w
            t=co*ax+P*zz-eta;n=-P*ax+co*zz-origin_n
            nt=co*nx+P*nz;nn=-P*nx+co*nz
            dmax=max(dmax,vec_norm(t,spanY,n).upper())
            imax=max(imax,vec_norm(t+nt,spanY+ny,n+nn).upper());checked+=1
    # Every point of a cylindrical bridge generator, every normal, and both
    # offset generator endpoints are the same affine interpolation in R^3.
    # The centered norm therefore cannot exceed the two covering native bounds.
    D=2*dmax;I=2+2*imax
    assert checked==528 and Q(7)<D<Q(8.79) and Q(7)<I<Q(8.87)
    # A negative canonical inward sign on both attached halves has a simpler
    # obstruction at the two material origins, where N=(0,0,1).
    ext=Q(F(1011,1000))
    minus_pair=2*ext+2*(eta+ext*P)
    assert minus_pair>10*ext
    return dict(native_pairs=528,diameter_upper=str(D),union_of_inward_unit_balls_diameter_upper=str(I),
                rejected_other_inward_sign=str(minus_pair),axial_plane_offset_from_world_origin=str(eta),
                round_enclosure_center_transverse_coordinate=str(origin_n))


def main(out):
    ctx.prec=160
    out.mkdir(exist_ok=True)
    start=time.perf_counter()
    data=caps_and_bridge_bounds()
    data['elapsed']=time.perf_counter()-start
    (out/'summary.json').write_text(json.dumps(data,indent=2)+'\n')
    print('FINITE_INITIAL_ENCLOSURES',json.dumps(data),flush=True)


if __name__=='__main__':main(Path(sys.argv[3]))
