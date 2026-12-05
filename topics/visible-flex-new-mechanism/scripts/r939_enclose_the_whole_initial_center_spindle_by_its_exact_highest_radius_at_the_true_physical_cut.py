"""Directed exact-cut compact enclosure for the entire augmented initial center spindle, in all material directions."""
from fractions import Fraction as Q
from flint import arb,ctx

def aq(q):
    q=Q(str(q));return arb(q.numerator)/q.denominator

def bound(S,h,H,r,q,width,panels=4096):
    ctx.prec=160
    S,h,H,r,q,width=map(aq,(S,h,H,r,q,width))
    k=(S*h-r)*(q/h).cos()-3*width-aq('.002')
    if not (0<k and k<S*h-r and H>S*h and S>r):raise ValueError('Invalid contracted cap cut')
    y=(S*k+r*(k*k+(S*S-r*r)*(1-h*h)).sqrt())/(h*(S*S-r*r));v=y.acos()
    if not (0<v and v<arb.pi()/2):raise ValueError('Cut is outside the northern spindle')
    dv=v/panels
    E=sum(((1-h*h*(j*dv).sin()**2).sqrt() for j in range(panels)),arb(0))*dv
    A=S*E-r*h*v.sin();z=H-S*h+k
    if not A>0:raise ArithmeticError('Positive strong-axis cap coordinate is required')
    C=(A*A+z*z).sqrt().max(H-r);ymax=((S*h-r)**2-k*k).sqrt()
    return dict(meridian_limit=str(v),center_height=str(z),center_origin_radius_upper=str(C.upper()),
                complete_inward_ball_origin_upper=str((C+r).upper()),weak_halfwidth_of_balls=str((ymax+r).upper()),
                fits_initial_ball=bool(C<4*r),fits_initial_slab=bool(ymax+r<aq('.74')))
