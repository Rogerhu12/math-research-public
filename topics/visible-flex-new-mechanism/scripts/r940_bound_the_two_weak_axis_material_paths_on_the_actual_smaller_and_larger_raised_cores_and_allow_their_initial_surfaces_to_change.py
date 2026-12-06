"""Exact rational upper paths, lower terminal chords and three moving initial control stations."""
from fractions import Fraction as F
from math import factorial
import json
from pathlib import Path
import sys

def trig(x,cosine,stop):
    m=0 if cosine else 1
    return sum(((-1)**j)*x**(2*j+m)/factorial(2*j+m) for j in range(stop+1))

def atan(x,stop):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(stop+1))

def certify(data):
    q,R,a,H,rs,tau,side,aup,glow,r,eta,Umax,dmin=map(F,data)
    pi_upper=16*atan(F(1,5),12)-4*atan(F(1,239),11)
    n=2*q/(1+q*q);m=(1-q*q)/(1+q*q)
    y=q-q**3/3;rho=y-R*n;zc=H-q*q-R*m
    assert 0<a-rs-R<rho<F('.55') and rho<a
    assert F(0)<aup<1 and trig(aup,False,5)>m
    assert 0<glow<F('1.1') and trig(glow,False,6)<(a-rho-tau)/(R+rs)
    L=pi_upper*rs/2+tau
    ub=R*aup+zc-rs+R*pi_upper/2+2*L-(R+rs)*(glow+trig(glow,True,7))
    d2=(a-y)**2+(H+q*q)**2
    assert ub<Umax and d2>dmin*dmin
    eps=(d2-ub*ub)/(d2+ub*ub)
    # The strong initial upper pole and true flat bottom have at least this vertical separation.
    assert r<(H+q*q+2*rs+side)/10
    K=F('1.000002')
    assert K*K>F('1.000001')/F('.999999')
    leg=Umax/4+3*eta/2
    alpha=dmin/(8*r*K)
    assert alpha<1 and leg<2*r*trig(alpha,False,5)
    return dict(q=float(q),radius_at_weak_rim=float(rho),arc_angle_upper=float(aup),
                lower_roll_angle_lower=float(glow),initial_path_upper=float(Umax),
                terminal_chord_lower=float(dmin),epsilon_lower=float(eps)-1e-11,
                permissible_initial_displacement=float(eta),initial_reach_lower=float(r),
                four_new_chords_upper=float(leg),
                four_chord_price_margin=float(2*r*trig(alpha,False,5)-leg)-1e-11,
                exact_upper_numerator=str(ub.numerator),exact_upper_denominator=str(ub.denominator),
                exact_terminal_chord_squared=str(d2),exact_epsilon_lower=str(eps))

if __name__=='__main__':
    rows=[certify(row.split()) for row in (
      '.8352 .47 .9416 2.0048 .47005 .0001 .0004 .17912 .94695 .36 .11 1.614 2.719',
      '.865766 .4999 1.04 2.15 .5002 .0005 .002 .14365 1.08586 .38 .12 1.707 2.925')]
    out=Path(sys.argv[1]);out.mkdir(exist_ok=True,parents=True)
    (out/'two-exact-weak-material-paths.json').write_text(json.dumps(rows,indent=2)+'\n')
    for row in rows:
        print('EXACT_WEAK_MERIDIAN',json.dumps({k:v for k,v in row.items() if not k.startswith('exact_')}))
