"""Initial equatorial diameter and the global reach of the exact scaled space curve."""
import argparse
from fractions import Fraction as F
from importlib import import_module
import json
from pathlib import Path

import numpy as np
from mpmath import iv

Q=import_module('3f95_strong_waist_all_time_equator_speed')
I=import_module('3f95_strong_waist_equator_immersion')
W=Q.W


def certify(ext,files):
    # These calls verify identities, source/metric bindings and the two
    # nonnegative, whole-time speed and physical derivative budgets.
    speed=Q.certify(ext,files,192)
    rank=I.check(ext,files)
    if speed['normalized_speed_squared_residual']>=.004 or rank['longitude_derivative_perturb_upper']>=.334237:
        raise ValueError('different curve budgets')
    def spatial(z):
        n=int(z['spans']);m=len(z['ks']);mult=int(z['equator_multiplicity'])
        return W.half_controls(z['c'].reshape(n+mult-2,2*m+1,3),n,mult)
    with np.load(ext,allow_pickle=False) as z: fields=[spatial(z)]
    for file in files:
        with np.load(file,allow_pickle=False) as z:
            n,m=int(z['spans']),int(z['modes'])
            fields.append(W.half_controls(z['c'][0].reshape(n-1,2*m+1,3),n,1))
    # At h=0 all three world frames coincide. Align sine and cosine
    # coefficients by their exact frequencies, dropping the common translation.
    d=max((len(f)-1)//2 for f in fields)
    c=np.zeros((2,d,3),object)
    for field in fields:
        k=(len(field)-1)//2
        c[0,:k]+=field[1:1+k];c[1,:k]+=field[1+k:]
    A=sum(W.sqrtbox(W.Box(sum(F(q)**2 for q in v))).h for row in c for v in row)
    smax=iv.mpf('1.003')
    smin=iv.mpf('.998')
    if .998**2*1.004>=1 or 1.003**2*.996<=1:
        raise ArithmeticError('out-of-date scale bounds')
    r=iv.mpf(['1.4816970305','1.4816970308'])
    high=iv.mpf(['1.5858100','1.5858113'])
    b=(high-r)/3
    dmax=2*smax*(high+Q.L.interval(A))
    # The polar bare curve has U=r e_theta+8b sin(3xi) e_r;
    # both the unit chord direction and b sign are free here.
    delta=iv.mpf('.8');x=delta/2
    mid=smin*(2*r.a*(x-x**3/6)-iv.mpf('.334237')*delta-8*b.b*x**2)
    far=smin*(2*r.a-iv.mpf('.334237')*iv.mpf(22)/7-16*b.b)
    # The sharp interval tangent and acceleration budgets are from
    # the independently executed 71d84386 full Bernstein consumer.
    cap=iv.mpf('2.70968')/(smin*iv.mpf('1.49')**2)
    gmin=r.a*r.a+32*b.a*b.a
    if gmin*iv.mpf('.996')<=iv.mpf('1.49')**2:
        raise ArithmeticError('longitudinal speed lower bound')
    if iv.mpf('1.50507')*smax*delta*cap>=iv.pi/2:
        raise ArithmeticError('short-arc Schur radius')
    reach=min((1/cap).a,(mid/2).a,(far/2).a)
    return dict(parent=Q.A.IDS[-1][2],g=Q.A.G,axis_free_initial_amplitude=float(A)+1.e-12,
        initial_curve_diameter_upper=float(dmax.b)+1.e-12,long_chord_lower=float(min(mid.a,far.a))-1.e-12,
        all_phase_space_curve_curvature_upper=float(cap.b)+1.e-12,
        all_phase_space_curve_reach_lower=float(reach)-1.e-12)


if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('exterior',type=Path);a.add_argument('overlays',nargs=2,type=Path)
    q=a.parse_args();print(json.dumps(certify(q.exterior,q.overlays)),flush=True)
