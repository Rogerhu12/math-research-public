"""Continuous time models for both moderate-shell loads in the weak form."""
from decimal import Decimal, localcontext
from pathlib import Path
import sys
import numpy as np
from moderate_signed_primitive import Ball,E,R,H,L,EW,g,Z,lo,hi,observe
from r508_material_scalar import prefix

def moment_table(n=32768):
    # |rho''| <= 416 and |(s^j rho)''| <= 482 for j=0,1,2.
    # Trapezoid remainder over any prefix <= 482/(12 n^2).
    with localcontext() as ctx:
        ctx.prec=70
        y=[]
        for i in range(n//2+1):
            if i==0: y.append(0.); continue
            x=Decimal(i)/Decimal(n)
            z=Decimal(4)-1/(x*(1-x))
            y.append(0. if z < -80 else float(z.exp()))
    f=np.array(y+y[-2::-1])
    f=Ball(f,abs(f)*1e-15+2e-34)
    t=Ball(np.arange(n+1)/n)
    rows=[]
    for a in [f,t*f,t*t*f]:
        table=prefix((a.at(slice(None,-1))+a.at(slice(1,None)))*(.5/n))
        table.r+=482/(12*n*n)+1e-15
        rows.append(table)
    mass=rows[0].at(-1)
    assert mass.hull()[0]>.37
    def cdf(x):
        if x.hull()[1]<=0:return [Ball(0.)]*3
        if x.hull()[0]>=1:return [Ball(1.),rows[1].at(-1)/mass,rows[2].at(-1)/mass]
        # Clamp at the endpoints; the primitive is globally 1-Lipschitz.
        z=float(np.clip(x.c,0.,1.))
        j=min(n-1,int(np.floor(n*z)));w=Ball(z)*n-j
        return [(t.at(j)+(t.at(j+1)-t.at(j))*w+Ball(0.,x.r+18/(8*n*n)+1e-14))/mass for t in rows]
    return cdf

def profile(mid,control,cdf):
    t=(R-mid)/H
    if t.hull()[1]<control or t.hull()[0]>control+4*L+EW:return [Ball(0.)]*3
    z=[Ball(0.) for _ in range(3)]
    for d,jump in zip((0,L,3*L,4*L),(1,-2,2,-1)):
        xp=t-control-d
        if xp.hull()[1]<=0:continue
        b0,b1,b2=cdf(xp/EW)
        z[0]+=jump*.5*H*H*(xp*xp*b0-2*xp*EW*b1+EW*EW*b2)
        z[1]-=jump*H*(xp*b0-EW*b1)
        z[2]+=jump*b0
    return z

def write_source(destination):
    cdf=moment_table()
    edges=np.unique(np.r_[np.linspace(lo,hi,1601),[t for t in Z.times if lo<t<hi]])
    fixed=observe((lo+hi)/2,(lo+hi)/2)
    fees={}
    for m in (3,7):
        fees[m]=np.empty((len(edges)-1,2,2,m+1,3))
    for ix,(left,right) in enumerate(zip(edges,edges[1:])):
        center=(Ball(left)+Ball(right))*.5
        half=(Ball(right)-Ball(left))*.5
        coeff=observe(left,right)
        for col,shift in enumerate(g.design):
            d,dp,dpp=profile(center,shift,cdf)
            ed=Ball(0.,.500001*half.mag()**2)
            # Each smoothed signed rectangle has disjoint transitions with
            # jumps at most two and probability density less than 2.65.
            edp=Ball(0.,2.651/(H*EW)*half.mag()**2)
            for m,(A,B,G) in coeff.items():
                Q=Ball(fixed[m][1].c)
                for row,(alpha,beta) in enumerate([(-A,-Q),(B-Q,G)]):
                    v0=alpha*dp+beta*d
                    v1=half*(alpha*dpp+beta*dp)
                    err=v0.r+v1.r+(alpha*edp+beta*ed).mag()
                    fees[m][ix,col,row]=np.stack((v0.c,v1.c,err*(1+1e-12)+1e-26),axis=-1)
    np.savez(destination/'moderate-certified-load.npz',edges=edges,m3=fees[3],m7=fees[7])
    print('CERTIFIED_MODERATE_LOAD_CELLS',len(edges)-1,flush=True)

if __name__=='__main__':
    from os import environ
    write_source(Path(environ['R540_MODELS']))
