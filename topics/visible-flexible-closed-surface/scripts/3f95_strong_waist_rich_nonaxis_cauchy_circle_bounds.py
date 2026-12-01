"""Certify a simple, cooriented spherical-tangent Cauchy ring on a frozen fitted curved-wall metric."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

sp=importlib.util.spec_from_file_location('discriminant',Path(__file__).with_name('3f95_strong_waist_rich_curved_rotational_discriminant.py'))
D=importlib.util.module_from_spec(sp);sp.loader.exec_module(D)
I=D.I
rat=D.C.rat

def ends(x):
    return [float(np.min(x.l)),float(np.max(x.h))]

def main():
    p=argparse.ArgumentParser()
    p.add_argument('reference',type=Path);p.add_argument('--radial',type=Q,default=Q(0))
    p.add_argument('--alpha',type=Q,default=Q(3,40));p.add_argument('--frequency',type=int,default=2)
    p.add_argument('--arc',type=int,default=8192);o=p.parse_args()
    if not 0<o.alpha<Q(1,2) or o.frequency<2 or not 0<=o.radial<=1:raise ValueError('ring parameters')
    alpha=rat(o.alpha);a2=alpha.square();m2=o.frequency**2
    # x=w^2-1=m^2 alpha^2 cos^2 - sin^2(alpha sin), w the speed in xi.
    # E(x)>=a^2(m^2-1)/2, E(x^2)<=3a^4(m^4+1)/8.
    # sqrt(1+x)=1+x/2-x^2/[2(1+sqrt(1+x))^2].
    # Jensen and sin(t)^2>=t^2-t^4/3 provide the upper bound.
    wmin=(1-a2).sqrt()
    kl=1+a2*(m2-1)/4-3*a2.square()*(m2*m2+1)/(16*(1+wmin).square())
    kh=(1+a2*(m2-1)/2+a2.square()/8).sqrt()
    k=I(kl.l,kh.h)
    # A=T_u/k, B=T cross A, A_u=-kT+omega B.
    # omega=k*[T,T_xi,T_xixi]/w^3. In the numerator collect
    # (1-m^2)v before using |sin v-v|<=|v|^3/6 and |1-cos v|<=v^2/2.
    numerator=(m2-1)*alpha+(rat(Q(7,6))+rat(Q(5*m2,2)))*alpha*a2
    omega=k*numerator/(wmin*wmin*wmin)
    g=D.Metric(o.reference,o.arc)
    rows=[]
    for upper in (True,False):
        W,K,gv,G=g.evaluate(upper,[(o.radial,o.radial)])
        F=G.sqrt();c2=(k.square()-1+W)/G
        if np.min(c2.l)<=0:
            rows.append(dict(upper=upper,certified=False,latitude_square=ends(c2)));continue
        c=c2.sqrt();mixed=I(0,omega.h)/F
        # Signs on the two sheets can be chosen independently. Use |K| in
        # the meridian-curvature bound, which holds for either elliptic or hyperbolic K.
        kabs=I(0,np.maximum(np.abs(K.l),np.abs(K.h)))
        meridian=(kabs+mixed.square())/c
        bound=max(float((meridian+mixed).h.max()),float((c+mixed).h.max()))
        rows.append(dict(upper=upper,certified=True,K=ends(K),W=ends(W),
                         latitude_absolute=ends(c),mixed_absolute_upper=float(mixed.h.max()),
                         meridian_absolute_upper=float(meridian.h.max()),curvature_absolute_upper=bound))
    import hashlib
    print(json.dumps(dict(reference=g.coeff.sha,archive=hashlib.sha256(o.reference.read_bytes()).hexdigest(),
        radial=str(o.radial),alpha=str(o.alpha),frequency=o.frequency,spherical_speed=ends(k),torsion_omega_upper=float(omega.h),
        strictly_convex_horizontal_projection=bool(o.alpha<Q(1,2)),rows=rows)),flush=True)


if __name__=='__main__':main()
