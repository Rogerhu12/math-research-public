"""Bound the correction from the printed R329 mouth to its exact macro/quintic jets."""
import argparse
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from mpmath import iv


def frac(value):
    return F(float(value))


def ivf(q):
    return iv.mpf(q.numerator)/iv.mpf(q.denominator)


def upper(a):
    return F(math.nextafter(float(abs(a).b),math.inf))


def native(r):
    I=iv.mpf
    k=iv.sqrt(72)
    epsilon=I(8)/10**11
    w0=I(55)/10**6
    w=w0/r**17
    wr=-17*w/r
    phase=k*iv.ln(r)
    c,s=iv.cos(phase),iv.sin(phase)
    f=epsilon*r**9*c
    fp=epsilon*r**8*(9*c-k*s)
    fpp=-(wr/w)*(fp-9*f/r)
    u=-epsilon*(3/iv.sqrt(8))*w0*s/r**8
    up=-w*fp
    upp=-9*wr*f/r
    gu,gf,eu=I(32)/9,I(9)/2,I(5)/9
    g=gu*u*u+gf*f*f
    gp=2*(gu*u*up+gf*f*fp)
    gpp=2*(gu*(up*up+u*upp)+gf*(fp*fp+f*fpp))
    e=eu*up*up+fp*fp/2
    h=iv.sqrt(r*r-g)
    hp=(r-gp/2)/h
    hpp=(1-hp*hp-gpp/2)/h
    v=iv.sqrt(1+w*w-e-hp*hp)
    vp=(w*wr-eu*up*upp-fp*fpp/2-hp*hpp)/v
    return (h,hp,hpp),(None,v,vp),(u,up,upp),(f,fp,fpp)


def exact_correction(knots,fields,r):
    """Exact binary endpoint interpolation at the rational analytic port."""
    l,h=map(frac,knots[-2:])
    if not l<=r<=h:
        raise ValueError('Rational mouth is outside the final physical PVA interval')
    dt=h-l
    tau=(r-l)/dt
    out=np.empty((3,)+fields[0].shape[1:],dtype=object)
    for m in np.ndindex(fields[0].shape[1:]):
        (v0,v1),(d0,d1),(j0,j1)=[tuple(frac(z[i][m]) for i in [-2,-1]) for z in fields]
        controls=[v0,v0+dt*d0/5,v0+2*dt*d0/5+dt**2*j0/20,
                  v1-2*dt*d1/5+dt**2*j1/20,v1-dt*d1/5,v1]
        for d in range(3):
            n=len(controls)-1
            out[(d,)+m]=sum(F(math.comb(n,k))*(1-tau)**(n-k)*tau**k*bc for k,bc in enumerate(controls))
            controls=[n*(y-x)/dt for x,y in zip(controls,controls[1:])]
    return out


def certify(data,coefficient,port):
    iv.dps=70
    grid=json.loads(Path(data).read_text())
    rows=grid['rows']
    p=json.loads(Path(port).read_text())
    if p['fundamental']!=3 or p['correctedAxisHeight']!=.85 or p['physicalScale']!=.5:
        raise ValueError('Require the R329 physical registration')
    with np.load(coefficient) as z:
        fields=tuple(z[k] for k in ['delta','derivative','second'])
    r=F(27,20)
    delta=exact_correction([rows[-2][3],rows[-1][3]],fields,r)
    h,z,u,f=native(ivf(r))
    printed=np.asarray(p['cylindricalRadialPVA'])
    errors=np.empty_like(delta)
    for d,j,m in np.ndindex(delta.shape):
        v=ivf(delta[d,j,m])
        if (j,m)==(0,0):v+=h[d]
        if (j,m)==(2,0):
            if d==0:v=ivf(F(17,10))
            else:v+=z[d]
        if m==1:
            v+=u[d] if j==0 else (-u[d]/3 if j==1 else f[d])
        v*=ivf(F(1,2)**(1-d))
        errors[d,j,m]=upper(v-ivf(frac(printed[d,j,m])))
    size=np.empty((3,3),dtype=object)
    for d in range(3):
        for b in range(3):
            size[d,b]=sum(errors[d,c,m]*(3*m+(c!=2))**b for c,m in np.ndindex(errors.shape[1:]))
    # Right quintic Hermite basis at t=s/L: H, H', H''. Integer coefficient
    # absolute sums upper-bound their sup norm and work at the knots as well.
    H=[[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[F(0),0,0,F(1,2),-1,F(1,2)]]
    L=frac(.57)
    bounds=[]
    for a in range(3):
        bounds.append([sum(sum(map(abs,h0))*L**(d-a)*size[d,b] for d,h0 in enumerate(H)) for b in range(3)])
        H=[[j*x for j,x in enumerate(h0) if j] for h0 in H]
    def display(matrix):
        return [[math.nextafter(float(x),math.inf) for x in row] for row in matrix]
    assert max(max(row) for row in bounds)<F(1,10**10)
    return dict(mouthResiduals=display(size),fullBridgeCorrection=display(bounds),rationalRadius=str(r),
                records={str(Path(p).name):hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in (data,coefficient,port)})


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('data');ap.add_argument('coeff');ap.add_argument('port')
    a=ap.parse_args();print(json.dumps(certify(a.data,a.coeff,a.port),indent=2))
