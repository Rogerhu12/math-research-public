"""Certify injectivity of the horizontally developed C2 annulus from its actual common radial jets."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from keep_codazzi_collar import en, root, sha
from keep_characteristic_windows import CAP,metric,qround
from keep_dirichlet_closed_gram import hermite,cell_norm,PI
from keep_quintic_residual import Polynomial as P


def main(a):
    cert=json.loads(a.gram.read_text());geo=json.loads(a.geometry.read_text());raw=json.loads(a.raw.read_text())
    assert (cert['jets'],cert['geometry'],cert['rim'])==(sha(a.jet),sha(a.geometry),sha(a.raw))
    R,W=[Q(float.fromhex(raw[k])) for k in ('R_hex','W_hex')]
    win=[(k,Q(l),Q(h),Q(z)) for k,l,h,z in geo['macro_affine']['windows']]
    with np.load(a.jet) as z: rr=list(map(Q,z['r']));jets=z['j']
    assert len(rr)==cert['cells']+1 and len(jets)==len(rr)
    er=Q(int(cert['peaks']['planar_radial_error']['bound']['upper']),10**30)
    ang=Q(0);pos=Q(0);ori=Q(2);radial=Q(2);moved=Q(0);tilt=Q(0)
    for i,(lo,hi) in enumerate(zip(rr,rr[1:])):
        h=lo-hi;f=hermite(rr,jets,i);r=P.init([[hi],[h]])
        U=cell_norm(2*f+r*f.dx()*(1/h));T=cell_norm(f.da());V=cell_norm(f.da().da())
        w,_,_,_=metric(R,W,win,lo,hi);emin,emax=1+Q(w.l,CAP)**2,1+Q(w.r,CAP)**2
        s=hi**2*T**2;S=s+hi**2*U**2/emin;assert s<=S<1
        # The angular primitive of the zero-mean even Fourier series costs at most half its signed Wiener norm.
        b=1/root(1-S);phase=(b-1+b*hi**2*U*V/(1-s))/(2*root(emin))
        dev=phase+1-root(1-s)
        origin_rate=max(abs(root(emin-hi**2*U**2)-1),abs(root(emax,True)-1))
        moved=qround(moved-h*origin_rate)
        departure=moved/lo+PI*dev
        # |X/r-e_r|<=departure, |X_theta/r-e_theta|<=dev. The determinant departure is <=u+v+uv.
        orientation=1-departure-dev-departure*dev
        # X_r=aT+dJT+e, d=-sqrt(E D)/sqrt(1-s_theta^2); thus the horizontal Jacobian divided by r is positive.
        jac=root(1-s)*(root(emin*(1-S))-er)
        assert departure<1 and min(orientation,jac)>0
        ang=max(ang,dev);pos=max(pos,departure);ori=min(ori,orientation);radial=min(radial,jac);tilt=max(tilt,phase)
    out=dict(source=sha(Path(__file__)),gram=sha(a.gram),jet=sha(a.jet),cells=len(rr)-1,
             tangent_departure=en(ang),relative_position_departure=en(pos),polar_angle_determinant_lower=en(ori),
             radial_jacobian_over_r_lower=en(radial),phase_primitive=en(tilt))
    a.out.write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('jet','gram','raw','geometry','out'):p.add_argument('--'+k,type=Path,required=True)
    main(p.parse_args())
