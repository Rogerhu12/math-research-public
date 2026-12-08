"""Midpoint and jump prices for all radial complements on the fixed physical mesh."""
import argparse
import json
import struct
from functools import lru_cache
from pathlib import Path

import numpy as np
from material_terminal_lift_residual import Ball, EPS
from material_terminal_form_change import local_table
from material_terminal_load_budget import radial_file
from material_terminal_panel_grid import Inputs
from material_terminal_radial_complement import (Q, add, leg, product, derivative,
    primitive, magnitude, angular_bound)


@lru_cache(None)
def midpoint_shapes(p):
    powers = [[Q(1)]]
    for _ in range(3):
        powers.append(product(powers[-1], [-1, 2]))
    result = []
    for k in range(p+1):
        u = [Q(1)] if k == 0 else [-1, 2] if k == 1 else [
            x/Q(2*k-1) for x in add(leg(k), leg(k-2), -1)]
        du = derivative(u) or [Q(0)]
        cols = []
        for power in powers:
            df, val = product(power, du), product(power, u)
            cols.append([magnitude(a,p) for a in (df,val,primitive(df),primitive(val))])
        result.append((magnitude(du,0),magnitude(u,0),cols))
    return result


def cubic_symbols(cells, local):
    l,r = cells[0][0],cells[-1][1]
    def sample(x):
        t=l+(r-l)*(x+1)*.5
        a,b,_,s = next((row for row in cells if row[0] <= t <= row[1]),
                       cells[0] if x < 0 else cells[-1])
        y=((t-a)+(t-b))/(b-a)
        return s[:,0]+y*(s[:,1]+y*(s[:,2]+y*s[:,3]))
    v0,v1,v2,v3 = [sample(x) for x in (-1.,-.5,.5,1.)]
    e,o = (v3+v0)*.5,(v3-v0)*.5
    t2=(e-(v1+v2)*.5)*(4./3.)
    t3=(o-(v2-v1))*(4./3.)
    coeff = [Ball(a) for a in (e-t2,o-t3,t2,t3)]
    j=np.arange(v0.shape[-1]); w=np.where(j,2.,1.)
    size=np.stack([angular_bound(v,w) for v in coeff])
    angle=np.stack([angular_bound(v,w*(3*j)) for v in coeff])
    h=Ball(r)-l
    error=np.zeros(4)
    k0,k1,k2,k3=coeff
    for a,b,e0,s in cells:
        A=((Ball(a)-l)+(Ball(b)-r))/h
        B=(Ball(b)-a)/h
        d0=Ball(s[:,0])-(k0+A*(k1+A*(k2+A*k3)))
        d1=Ball(s[:,1])-B*(k1+A*(2*k2+3*A*k3))
        d2=Ball(s[:,2])-B*B*(k2+3*A*k3)
        d3=Ball(s[:,3])-B*B*B*k3
        controls=(d0-d1+d2-d3,d0-d1/3-d2/3+d3,d0+d1/3-d2/3-d3,d0+d1+d2+d3)
        mag=np.maximum.reduce([q.mag() for q in controls])
        error=np.maximum(error,angular_bound(Ball(mag),w)+np.asarray(e0[:4])+local(a,b))
    return size,angle,error*(1+12*EPS)+1e-140


def prices(cells,local):
    p=6;om=1062.;d=.0998
    h=Ball(cells[-1][1])-cells[0][0];hi=h.mag();lo=float(h.c-h.r)
    t=(hi/(2*p-1))*(1+4*EPS)
    amp,da,err=cubic_symbols(cells,local)
    a=np.zeros((p+1,3));balance=np.zeros_like(a)
    for k,(der,val,cols) in enumerate(midpoint_shapes(p)):
        rr,ss,gg=0.,0.,0.
        for i,(nd,ns,nr,nv) in enumerate(cols):
            D,S,G,V=amp[i]
            rr+=nd*D/lo+nr*da[i,1]+hi*nv*V
            ss+=(ns+nr)*S+hi*nv*da[i,2]
            gg+=hi*nv*G
        rr+=der/lo*(err[0]+t*om*err[1])+t*val*err[3]
        ss+=val*(err[1]+t*om*err[2])
        a[k]=[rr,ss,gg]
        balance[k]=a[k]*[1.,om,om**2]/max(der,hi*om*val)
    a=(a+1e-140)*(1+100*EPS)
    balance=np.maximum(balance,1e-40)
    total=np.sum(balance)*(1+4*balance.size*EPS)
    return (hi/d)*total*(a*a/balance)*(1+60*EPS)+1e-145


if __name__=="__main__":
    q=argparse.ArgumentParser()
    q.add_argument("--bank",action="append",required=True,type=Path)
    for k in ("radial","local","out"):
        q.add_argument("--"+k,required=True,type=Path)
    q.add_argument("--part",required=True,type=int,choices=range(4))
    z=q.parse_args();bank=Inputs(z.bank);rd=radial_file(z.radial);loc=local_table(z.local)
    m=len(rd)*z.part//4;n=len(rd)*(z.part+1)//4
    with z.out.open("wb") as f:
        f.write(b"MIDJ0001")
        for a,b,*_ in rd[m:n]:
            cells,_,_=bank.clip(a,b)
            Qm=prices(cells,loc)
            if not (np.isfinite(Qm).all() and np.all(Qm>=0)):
                raise ArithmeticError("invalid projected-square bound")
            f.write(struct.pack("<2d",a,b))
            f.write(np.ascontiguousarray(Qm,dtype="<f8").tobytes())
    import hashlib
    print(json.dumps(dict(first=m,end=n,fileSha256=hashlib.sha256(z.out.read_bytes()).hexdigest())))
