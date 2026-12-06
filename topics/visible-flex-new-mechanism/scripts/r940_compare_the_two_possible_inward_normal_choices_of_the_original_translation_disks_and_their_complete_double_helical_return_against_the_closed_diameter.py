"""A closed completion must contain both inward tangent balls in its bounded component."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

from flint import ctx

import r940_enclose_the_periodic_rectifying_strip_against_its_other_half_rims_both_mirrors_and_both_ordered_receiver_balls_throughout_the_motion as band


Q = band.Q


def norm(v):
    return sum((band.sq(x) for x in v), Q(0)).sqrt()


def printv(v):
    return [str(x) for x in v]


def positive_normal_witness(d, radius):
    # The reflection across y=0 preserves the continued upward normal of the
    # native graph. Taking both points on the *same* upper half makes this
    # witness independent of all normal choices on the lower half.
    x, n, _ = band.state(d, 1, Q(F(7, 15)), Q(0), 256)
    y, m, _ = band.state(d, 2, Q(1), Q(0), 32)
    x[1] = -x[1]
    n[1] = -n[1]
    delta = [p-q+radius*(u-v) for p,q,u,v in zip(x,y,n,m)]
    value = 2*radius + norm(delta)
    return value, dict(first=printv(x),second=printv(y),
                       first_normal=printv(n),second_normal=printv(m),
                       center_difference=printv(delta))


def negative_normal_witness(radius):
    # Upper (-3.2,-.8), lower reflected (+3.2,+.8); origin at z=-1.015.
    # Both hard points lie strictly before the trimmed non-generating cut.
    x = Q(3.2)
    y = Q(.8)
    beta = Q(.3)
    k = Q(.99)
    amp = Q(.004)/beta
    p = (k*x).tanh()
    q = amp*(beta*y).tanh()
    c = (1-p*p).sqrt()
    h = (1-q*q).sqrt()
    w = (1-p*p*q*q).sqrt()
    f = amp/beta*(beta*y).cosh().log()
    A = (k*x).sinh().atan()/k
    B = band.box(y*h,y)
    Z = Q(1.015)+(k*x).cosh().log()/k+f
    X = [-A,-B,Z]
    N = [p*h/w,q*c/w,c*h/w]
    assert (x/Q(3.3))**128+y**128 < 1 and x+p*f < Q(3.27)
    delta = [2*(v-radius*n) for v,n in zip(X,N)]
    value = 2*radius + norm(delta)
    return value, dict(upper=printv(X),upper_normal=printv(N),center_difference=printv(delta))


def original_fan_endpoint(d, radius):
    # Direct meridional quadrature for the one-unit, positive controls at lambda=1.
    # This independent local test also applies if the putative cap completion
    # fails to enclose the original helical paths or terminal round pole.
    from r940_extend_both_complete_curved_translation_disk_end_rims_into_positive_gaussian_curvature_sectors_with_the_same_actual_metric_at_every_phase import phi_int
    theta=(d['P']).asin()
    m=d['co']
    z=Q(1.015)+d['CA']+Q(.15)*d['P']
    for j in range(1024):
        a=F(j,1024)
        b=F(j+1,1024)
        angle=theta+band.box(phi_int(a)/m,phi_int(b)/m)
        z += angle.sin()/1024
    last=theta+phi_int(F(1))/m
    cosine=abs(last.cos())
    assert last.sin()>0
    required=2*z/(1-(1-cosine)/5)
    return required, dict(height=str(z),terminal_horizontal_tangent_norm=str(cosine),
                          independent_closed_diameter_lower=str(required),test_radius=str(radius))


def main(out):
    ctx.prec=160
    data=band.data(F(1),F(1))
    radius=Q(F(1011,1000))
    assert Q(.99)*radius>1
    a,ap=positive_normal_witness(data,radius)
    b,bp=negative_normal_witness(radius)
    c,cp=original_fan_endpoint(data,radius)
    assert min(a.lower(),b.lower(),c.lower())>10*radius
    report=dict(initial_radius_upper=str(radius),initial_curvature_at_origin=str(Q(.99)),
                positive=a.__str__(),negative=b.__str__(),one_unit_fan=c.__str__(),
                positive_witness=ap,negative_witness=bp,fan_witness=cp)
    out.mkdir(exist_ok=True)
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print('CLOSED_DIAMETER_VERSUS_REACH',json.dumps(report),flush=True)


if __name__=='__main__':
    main(Path(sys.argv[3]))
