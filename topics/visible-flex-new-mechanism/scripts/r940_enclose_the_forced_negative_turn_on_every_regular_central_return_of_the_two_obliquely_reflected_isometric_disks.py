"""Bounds for all regular central physical plane sections of the unknown closing cap."""
import json
import sys
import time
from fractions import Fraction as F
from pathlib import Path

from flint import arb, ctx
import r940_certify_both_initial_bounding_balls_of_the_obliquely_reflected_disk_pair_by_finite_directed_coordinate_norms as core

Q=core.Q
E=F(16,5)
Y=F(1,50)
XE=F(32999,10000)

def chord(lam):
    h=lam*core.P
    c=(1-h*h).sqrt()
    a,z=core.positive_primitive(core.T0,E,.99,lam)
    eta=c*a+h*z+Q(core.L/2)
    am,zm=core.positive_primitive(XE,E,.99,lam)
    ap,zp=core.positive_primitive(core.MAX_X,E,.99,lam)
    ax=core.bound(am,ap)
    az=core.bound(zm,zp)
    # logcosh is even and increasing on the positive argument.
    fy=Q(.004)/Q(.3)**2*(Q(.3)*Q(Y)).cosh().log()
    return 2*(eta+c*ax-h*(az+core.bound(Q(0),fy)/lam))

def main(out):
    ctx.prec=160
    start=time.perf_counter()
    assert (XE/core.MAX_X)**128+Y**128<1
    d0=chord(Q(1))
    d1=chord(Q(F(1,50)))
    # Exact sufficient inequalities handle every y in [-1/50,1/50].
    assert d0>3 and d0<Q(F(18,5))
    assert d1>Q(F(81,5)) and d1<17
    omega=arb.pi()-2*core.P.asin()
    neg=(d0/d1).acos()-2*omega
    assert neg.is_finite() and neg>1
    result=dict(initial_chord=str(d0),terminal_chord=str(d1),
                tangent_to_inward_chord=str(omega),negative_turn_lower=str(neg.lower()),
                physical_plane_interval='Y=b_initial(y), |y|<=1/50, all regular levels',
                previous_native_jets_resampled=0,elapsed=time.perf_counter()-start)
    out.mkdir(exist_ok=True)
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print('RETURN_TURN',json.dumps(result),flush=True)

if __name__=='__main__':main(Path(sys.argv[3]))
