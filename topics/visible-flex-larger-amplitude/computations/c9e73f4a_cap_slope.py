"""Exact cap-edge curvature slope of the archived direct two-profile target."""
import argparse,hashlib,json
from fractions import Fraction as Q
from pathlib import Path
FROZEN='58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686'
def slope(path):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=FROZEN:raise ValueError('unexpected full metric')
    d=json.loads(raw);q=list(map(Q,d['metric_knots']));c=list(map(Q,d['coordinates_and_fixed_metric']))
    n=len(q)-4;nr=n-5
    if d['metric']!='direct_A_R_with_true_waist_arclength' or q[-4:]!=[1]*4 or q[-5]<=Q(.91):
        raise ValueError('changed endpoint model')
    L,rho=Q(d['meridian_scale']),Q(d['cap_rho'])
    # Last retained control has full index n-4 and endpoint 1. On its final
    # interval the B-spline equals (1-v)^3 / prod(1-q[n-j],j=1,2,3).
    den=(1-q[-5])*(1-q[-6])*(1-q[-7]);r,a=c[-nr-1],c[-1];B=r/den;C=a/den
    K=-6*B/(rho*L**3)
    return dict(full_metric=FROZEN,last_knots=[str(x) for x in q[-7:]],meridian_scale=str(L),
                cap_radius=str(rho),R_last=str(r),A_last=str(a),R_cubic=str(B),A_cubic=str(C),
                intrinsic_outward_K_slope=str(K),slope_decimal=float(K),R1306_positive_slope_applies=K>0)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('frozen',type=Path)
    print(json.dumps(slope(p.parse_args().frozen)),flush=True)
