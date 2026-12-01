"""Complete R447 material surface with two finite Cauchy wings and a common inner return.

The wing is reflected about the upper rim plane, and reflected again about zero
on the lower half.  A single quintic Hermite in true signed meridian arclength
joins the departures from the original revolution.  A time-dependent rigid
axial translation of each whole incoming sheet matches its rim centroid at the
cut.  On the exterior each translation and mirror tapers to zero in two jets.
"""
import argparse
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly


def load(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    module=importlib.util.module_from_spec(sp);sp.loader.exec_module(module);return module


M=load('3f95_strong_waist_rim_clamped_finite_wing')
A,D,R,C,S=M.A,M.D,M.W.R,M.W.C,M.A.S
reg=A.A
sg=np.array([1.,1.,-1.])


class Local:
    def __init__(self,wing,h):
        self.w=wing;self.phase=1-6*h/np.pi

    @lru_cache(maxsize=4)
    def interval(self,i):
        rows=np.polynomial.chebyshev.chebval(self.phase,np.array(self.w.c[:,i:i+2]))
        return BPoly.from_derivatives(self.w.v[i:i+2],rows)

    def __call__(self,v,der):
        i=min(max(0,int(v*self.w.divisor)),self.w.last-1)
        return self.interval(i)(v,der)


class Wing(M.Family):
    @lru_cache(maxsize=1)
    def radial(self,h):
        return Local(self.world,h),Local(self.foot,h),D.R.B.state(h)


class Family:
    def __init__(self,world,foot,exterior=None,cut=.82,offset=1.):
        self.wing=Wing(world,foot,.0025)
        self.old=R.Parent(exterior)
        self.original,self.m,self.rb=self.old.original,self.old.m,self.old.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        self.cut=float(cut);self.offset=float(offset);self.H=self.old.e.collar.height
        if self.original.metric_id!=self.wing.world.g or not self.wing.width<self.cut<=self.wing.world.v[-1]:
            raise ValueError('incompatible target or radial cut')
        self.sa=reg.arclength(self.cut)-reg.arclength(1.)
        self.identity=dict(wing=self.wing.identity,physical_wing=self.wing.physical,exterior=self.old.identity,
            g=self.original.metric_id,source=C.sha(__file__),cut=self.cut.hex(),offset=self.offset.hex(),
            arclength='integral |d_meridian|',frame='top reflected at H; lower reflected at zero')
        self.physical=S.identity(self.identity)

    def coord(self,j,x):
        v=x if j==2 else 1-x
        q=np.array([D.metric(w)[1:3] for w in v])
        s=np.array([reg.arclength(float(w))-reg.arclength(1.) for w in v])
        return (s,q[:,0],q[:,1]) if j==2 else (-s,q[:,0],-q[:,1])

    def revolution(self,v,u):
        r,z,_,_,rp,zp,_,_,rpp,zpp,*_=self.original.old._data(2,v)
        return A.revolution(u,r,z,rp,zp,rpp,zpp)

    @lru_cache(maxsize=1)
    def edge(self,h):
        # All three radial traces are finite Fourier coefficients of the same position.
        poly=self.wing.radial(h)[0]; freq=np.arange(self.wing.world.modes+1)
        a=np.stack([poly(self.cut,d) for d in range(3)])*sg
        a[0,0,2]+=2*self.H
        data=self.original.old._data(2,np.array([self.cut]))
        dz=self.offset*(data[1][0]-a[0,0,2].real)
        a[0,0,2]+=dz
        # Recover body-coordinate Fourier coefficients of the exact revolution:
        # r*e_r has only harmonic 1 and its z component only harmonic 0.
        for k,(ir,iz) in enumerate(((0,1),(4,5),(8,9))):
            a[k,0,2]-=data[iz][0]
            a[k,1,0]-=.5*data[ir][0]
            a[k,1,1]+=.5j*data[ir][0]
        q,qp=D.metric(self.cut)[1:3]
        a[1]/=q
        a[2]=(a[2]-qp*a[1])/q**2
        b=a*sg;b[1]*=-1
        return BPoly.from_derivatives([self.sa,-self.sa],[a,b]),float(dz),freq

    def six(self,j,x,u,h=0.):
        x,u=np.atleast_1d(x),np.atleast_1d(u);h=float(h)
        if j not in range(6) or np.any(x<0) or np.any(x>1):raise ValueError('chart or coordinate range')
        central,dz,k=self.edge(h)
        if j not in (2,3):
            z=reg.reflection(self,j,x,self.old.six(j,x,u,h),.52)
            sign=1 if j<3 else -1
            if j in (1,4): w=np.stack([np.ones_like(x),np.zeros_like(x),np.zeros_like(x)])
            else:
                w=reg.smoothstep(1-x if j==0 else x,1.)
                if j==0:w[1]*=-1
            for i,d in ((0,0),(1,1),(3,2)):z[i,:,:,2]+=(sign*dz*w[d])[:,None]
            return z
        v=x if j==2 else 1-x
        inside=v<=self.cut
        z=np.empty((6,len(x),len(u),3))
        if np.any(inside):
            raw=self.wing.six(v[inside],u,h)*sg
            raw[0,:,:,2]+=2*self.H+dz
            if j==3:raw*=sg;raw[[1,4]]*=-1
            z[:,inside]=raw
        if np.any(~inside):
            vr=v[~inside]
            baseline=self.revolution(vr,u)
            if j==3:baseline*=sg;baseline[[1,4]]*=-1
            s,ds,dss=self.coord(j,x[~inside])
            scale=np.full(len(k),2.);scale[0]=1.
            wave=np.exp(1j*np.outer(u-h,k))*scale
            rot=R.rotation(h)
            coeff=[central(s,i) for i in range(3)]
            correction=np.stack([((wave*(1j*k)**b)@coeff[i]).real@rot.T for i,b in D.pairs])
            z[:,~inside]=baseline+S.apply_radial(correction,ds,dss)
        return z


def run(o):
    f=Family(o.world,o.foot,o.exterior,o.cut,o.offset)
    print(json.dumps(dict(stage='finite-complete-return',physical=f.physical,identity=f.identity,seams=C.H.H.checks(f))),flush=True)
    C.complete(f,*o.grid)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('world',type=Path);p.add_argument('foot',type=Path)
    p.add_argument('--cut',type=float,default=.82);p.add_argument('--offset',type=float,default=1.)
    p.add_argument('--exterior',type=Path);p.add_argument('--grid',nargs=3,type=int,default=(41,83,9))
    run(p.parse_args())
