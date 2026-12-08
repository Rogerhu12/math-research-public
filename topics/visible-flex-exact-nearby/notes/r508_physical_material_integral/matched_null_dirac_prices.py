"""Uniform multiplication prices for the full two-profile characteristic weak system."""
import json
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from matched_optical_weak_moments import root,up,down,bounds,fmt


def run():
    metric=json.loads(Path('metric.json').read_text())
    kdoc=json.loads(Path('clipped-curvature.json').read_text())
    T=np.load('tube-0.03.npy');V=np.load('variation-0.03.npy')
    if T.shape!=(2952,7) or V.shape!=(2952,13):
        raise ValueError('incomplete real projection of the R592 tube')
    rs,rn=F(4.671418214845624),F(6.230920331077978)
    T0,T1=rn-rs-F('2e-9'),rn-rs+F('2e-9')
    lo,hi=rs+F('.00014'),rn-F('.00014')
    r0,r1=1/F('1.358273'),1/F('.820988')
    Fmax=F('.00061')
    rows=[]
    for row in kdoc['rows']:
        i=row['index'];m=metric[i];l,r=max(F(m['l']),lo),min(F(m['r']),hi)
        if r<=l:continue
        w0=F(m['w'][0])*(1-F('1e-8'));w1=F(m['w'][1])*(1+F('1e-8'))
        k0,k1=map(F,map(float,row['minusK']))
        z0,z1=root(k0,2),root(k1,2,True)
        W0=F(float(T[i,6]));W1=F('4.426');C0=F(float(T[i,5]))
        mc=min(F(float(V[i,10])),F('1.142')/C0)
        tm=min(F(1,2),max(abs(l-(rs+rn)/2),abs(r-(rs+rn)/2))/T0+F('2e-9'))
        rows.append([r-l,z0,z1,w0,w1,W0,W1,C0,mc,tm])
    d=F('.000140001')
    for mu in (F('20.54'),F('2.27355')):
        rows.append([d,F(0),root(d*mu,2,True),1/F('1.112'),F('1.726'),
                     F('.627'),F('4.426'),F('.385'),F('1.142')/F('.385'),F(1,2)])
    B0=B1=F(0);slots=[[] for _ in range(5)]
    for dt,z0,z1,w0,w1,W0,W1,C0,mc,t in rows:
        # Each row is per unit of (w W)^-1 d tau. Preserve this common
        # unknown weight when bounding a quotient by the true B.
        b0=down(z0/T1);b1=up(z1/T0);weight0=down(1/(w1*W1));weight1=up(1/(w0*W0))
        B0+=down(dt*b0*weight0);B1+=up(dt*b1*weight1)
        I=up((2*z1*z1+3*w1*w1*Fmax/W0)/(C0*r0))
        D=up(b1*2*(F('1.515')*mc+F('.515'))/(r0*root(W0,2)))
        A=up(1/(T0*T0*r0))
        for s,c in zip(slots,(I,I*t+D/2,I*t*t+A+D*t,D,A)):
            s.append((dt,up(c),b0,weight0,weight1))
    def quotient(values):
        # Prove int[(numerator - p z/T)/(w W)] <= 0 for each actual foot.
        l,r=F(0),F(256)
        def residual(p):
            result=F(0)
            for dt,c,b,wl,wh in values:
                delta=c-p*b
                result+=up(dt*delta*(wh if delta>=0 else wl))
            return result
        if residual(r)>0:raise ValueError('insufficient scalar comparison')
        for _ in range(26):
            m=(l+r)/2
            if residual(m)>0:l=m
            else:r=m
        return r
    v0,v1,v2,D,A=map(quotient,slots)
    candidates=[]
    for n in range(8,65):
        k=F(n,16)
        a,b=v0/k,v2*k
        # For profiles (1, k t) the constant derivative coefficient is
        # k. After dividing the entire system by k these are absolute
        # diagonal bounds. The off-diagonal bound v1 is unchanged.
        norm=(a+b+root((a-b)**2+4*v1*v1,2,True))/2
        candidates.append((norm,k))
    price,scale=min(candidates)
    first=price.numerator//(3*price.denominator)+1
    return {'B':bounds((B0,B1)),'symmetricMultipliersOverB':
            [fmt(x,True) for x in (v0,v1,v2)],'BprimeOverB':fmt(D,True),'AoverB':fmt(A,True),
            'profileScale':str(scale),'normalizedBound':fmt(price,True),'firstInvertible':first,
            'inverseAt355':fmt(1/(3*355-price),True)}

if __name__=='__main__':print(json.dumps(run(),sort_keys=True))
