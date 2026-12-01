"""Explicit, positive two-coordinate extension of the prescribed equator Jacobian."""
import argparse
from functools import lru_cache
from importlib import import_module
from pathlib import Path
import json
import numpy as np

M=import_module('3f95_strong_waist_equator_arclength_map')
D=M.D
BASE='8276ece80c8a261b327422f588128e62e0f22ac16e97819a5427d58a7e100058'
WIDTH=.12
RATE=512.


def product(a,b):
    x,dx,ddx=a; y,dy,ddy=b
    return np.stack((x*y,dx*y+x*dy,ddx*y+2*dx*dy+x*ddy))


def power(a,p):
    x,d,dd=a
    return np.stack((x**p,p*x**(p-1)*d,p*x**(p-1)*dd+p*(p-1)*x**(p-2)*d*d))


class Family:
    def __init__(self,base):
        if base.physical!=BASE:raise ValueError('registered arclength position is required')
        self.base=base
        self.original,self.m,self.rb=base.original,base.m,base.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        self.identity=dict(parent=base.physical,source=D.C.sha(__file__),g=self.original.metric_id,
                           width=WIDTH.hex(),angular_saturation=RATE.hex(),order='angular then meridian')
        self.physical=D.S.identity(self.identity)

    @lru_cache(maxsize=25)
    def traces(self,h):
        u=2*np.pi*np.arange(64)/64
        z=self.base.base.six(0,[0.],u,h)[1:3,0]
        c=np.fft.rfft(z,axis=1)[:,:14]/64
        c[:,1:]*=2
        g=self.original.geometry(0,np.array([0.]),np.array([0.]))[0][0,0]
        if g[0,1]!=0.:raise ValueError('target has a mixed equatorial coefficient')
        return c,np.sqrt(g[0,0])

    def slopes(self,u,h):
        th,t1,t2=self.base.coordinate(u,h)
        c,meridian=self.traces(h)
        k=np.arange(c.shape[1])
        angle=np.exp(1j*np.outer(th,k))
        v,u0=np.stack([np.einsum('nk,ekd->end',angle*(1j*k)**j,c).real for j in range(3)],axis=1)
        def compose(trace):
            x,d,dd=trace
            return np.stack((x,d*t1[:,None],dd*t1[:,None]**2+d*t2[:,None]))
        V,T=compose(v),compose(u0)
        m=product(product(V,T).sum(axis=-1),power(product(T,T).sum(axis=-1),-1))
        normal=V-product(m[...,None],T)
        a=meridian*power(product(normal,normal).sum(axis=-1),-.5)
        k,cf=self.base.circle(h)
        e=np.exp(1j*np.outer(th,k))
        j=1+np.real(e@cf)
        js=np.real(e@(1j*k*cf))
        jss=np.real(e@(-k*k*cf))
        invspeed=np.stack((j,js*t1,jss*t1**2+js*t2))
        b=-product(product(a,m),invspeed)
        return a,b

    def coordinates(self,s,u,h):
        one=1-(s/WIDTH)**2
        w=one**3
        wp=-6*s*one**2/WIDTH**2
        wpp=-6*one**2/WIDTH**2+24*s*s*one/WIDTH**4
        cut=np.array([s*w,w+s*wp,2*wp+s*wpp])
        den=np.array([1+(RATE*s)**2,2*RATE**2*s,2*RATE**2])
        t,tp,tpp=product(cut,power(den,-1))
        _,(b,bp,bpp)=self.slopes(u,h)
        U=u+t*b; Us=tp*b; Uu=1+t*bp
        Uss=tpp*b; Usu=tp*bp; Uuu=t*bpp
        (a,ap,app),_=self.slopes(U,h)
        k,kp,kpp=cut
        X=s+k*(a-1)
        Xs=1+kp*(a-1)+k*ap*Us
        Xu=k*ap*Uu
        Xss=kpp*(a-1)+2*kp*ap*Us+k*(app*Us**2+ap*Uss)
        Xsu=kp*ap*Uu+k*(app*Us*Uu+ap*Usu)
        Xuu=k*(app*Uu**2+ap*Uuu)
        return np.stack((X,Xs,Xu,Xss,Xsu,Xuu)),np.stack((U,Us,Uu,Uss,Usu,Uuu))

    def six(self,j,x,u,h=0.):
        x,u=np.atleast_1d(x),np.atleast_1d(u)
        if j not in (0,5):return self.base.six(j,x,u,h)
        offset=float(j==5)
        s=x-offset
        active=np.abs(s)<WIDTH
        if not active.any():return self.base.six(j,x,u,h)
        out=np.empty((6,len(x),len(u),3))
        if not active.all():out[:,~active]=self.base.six(j,x[~active],u,h)
        for i in np.flatnonzero(active):
            X,U=self.coordinates(s[i],u,h)
            if s[i]==0:
                z=self.base.six(j,[offset],U[0],h)[:,0]
            else:
                z=np.stack([self.base.six(j,[q+offset],[v],h)[:,0,0]
                            for q,v in zip(X[0],U[0],strict=True)],axis=1)
            P,V,T,A,B,C=z
            _,xs,xu,xss,xsu,xuu=X[...,None]
            _,us,uu,uss,usu,uuu=U[...,None]
            out[:,i]=np.stack((P,V*xs+T*us,V*xu+T*uu,
                A*xs**2+2*B*xs*us+C*us**2+V*xss+T*uss,
                A*xs*xu+B*(xs*uu+xu*us)+C*us*uu+V*xsu+T*usu,
                A*xu**2+2*B*xu*uu+C*uu**2+V*xuu+T*uuu))
        return out


def observe(field,ext,files):
    edge=import_module('3f95_strong_waist_return_small_edge')
    f=edge.parent(field,ext,files)
    parent=M.Family(M.S.Family(f));new=Family(parent)
    angles=2*np.pi*(np.arange(97)+.23)/97
    before=np.zeros(3);after=np.zeros(3);rank=np.inf;det=np.inf
    for h in np.linspace(0,np.pi/3,13):
        G=new.original.geometry(0,np.array([0.]),angles)[0]
        for body,peak in [(parent,before),(new,after)]:
            Z=body.six(0,[0.],angles,h)[1:3,0].transpose(1,0,2)
            I=Z@Z.swapaxes(-1,-2)
            L=np.linalg.inv(np.linalg.cholesky(G[0]))
            R=L@I@L.swapaxes(-1,-2)-np.eye(2)
            peak[:]=np.maximum(peak,np.max(abs(R[:,[0,0,1],[0,1,1]]),axis=0))
        for s in (-.11,-.04,-.001,0.,.001,.04,.11):
            X,U=new.coordinates(s,angles,h)
            det=min(det,np.min(X[1]*U[2]-X[2]*U[1]))
    u=np.array([.13,2.4])
    x=np.array([.021]);h=.37
    hh=2e-6
    z=new.six(0,x,u,h)
    fdv=(new.six(0,x+hh,u,h)-new.six(0,x-hh,u,h))/(2*hh)
    fdu=(new.six(0,x,u+hh,h)-new.six(0,x,u-hh,h))/(2*hh)
    fd=max(np.max(np.abs(a-b)) for a,b in zip((fdv[0],fdv[1],fdv[2],fdu[0],fdu[1],fdu[2]),z[[1,3,4,2,4,5]]))
    print(json.dumps(dict(physical=new.physical,parent=parent.physical,g=new.original.metric_id,
              relative_components_before=before.tolist(),relative_components_after=after.tolist(),
              minimum_map_det=float(det),six_jet_finite_difference=float(fd),angles=97,phases=13)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('field',type=Path);p.add_argument('exterior',type=Path);p.add_argument('overlays',type=Path,nargs=2)
    v=p.parse_args();observe(v.field,v.exterior,v.overlays)
