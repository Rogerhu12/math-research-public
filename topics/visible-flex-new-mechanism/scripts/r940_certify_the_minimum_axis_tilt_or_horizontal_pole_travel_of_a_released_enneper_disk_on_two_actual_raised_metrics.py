"""Rational necessary tilt versus travel for metric-compatible hard-cap placements."""
from fractions import Fraction as F
from weak import trig,atan
import sys,json
from pathlib import Path

def table(q,a,ell,H,rs,side,U,r,examples):
    q,a,ell,H,rs,side,U,r=map(F,(q,a,ell,H,rs,side,U,r))
    y=q-q**3/3;M=q+q**3/3;A=q*q;d0=max(a-y,M-a)
    # Two actual fixed hard points give an initial lower diameter bound.
    assert 100*r*r<(ell+y)**2+(H+A+2*rs+side)**2
    pi_hi=16*atan(F(1,5),12)-4*atan(F(1,239),11)
    K=F('1.000002');assert H+A>pi_hi*r*K
    result=[]
    for deg,exc in examples:
        exc=F(exc);th=F(deg,180)*pi_hi
        c=trig(th,True,7);s=trig(th,False,6)
        d=d0+exc+(1-c)*M+A*s
        rem=K*U-2*A*c
        assert d<2*r and (rem<0 or rem*rem<4*r*r-d*d)
        result.append(dict(deg=deg,excursion=float(exc),squared_margin=float(4*r*r-d*d-max(rem,F(0))**2)-1e-12))
    return dict(q=float(q),r=float(r),rows=result)
if __name__=='__main__':
    rows=[table('.8352','.9416','.9426','2.0048','.47005','.0004','1.614','.3972',
                [(0,'.46'),(5,'.395'),(10,'.318'),(15,'.231'),(20,'.132'),(25,'.020')]),
          table('.865766','1.04','1.041','2.15','.5002','.002','1.707','.4252',
                [(0,'.433'),(5,'.362'),(10,'.280'),(15,'.187'),(20,'.083')])]
    out=Path(sys.argv[1]);out.mkdir(exist_ok=True,parents=True)
    (out/'release-tilt-lower-bounds.json').write_text(json.dumps(rows,indent=2))
    print('RELEASED_POSE_NECESSARY_EXCURSIONS',json.dumps(rows),flush=True)
