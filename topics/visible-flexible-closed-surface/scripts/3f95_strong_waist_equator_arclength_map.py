"""Extend a positive, finite-polynomial equator arclength coordinate across both walls."""
import argparse
from functools import lru_cache
from importlib import import_module
import json
from pathlib import Path
import numpy as np

S=import_module('3f95_strong_waist_exact_foot_equator_scale')
D=S.D


class Family:
    def __init__(self,scaled):
        self.base=scaled
        self.original,self.m,self.rb=scaled.original,scaled.m,scaled.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        if scaled.base.physical!='17ff3fa312de03b08860ea84d8565be47effcd031951ea97939edacdc0da5472' or scaled.strength!=1. or scaled.nodes!=384:
            raise ValueError('the speed and norming certificate is for the exact physical input')
        self.identity=dict(parent=scaled.physical,source=D.C.sha(__file__),g=self.original.metric_id,
                           construction='primitive of degree-14 square-root Taylor polynomial; anchor zero',
                           angular_degree=364,extension_width=scaled.belt.hex())
        self.physical=D.S.identity(self.identity)

    @lru_cache(maxsize=40)
    def circle(self,h):
        # Degree 364 requires at least 729 equally spaced samples for all
        # Fourier coefficients; 768 is also divisible by all endpoint angles.
        n=768
        u=2*np.pi*np.arange(n)/n
        X=self.base.base.six(0,[0.],u,h)
        G=self.original.geometry(0,np.array([0.]),np.array([0.]))[0][0,0,1,1]
        z=np.einsum('ui,ui->u',X[2,0],X[2,0])/G-1
        if max(abs(z))>.004:
            raise ArithmeticError('different speed field')
        p=np.zeros_like(z)+1;coeff=1.;power=np.ones_like(z)
        for i in range(1,15):
            coeff*=((.5-i+1)/i);power*=z;p+=coeff*power
        c=np.fft.rfft(p)[:365]/n
        k=np.arange(1,len(c))
        a=2*c[1:]/c[0].real
        return k,a

    def coordinate(self,u,h):
        k,a=self.circle(h)
        u=np.asarray(u);th=u.copy()
        for _ in range(6):
            e=np.exp(1j*np.outer(th,k))
            shift=np.real((e-1)@(a/(1j*k)))
            d=1+np.real(e@a)
            res=th-u+shift
            if max(abs(res))<3e-15:break
            th-=res/d
        else:raise ArithmeticError('circle inverse residual')
        dd=np.real(e@(1j*k*a))
        return th,1/d,-dd/d**3

    def six(self,j,x,u,h=0.):
        x,u=np.atleast_1d(x),np.atleast_1d(u)
        if j not in (0,5):
            return self.base.six(j,x,u,h)
        v=1-x if j==0 else x
        t=np.clip((v-1+self.base.belt)/self.base.belt,0.,1.)
        w=t**3*(10+t*(-15+6*t))
        wx=(1 if j==5 else -1)*30*t**2*(1-t)**2/self.base.belt
        wxx=60*t*(1-t)*(1-2*t)/self.base.belt**2
        result=np.empty((6,len(x),len(u),3))
        off=t==0
        if np.any(off):result[:,off]=self.base.six(j,x[off],u,h)
        if np.all(off):return result
        phi,du,duu=self.coordinate(u,h)
        delta=phi-u
        for i in np.flatnonzero(~off):
            y=self.base.six(j,x[i:i+1],u+w[i]*delta,h)[:,0]
            p,v0,tt,aa,bb,cc=y
            vx=(wx[i]*delta)[:,None];uu=(1+w[i]*(du-1))[:,None]
            result[:,i]=np.stack((p,v0+tt*vx,tt*uu,
                aa+2*bb*vx+cc*vx*vx+tt*(wxx[i]*delta)[:,None],
                (bb+cc*vx)*uu+tt*(wx[i]*(du-1))[:,None],
                cc*uu*uu+tt*(w[i]*duu)[:,None]))
        return result


def run(field,exterior,cache,previous,grid):
    p=S.O.T.B.Family(field,exterior,cache=cache)
    for f in previous:p=D.Family(p,f)
    parent=S.Family(p)
    child=Family(parent)
    n,u,t=grid
    angles=2*np.pi*(np.arange(u)+.147)/u
    xs=np.unique(np.r_[0.,(np.arange(n)+.17)/n,.045,.19318,.93602,1.])
    phases=np.linspace(0,np.pi/3,t)
    peaks=np.zeros((2,3))
    for h in phases:
        for j in (0,5):
            g=parent.original.geometry(j,xs,angles)[0]
            for i,f in enumerate([parent,child]):
                phys=f.six(j,xs,angles,h)
                gram,cur=S.O.measure(phys,g)
                ix=0 if j==0 else -1
                circle=np.sum(phys[2,ix]**2,axis=-1)/g[ix,:,1,1]-1
                peaks[i]=np.maximum(peaks[i],(np.max(gram),np.max(abs(cur)),np.max(abs(circle))))
    print(json.dumps(dict(stage='physical-equator-coordinate',physical=child.physical,parent=parent.physical,
          target=p.original.metric_id,angles=u,phases=t,radial=n,charts=[0,5],parent_score=peaks[0].tolist(),
          child_score=peaks[1].tolist(),material=D.W.material(*D.W.witnesses(child)))),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('field','exterior','cache'):p.add_argument(k,type=Path)
    p.add_argument('previous',type=Path,nargs=2)
    p.add_argument('--grid',type=int,nargs=3,default=[25,65,7])
    a=p.parse_args();run(a.field,a.exterior,a.cache,a.previous,a.grid)
