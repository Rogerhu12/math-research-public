"""Join the exact moving rim in two jets to the finite Cartesian Cauchy annulus."""
import argparse
import importlib.util
import json
from pathlib import Path
from functools import lru_cache
import numpy as np


def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


F=load('3f95_strong_waist_exact_foot_wing')
W,A,D=F.W,F.A,F.D


def value(poly,x,u):
    rows=[poly(float(x),d) for d in range(3)]
    k=np.arange(len(rows[0]));scale=np.full(len(k),2.);scale[0]=1.
    wave=np.exp(1j*np.outer(u,k))*scale[None,:]
    return np.stack([(wave@(rows[d]*(1j*k[:,None])**order)).real for d,order in D.pairs])


def solve_foot(state,v,ang):
    r=F.shape([v])[0][0][0,0]
    rho=1+.012*np.tanh((r-1)/.012)
    gap=(rho-F.R0)*(rho+F.R0)
    def move(t):
        beta,bt=state.frame(t,False)
        D=np.sqrt(F.R0**2+(1+beta**2)*gap)
        s=gap/(F.R0+D)
        J=F.R0+s*(1+beta**2-bt)
        return t+np.arctan2(-beta*s,F.R0+s)-ang,J/D
    t=ang.copy()
    for _ in range(20):
        res,sl=move(t)
        if np.max(abs(res))<1e-14:
            return t
        t-=np.clip(res/sl,-.05,.05)
    left=ang-np.pi/2;right=ang+np.pi/2
    for _ in range(55):
        mid=(left+right)/2
        res,_=move(mid);left=np.where(res<=0,mid,left);right=np.where(res>0,mid,right)
    t=(left+right)/2;res,sl=move(t)
    if np.max(abs(res))>4e-14 or np.min(sl)<=0:raise ArithmeticError('foot inversion')
    return t


def taper(v,width):
    s=min(max(v/width,0.),1.)
    return (1-s**3*(10-15*s+6*s*s),-30*s*s*(1-s)**2/width,
            -60*s*(1-s)*(1-2*s)/width**2)


def blend(x,y,v,width):
    a,b,c=taper(v,width)
    d=y-x
    out=x+a*d
    out[1]+=b*d[0];out[3]+=2*b*d[1]+c*d[0];out[4]+=b*d[2]
    return out


class Family:
    def __init__(self,world,foot,width=.01):
        self.world=W.Wing(world);self.foot=F.FramedWing(foot)
        self.width=float(width)
        if self.world.sha!=self.foot.world_parent or not 0<self.width<=self.foot.v[-1]:
            raise ValueError('incompatible annuli')
        self.identity=dict(world=self.world.sha,foot=self.foot.sha,g=self.world.g,
            width=self.width.hex(),source=W.C.sha(__file__),foot_source=W.C.sha(F.__file__))
        self.physical=A.S.identity(self.identity)

    @lru_cache(maxsize=1)
    def radial(self,h):
        return self.world.radial(h),self.foot.radial(h),D.R.B.state(h)

    def row(self,v,u,h,with_foot):
        p,c,state=self.radial(h)
        raw=value(p,v,u)
        if not with_foot:
            return raw,None
        th=solve_foot(state,v,u)
        foot=F.Foot(state,th)
        base,phi=foot.chart(np.array([float(v)]))
        if np.max(abs(phi[0][0]-u))>4e-14:raise ValueError('material coordinate mismatch')
        controls=value(c,v,th)[:,None]
        alt=foot.world(foot.material(controls+base,phi))[:,0]
        alt[...,2]*=-1;alt[0,:,2]+=state.height
        return raw,alt

    def six(self,v,u,h=0.):
        v=np.atleast_1d(v);u=np.atleast_1d(u)
        if np.any(v<0) or np.any(v>self.foot.v[-1]) or not 0<=h<=np.pi/3:
            raise ValueError('outside physical domain')
        rows=[]
        for x in v:
            raw,alt=self.row(float(x),u-h,h,x<=self.width)
            rows.append(raw if alt is None else blend(raw,alt,float(x),self.width))
        return np.stack(rows,axis=1)@A.R.rotation(h).T


def scores(z,v):
    _,V,U,AA,BB,CC=z;r,s=D.metric(v)[:2]
    a,b=V/s,U/r
    e=np.sum(a*a,axis=-1)-1;g=np.sum(b*b,axis=-1)-1;f=np.sum(a*b,axis=-1)
    val=.5*(abs(e+g)+np.hypot(e-g,2*f));j=int(np.argmax(val))
    normal=np.cross(V,U);normal/=np.linalg.norm(normal,axis=-1)[:,None]
    l,m,n=(np.sum(q*normal,axis=-1) for q in (AA,BB,CC))
    E,F,G=(np.sum(x*y,axis=-1) for x,y in ((V,V),(V,U),(U,U)))
    det=E*G-F*F;t=(G*l+E*n-2*F*m)/det
    return float(val[j]),float(np.max((abs(t)+np.sqrt(np.maximum(0.,t*t-4*(l*n-m*m)/det)))/2)),j


def observe(obj,widths,nr,nu,nt):
    mx=max(widths)
    v=np.unique(np.r_[np.array(widths),np.linspace(0,mx,nr),obj.world.v[obj.world.v<mx]])
    u=2*np.pi*(np.arange(nu)+.393)/nu
    peak=np.zeros(len(widths));K=peak.copy();sites=[None]*len(widths);seam=0.;worst_difference=0.
    for h in np.linspace(0,np.pi/3,nt):
        phase=float(h);state=obj.radial(phase)[2]
        for x in v:
            raw,alt=obj.row(float(x),u,phase,True)
            worst_difference=max(worst_difference,float(np.max(abs(raw[0]-alt[0]))))
            if x==0:
                q=np.stack(state.six([1.],u,0.,True,False))[:,0]
                rv=-.75*np.sqrt(2.)
                q[[1,4]]*=rv;q[3]*=rv*rv
                seam=max(seam,float(np.max(abs(q-alt))))
            for j,w in enumerate(widths):
                cur=raw if x>w else blend(raw,alt,float(x),float(w))
                err,k,idx=scores(cur,float(x));K[j]=max(K[j],k)
                if err>peak[j]:peak[j]=err;sites[j]=[float(x),float(u[idx]),phase]
    for j,w in enumerate(widths):
        ident=dict(obj.identity,width=float(w).hex())
        print(json.dumps(dict(stage='C2-rim-transition',physical=A.S.identity(ident),identity=ident,
            domain=[0,mx],width=float(w),sampled=float(peak[j]),K=float(K[j]),where=sites[j],grid=[len(v),nu,nt],
            rim_six=seam,world_minus_framed_C0=worst_difference)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('world',type=Path);p.add_argument('foot',type=Path)
    p.add_argument('--widths',type=float,nargs='+',default=[.0025,.005,.01,.02])
    p.add_argument('--grid',type=int,nargs=3,default=[27,241,11]);o=p.parse_args()
    observe(Family(o.world,o.foot),o.widths,*o.grid)
