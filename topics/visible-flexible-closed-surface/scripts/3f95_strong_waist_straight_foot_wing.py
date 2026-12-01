"""An exact-rim moving-frame annulus whose angular coordinate becomes material longitude."""
from importlib import import_module
from pathlib import Path
from math import pi
import argparse
import json
import tempfile
import numpy as np
from scipy.fft import dct

F=import_module('3f95_strong_waist_exact_foot_wing')
W,A,D=F.W,F.A,F.D
R0=F.R0


def radius(v,r):
    # The analytic ruling radius agrees through order two with r(v) at v=0.
    # At and beyond 3/50 it is identically R0, so the ruling foot equals u.
    L=.06
    t=np.minimum(v/L,1.)[:,None]
    gate=(1-t**3*(10-15*t+6*t*t),-30*t*t*(1-t)**2/L,0.,
          -60*t*(1-t)*(1-2*t)/L**2,0.,0.)
    return F.add(F.const(R0),F.product(F.add(r,F.const(-R0)),gate))


class Foot(F.Foot):
    def chart(self,v):
        r,z=F.shape(v);rho=radius(v,r)
        d=F.add(F.product(rho,rho),F.const(-R0**2))
        root=F.square_root(F.add(F.const(R0*R0),F.product(F.add(F.const(1.),F.product(self.beta,self.beta)),d)))
        s=F.product(d,F.reciprocal(F.add(F.const(R0),root)))
        xx=F.add(F.const(R0),s);yy=F.times(F.product(s,self.beta),-1)
        zz=F.add(xx,F.times(yy,1j));zv,zt=zz[1]/zz[0],zz[2]/zz[0]
        phi=(self.theta[None,:]+np.angle(zz[0]),zv.imag,1+zt.imag,
             (zz[3]/zz[0]-zv*zv).imag,(zz[4]/zz[0]-zv*zt).imag,(zz[5]/zz[0]-zt*zt).imag)
        if np.min(phi[2])<=0:raise ArithmeticError('nonpositive ruling Jacobian')
        rr=F.product(r,F.reciprocal(rho))
        ae=F.add(F.product(rr,xx),F.const(-R0))
        at=F.product(rr,yy)
        return np.stack([np.stack(np.broadcast_arrays(a,b,q),axis=-1) for a,b,q in zip(ae,at,z)]),phi


class FramedWing(W.Wing):
    def __init__(self,path):
        super().__init__(path)
        with np.load(path,allow_pickle=False) as a:
            if str(a['kind'])!='straight-after-3/50' or np.any(self.c[:,0]):
                raise ValueError('wrong frame or rim')
            self.world_parent=str(a['world_parent'])

    local_six=F.FramedWing.local_six


def build(parent,out,m,na,nt):
    wing=W.Wing(parent)
    if na<3*max(wing.modes,m) or nt<1:raise ValueError('insufficient resolution')
    theta=2*pi*np.arange(na)/na
    tmp=tempfile.TemporaryDirectory(dir=out.parent)
    shape=(nt+1,len(wing.v),3,m+1,3)
    samples=np.lib.format.open_memmap(Path(tmp.name)/'sample.npy','w+',dtype=complex,shape=shape)
    for j in range(nt+1):
        h=pi/6*(1-np.cos(pi*j/nt))
        p=wing.radial(h);state=D.R.B.state(h);foot=Foot(state,theta)
        for i in range(0,len(wing.v),4):
            ix=slice(i,i+4);v=wing.v[ix]
            base,phi=foot.chart(v)
            raw=np.stack(wing.derivatives(p,v,na))
            raw[...,2]*=-1;raw[0,...,2]+=state.height
            z=raw if v[0]>=.06 else F.interpolate_rows(raw,phi[0])
            pos=z[0]-foot.p
            v1=z[1]+z[2]*phi[1][...,None]
            v2=z[3]+2*z[4]*phi[1][...,None]+z[5]*phi[1][...,None]**2+z[2]*phi[3][...,None]
            axes=np.einsum('uij,rvui->rvuj',foot.frame,np.stack((pos,v1,v2)))
            diff=np.moveaxis(axes-base[[0,1,3]],1,0)
            if i==0:diff[0]=0.
            samples[j,ix]=np.fft.rfft(diff,axis=2)[:,:,:m+1]/na
        print(json.dumps(dict(stage='actual-straight-foot-phase',phase=float(h),index=j)),flush=True)
    cc=np.lib.format.open_memmap(Path(tmp.name)/'c.npy','w+',dtype=complex,shape=shape)
    for i in range(0,len(wing.v),5):
        ix=slice(i,i+5);v=dct(samples[:,ix],type=1,axis=0)/nt;v[[0,-1]]*=.5;cc[:,ix]=v
    np.savez_compressed(out,c=cc,radial_divisor=wing.divisor,last=wing.last,modes=m,time_degree=nt,
        kind='straight-after-3/50',source=W.C.sha(__file__),world_parent=wing.sha,g=wing.g)
    del samples,cc;tmp.cleanup()
    print(json.dumps(dict(stage='finite-straight-foot-archive',archive=W.C.sha(out),parent=wing.sha,g=wing.g)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path',type=Path);p.add_argument('--build-from',type=Path)
    p.add_argument('--modes',type=int,default=256);p.add_argument('--angles',type=int,default=1024)
    p.add_argument('--time-degree',type=int,default=12);p.add_argument('--observe',type=int,nargs=3,default=(19,1024,4))
    o=p.parse_args()
    if o.build_from:build(o.build_from,o.path,o.modes,o.angles,o.time_degree)
    F.Foot=Foot
    F.observe(FramedWing(o.path),*o.observe)
