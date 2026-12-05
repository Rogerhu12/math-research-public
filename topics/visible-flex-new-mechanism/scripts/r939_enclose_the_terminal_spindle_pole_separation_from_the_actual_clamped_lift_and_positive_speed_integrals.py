"""Enclose the actual terminal spindle pole height from its saved lift and two exact spline traces."""
from fractions import Fraction
from pathlib import Path
import json
import sys
import numpy as np
from flint import arb,ctx,fmpq

def q(x):
    return Fraction(float(x))

def ar(x):
    return arb(fmpq(x.numerator,x.denominator))

def last(knots,co,k):
    knots=list(map(q,knots))
    if knots[-k-1:]!=[Fraction(1)]*(k+1) or len(knots)!=len(co)+k+1:
        raise ValueError('The terminal trace is not a clamped endpoint at unit time')
    return q(co[-1])

def run(cfg,source,out):
    ctx.prec=160
    members=cfg['terminal_pole']
    with np.load(source/members['parent']) as f: lift=q(f['lift'])
    with np.load(source/members['area']) as f:
        extra=last(f['time_knots'],f['time_controls'],int(f['degree']))
    with np.load(source/members['speeds']) as f:
        time=last(f['natural_knots'],f['natural_controls'],int(f['degree']))
        grid=list(map(q,f['speed_grid']))
        knots=[grid[0]]*5+grid+[grid[-1]]*5
        masses=[(knots[j+6]-knots[j])/6 for j in range(len(knots)-6)][3:-3]
        split=2*(len(f['z_grid'])-2)*(len(f['horizontal_grid'])-2)
        controls=f['controls']
        if controls.shape!=(2,split+len(masses)) or min(masses)<=0:raise ValueError('Unexpected physical speed coefficients')
        term=sum((ar(v)*((ar(q(c)+time)).exp()-1) for v,c in zip(masses,controls[0,split:])),arb(0))
    H=ar(q(members['initial_height'])+lift+extra)+term
    # The two controls clocks at time one are 1 and 0. The pole lies above each saturated speed profile.
    if not ar(q(members['initial_height'])+lift+extra)>ar(grid[-1]):
        raise ValueError('The upper pole is inside the positive speed transition')
    D=ar(Fraction(members['diameter_upper']))
    gap=H-D/2
    result=dict(initial_height=str(q(members['initial_height'])),physical_source_lift=str(lift),area_height_trace=str(extra),
                speed_endpoint_trace=str(time),masses=list(map(str,masses)),
                positive_speed_cap_translation=str(term),terminal_height=str(H),reflected_pole_separation=str(2*H),
                strict_image_displacement_lower=str(gap),strict_positive=bool(gap>0),
                required_hard_postcondition='Every subsequent pole map has the registered cap action: a rotation about its actual pole, a horizontal translation, or the identity.')
    with np.load(source/members['hard']) as f:
        X=f['X'];pole=X[-1]
        result['independent_saved_terminal_point']=pole.tolist()
        result['floating_saved_and_analytic_height_difference']=abs(float(H)-float(pole[2]))
    (out/'summary.json').write_text(json.dumps(result,allow_nan=False))
    print('REGISTERED_EXACT_POLE',json.dumps(result),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
