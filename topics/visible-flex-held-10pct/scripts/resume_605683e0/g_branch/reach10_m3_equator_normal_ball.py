"""Certify the actual whole-surface no-alignment distance using the equatorial two-jet and one physical normal ball."""
import argparse
from fractions import Fraction as Q
import json
from math import isqrt
from pathlib import Path
import numpy as np
import reach10_m3_native_dn as dn

PREF='6c8195e3058c2a38aad2b038da8927dd3c6dcc5217f67402c3aa183cadb1eb5b'


def root_bounds(v,precision=200):
    if v<0:raise ValueError('Squared Euclidean norm became negative')
    den=1<<precision;k=isqrt((v.numerator*den**2)//v.denominator)
    lo=Q(k,den);hi=Q(k+1,den)
    if not lo**2<=v<hi**2:raise ValueError('Square root isolation failed')
    return lo,hi


def scalar(coeff,parity,order):
    ans=Q(float(coeff[0].real)) if order==0 else Q(0)
    for j,z in enumerate(coeff[1:],1):
        w=2*(parity**j)
        ans+=w*(Q(float(z.real)) if order==0 else -j*Q(float(z.imag)))
    return ans


def main(a):
    f=dn.unique(a.phase,'micro-shoulder.npz')
    if dn.hashfile(f)!=PREF:raise ValueError('Different actual R149 shoulder')
    with np.load(f,allow_pickle=False) as z:
        C=z['position'][0];Cs=z['first'][0];Css=z['second'][0]
    if np.any(C[:,2]) or np.any(Cs[:,:2]) or np.any(Css[:,2]):
        raise ValueError('The material equator does not share the two reflected jets')
    # Q is on the reference equator at pi. P is the material angle-zero
    # point of the same equator after a half turn, on the genuine t=1 image.
    Q0=[scalar(C[:,j],-1,0) for j in range(2)];P=[-scalar(C[:,j],1,0) for j in range(2)]
    T=[scalar(C[:,j],-1,1) for j in range(2)]
    N=[T[1],-T[0]];delta=[x-y for x,y in zip(P,Q0)]
    D=sum(v*v for v in delta);N2=sum(v*v for v in N);dot=sum(z*n for z,n in zip(delta,N))
    if not 0<dot or min(root_bounds(N2))<=0:raise ValueError('Wrong normal sign or a singular equator')
    _,central_upper=root_bounds(N2);normal_component_lower=dot/central_upper
    u=Q(1,10)
    if not u<Q(2,7):raise ValueError('Normal ball exceeds the proven reach')
    S=D-2*u*normal_component_lower+u*u
    _,error_upper=root_bounds(S);lower=u-error_upper
    def out(x):return [float(np.nextafter(float(x),-np.inf)),float(np.nextafter(float(x),np.inf))]
    result=dict(actual_shoulder=PREF,measured_Q=[out(x) for x in Q0],measured_P=[out(x) for x in P],
       tangent=[out(x) for x in T],radius=str(u),R149_proved_reach_lower='2/7',
       exact_binary_jet_normal_ball_gap_lower=str(lower),distance_lower=out(lower)[0],
       witness_upper=out(root_bounds(D)[1])[1],relative_to_diameter_upper_lower=out(lower/Q('2.85460'))[0])
    a.out.mkdir();dn.dump(a.out/'return.json',result);print(json.dumps(result),flush=True)


if __name__=='__main__':
    q=argparse.ArgumentParser(description=__doc__)
    for k in ('phase','out'):q.add_argument('--'+k,type=Path,required=True)
    main(q.parse_args())
