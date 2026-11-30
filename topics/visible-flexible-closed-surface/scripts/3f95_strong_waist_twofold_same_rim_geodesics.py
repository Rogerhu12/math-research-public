"""Same-rim returning Clairaut geodesics independent of the lower rim placement."""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq


path=Path(__file__).with_name('3f95_strong_waist_twofold_clairaut_screen.py')
spec=importlib.util.spec_from_file_location('paths',path);P=importlib.util.module_from_spec(spec);spec.loader.exec_module(P)
M=P.M


def returning(c,order):
    nodes,weights=leggauss(order)
    vmin=np.sqrt(1-np.sqrt(1-(.625**.2)**2))
    def radial(v):
        y=v*np.sqrt(2-v*v)
        return 1-.75*y+.2*y**6
    vt=brentq(lambda v:radial(v)-c,0,vmin,xtol=5e-15)
    yy=vt*np.sqrt(2-vt*vt)
    L=U=0.
    for lo,hi in zip(sorted({0.,min(.045,vt),vt})[:-1],sorted({0.,min(.045,vt),vt})[1:]):
        st=np.sqrt(vt-hi);en=np.sqrt(vt-lo)
        s=(st+en)/2+(en-st)*nodes/2
        v=vt-s*s
        root=np.sqrt(2-v*v);y=v*root
        # y(vt)-y(v) from rationalized difference of squares, independent
        # of small subtraction at the turning point.
        dy=s*s*(vt+v)*(2-vt*vt-v*v)/(yy+y)
        dr=dy*(.75-.2*sum(yy**i*y**(5-i) for i in range(6)))
        r=c+dr
        fp=np.where(v<=.045,2*.045*(v/.045)**4*(2.5-3*v/.045+(v/.045)**2),2*v-.045)
        rv=(-.75+1.2*y**5)*(2*(1-v*v)/root)
        speed=np.hypot(rv,1.25*fp)
        dlen=speed*(2*s)*r/np.sqrt(dr*(r+c))
        L+=(en-st)*(weights@dlen)
        U+=(en-st)*(weights@(dlen*c/r**2))
    return vt,L,U


def main():
    a=argparse.ArgumentParser();a.add_argument('shoulder',type=Path)
    a.add_argument('--nu',type=int,default=72);a.add_argument('--dirs',type=int,default=405)
    a.add_argument('--K',type=float,default=2.67)
    o=a.parse_args();p=M.M.Outer(o.shoulder)
    ws=M.directions(o.dirs);u=np.arange(o.nu)*2*np.pi/o.nu
    cs=np.r_[np.linspace(.432,.97,65),.975,.98,.985,.99,.995,.9975,.9985,.999,.9995,.9999]
    roots=[];worst=(np.inf,None);point_gram=(0,None)
    def data(x):
        z=p.flat_jets([1.],x)[:3,0]
        return z
    p0,v0,u0=data(u)
    for c in cs:
        vt,L,U=returning(c,105)
        _,L2,U2=returning(c,180)
        if abs(L-L2)+abs(U-U2)>1e-8:raise ArithmeticError((vt,L,U,L2,U2))
        best=(np.inf,None);km=0
        for sign in (-1.,1.):
            p1,v1,u1=data(u+sign*U)
            x0=-np.sqrt(1-c*c)*v0+sign*c*u0
            x1=np.sqrt(1-c*c)*v1+sign*c*u1
            chord=p1-p0
            aa=np.arccos(np.clip(x0@ws.T,-1,1));bb=np.arccos(np.clip(x1@ws.T,-1,1))
            d=chord@ws.T
            dl=M.ceiling(aa,bb,L,o.K)-d
            i,j=np.unravel_index(np.argmin(dl),dl.shape)
            info=dict(u=float(u[i]),c=sign*c,advance=sign*U,turn=vt,length=L,w=ws[j].tolist())
            if dl[i,j]<best[0]:best=(float(dl[i,j]),info)
            ratio=(np.linalg.norm(chord,axis=-1)/L)**2-1
            if ratio.max()>point_gram[0]:
                point_gram=(float(ratio.max()),dict(c=sign*c,u=float(u[np.argmax(ratio)]),length=L,advance=U))
            a,b=0.,30.
            tangent=np.max(np.arccos(np.clip(np.sum(x0*x1,axis=-1),-1,1)))/L
            for _ in range(31):
                m=(a+b)/2
                if tangent<=m and np.min(M.ceiling(aa,bb,L,m)-d)>=0:b=m
                else:a=m
            km=max(km,a)
        roots.append((km,best))
        if best[0]<worst[0]:worst=best
    print(json.dumps(dict(stage='same-upper-rim-returning-geodesic-observation',
        shoulder=p.shoulder_archive,K=o.K,worst=worst,maximum_required_K=max(roots,key=lambda z:z[0]),
        positive_metric_point_lower=point_gram,sampled_constants=len(cs),sphere=len(ws),source='original unclipped developed upper rim')),flush=True)


if __name__=='__main__':main()
