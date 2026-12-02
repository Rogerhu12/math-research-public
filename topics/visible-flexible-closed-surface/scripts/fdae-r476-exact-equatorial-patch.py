"""Define an exact equatorial Gaussian correction on 38f and verify its global geometric margins."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib
import json
import math
import os
from pathlib import Path
import sys
import numpy as np


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def ceil_sqrt(x):
    d=2**80
    n=x.numerator*d*d;z=math.isqrt(n//x.denominator)
    return Q(z if z*z*x.denominator>=n else z+1,d)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('scripts','field','reference','uniform','geometry','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--width',type=Q,default=Q(1,512));ap.add_argument('--arc',type=int,default=2560)
    a=ap.parse_args();sys.path.insert(0,str(a.scripts));w=a.width
    if not 0<w<Q(1,8):raise ValueError('equatorial support meets other atlas features')
    J=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-circle-proof');T=J.T;C=J.C;S=J.S
    G=importlib.import_module('2026-12-02-2f975-fixed-r436-global-geometry-transfer')
    with np.load(a.field) as z:
        field=hashlib.sha256(z['temporal'].tobytes()).hexdigest();deg=int(z['ks'][-1])
        # Equal central tensor rows at all time controls make the actual
        # restricted body's complete two-jet independent of the time parameter.
        rr=z['temporal'].reshape(len(z['temporal']),int(z['spans'])+int(z['equator_multiplicity'])-2,2*deg+1,3)
        mid=int(z['spans'])//2
        if not np.all(rr[:,mid-1:mid+2]==rr[0,mid-1:mid+2]):raise ValueError('time-dependent central body jet')
    if field!='38f431669ae30b1f8538a6c37b74c0d52020c42e52b3e8eaa15e1b5c1ce03c76' or sha(a.field)!='69b4c49e35176656a404d749ba963c8223cf45d81251d09d04ec8ea2b9d40b13':raise ValueError('unknown parent')
    if sha(a.uniform)!='0f3a3c8d88685566d4af6304bb61e00dd86bf95415b6ecacd1d8e8c9de583df1' or sha(a.geometry)!='d8576174b2a0770bc80503047b3c72cc6010d5f01305e595d6ed6f03ce06dfcc' or sha(a.reference)!='275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5':raise ValueError('different directed input receipt or target')
    cert=json.loads(a.uniform.read_text());geom=json.loads(a.geometry.read_text())
    if cert['temporal']!=field or geom['temporal']!=field or geom['metric']!=cert['reference']:raise ValueError('mismatched geometry/reference')
    r=cert['records'][0];d=1+max(75,deg,49,16)
    if r['chart']!=0 or r['material_v']!='1':raise ValueError('wrong equatorial restriction')
    Zlo,Zhi=map(Q,r['normal_squared_whole_circle']);Hlo,Hhi=map(Q,r['angular_second_unnormalized'])
    if Zlo<=0 or not (Hlo>0 or Hhi<0):raise ValueError('angular denominator not separated')
    Amin,Amax=map(Q,r['unnormalized_difference']);amax=max(abs(Amin),abs(Amax))
    denlo=Zlo*min(abs(Hlo),abs(Hhi));denhi=Zhi*max(abs(Hlo),abs(Hhi));N=ceil_sqrt(Zhi)
    arc=T.Arc(a.arc);ph=C.parts(S.F.Bound(),[(Q(1),Q(1))],True,False,False)
    vel=(ph[1].square()+ph[4].square()).sqrt();Qinv=Q(float((arc.L/vel).square().h))
    amp=Qinv*N*amax/denlo;der=amp*d*(10+7*denhi/denlo)
    # f=(s^2/2)(1-s^2/w^2)_+^3, s=q-1/2.
    height=w*w*amp/2;mer_s=4*w*amp/Q(float(arc.L.l));ang_u=w*w*der/2
    ref,rk=G.controls(a.reference);rh,rd=G.bounds(ref,rk)
    L=Q(float(arc.L.l));mer=1-(rd[0]+rd[1])/L;az=Q('1.02')-rh[1]
    extra=(mer_s/mer+ang_u/az)/(1-Q('.000056664'))
    prev={k:Q(v) for k,v in geom['geometry'].items()}
    sup=prev['sup']+height;lip=prev['intrinsic']+extra;D=Q('3.69317385')+2*sup
    mat=Q(185220032082396606602181,10**24);image=Q('.16')-2*sup
    if not (2*lip<1 and 2*sup<Q('.370') and mat>D/20 and image>0):raise ArithmeticError('explicit width too large for geometric transfer')
    definition=dict(version=1,parent=field,reference=cert['reference'],warp=cert['warp'],width=str(w),
        coordinate='signed s=q-1/2 in the single true untrimmed normalized meridian arclength',
        angular_profile='n*(Kg*S^2-(L*H-M^2))/(S*H*q_x^2) from true parent equator; n=VcrossU, S=norm(n)^2; L,M,H=n dot B,M,H',
        position='parent + R_h*profile(theta)*s^2/2*(1-s^2/w^2)_+^3; theta=u-h')
    ident=hashlib.sha256(json.dumps(definition,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    out=dict(definition=definition,field=ident,source=sha(Path(__file__)),uniform=sha(a.uniform),geometry=sha(a.geometry),
             degree_per_cartesian_jet=d,arc=a.arc,bounds={k:str(v) for k,v in dict(P=amp,Pu=der,added_height=height,added_meridian=mer_s,added_angular=ang_u,
             added_intrinsic=extra,total_intrinsic=lip,diameter=D,material_over_D=mat/D,image_test=image,meridian_q_inverse_square=Qinv).items()})
    tmp=a.out.with_suffix('.tmp');tmp.write_text(json.dumps(out)+'\n');os.replace(tmp,a.out);print(json.dumps(dict(field=ident,bounds={k:float(Q(v)) for k,v in out['bounds'].items()})),flush=True)


if __name__=='__main__':main()
