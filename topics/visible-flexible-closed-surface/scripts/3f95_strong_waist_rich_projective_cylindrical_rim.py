"""Move the actual planar Cauchy rim into a cylinder while preserving its complete planar first form."""
import argparse
import hashlib
import math
from fractions import Fraction as Q
import importlib.util
import json
from pathlib import Path

import numpy as np

sp=importlib.util.spec_from_file_location('projective',Path(__file__).with_name('3f95_strong_waist_rich_projective_graph_family.py'))
R=importlib.util.module_from_spec(sp);sp.loader.exec_module(R)


class Jet:
    def __init__(self,q):
        self.q=np.asarray(q)
    def __add__(self,v):
        if isinstance(v,Jet):return Jet(self.q+v.q)
        q=self.q.copy();q[0]+=v;return Jet(q)
    __radd__=__add__
    def __neg__(self):return Jet(-self.q)
    def __sub__(self,v):return self+(-v)
    def __rsub__(self,v):return -self+v
    def __mul__(self,v):
        if not isinstance(v,Jet):return Jet(self.q*v)
        a,r,t,rr,rt,tt=self.q; b,s,u,ss,su,uu=v.q
        return Jet(np.stack((a*b,r*b+a*s,t*b+a*u,rr*b+2*r*s+a*ss,rt*b+r*u+t*s+a*su,tt*b+2*t*u+a*uu)))
    __rmul__=__mul__
    def compose(self,v,d,dd):
        _,r,u,rr,ru,uu=self.q
        return Jet(np.stack((v,d*r,d*u,d*rr+dd*r*r,d*ru+dd*r*u,d*uu+dd*u*u)))
    def sqrt(self):
        x=self.q[0];s=np.sqrt(x)
        return self.compose(s,.5/s,-.25/(s*x))
    def sin(self):
        s=np.sin(self.q[0]);c=np.cos(self.q[0])
        return self.compose(s,c,-s)
    def cosm1(self):
        x=self.q[0]
        return self.compose(-2*np.sin(.5*x)**2,-np.sin(x),-np.cos(x))
    def sinm(self):
        x=self.q[0]
        return self.compose(np.sin(x)-x,-2*np.sin(.5*x)**2,-np.sin(x))
    def step(self,lo,hi):
        t=np.clip((self.q[0]-lo)/(hi-lo),0.,1.)
        s=t**3*(10-15*t+6*t*t)
        return self.compose(s,30*t*t*(1-t)**2/(hi-lo),60*t*(1-t)*(1-2*t)/(hi-lo)**2)


class Family:
    def __init__(self,parent,k,radial,vertical):
        self.previous=parent;self.original=parent.original;self.m=parent.m;self.native=self.original
        self.k=k;self.radial=tuple(radial);self.vertical=tuple(vertical)
        if not 0<k<.02 or not 1.02<self.radial[0]<self.radial[1]<=1.34 or not 0<self.vertical[0]<self.vertical[1]<self.m.h<self.vertical[2]<self.vertical[3]:
            raise ValueError('invalid bent-rim support')
    def warp(self,p):
        x,y,z=[Jet(p[...,i]) for i in range(3)]
        rho=(x*x+y*y).sqrt()
        gate=1-rho.step(*self.radial)
        dest=p.copy()
        for sign in (1,-1):
            k=sign*self.k
            zz=sign*z
            active=gate*zz.step(*self.vertical[:2])*(1-zz.step(*self.vertical[2:]))
            d=z-sign*self.m.h
            a=k*x
            dx=a.sinm()*(1/k)-d*a.sin()
            dz=(d-1/k)*a.cosm1()
            dest[...,0]+=(active*dx).q
            dest[...,2]+=(active*dz).q
        return dest
    def six(self,j,x,u,h=0.):
        return self.warp(self.previous.six(j,x,u,h))
    def jets(self,j,x,u,h=0.):return np.moveaxis(self.six(j,x,u,h),0,-2)


def load_family(position,reference,overlay,height,ray,bend):
    parent=R.load_family(position,reference,overlay,height,ray)
    with np.load(bend,allow_pickle=False) as a:
        if str(a['parent'])!=parent.physical or str(a['target'])!=parent.original.metric_id or str(a['source'])!=R.C.F.sha(Path(__file__)):
            raise ValueError('cylindrical boundary must match its actual parent and reference')
        f=Family(parent,float(a['curvature']),a['radial'],a['vertical'])
    f.identity=dict(parent=parent.physical,target=parent.original.metric_id,source=R.C.F.sha(Path(__file__)),archive=R.C.F.sha(bend))
    f.physical=hashlib.sha256(json.dumps(f.identity,sort_keys=True).encode()).hexdigest()
    return f



def ambient_bounds(f):
    # The model constants are rational. Float archive entries denote their exact dyadics.
    sp=importlib.util.spec_from_file_location('waist_proof',Path(__file__).with_name('3f95_strong_waist_rich_revolution_gram.py'))
    proof=importlib.util.module_from_spec(sp);sp.loader.exec_module(proof)
    H=Q(proof.S.c)*Q(proof.S.fz)
    k=Q(f.k);rl,rr=map(Q,map(float,f.radial));zl,zc,zd,zr=map(Q,map(float,f.vertical))
    if not 0<zl<zc<H<zd<zr or not 0<rl<rr:raise ValueError('invalid exact gate')
    def root(q):
        den=10**25
        return Q(math.isqrt(q.numerator*den**2//q.denominator)+1,den)
    d=max(H-zl,zr-H)
    sx=k*k*rr**3/6+d*k*rr
    sz=(1/k+d)*k*k*rr**2/2
    move=root(sx*sx+sz*sz)
    D0=root((k*k*rr**2/2+k*d)**2+((1+k*d)*k*rr)**2+(k*rr)**2+(k*k*rr**2/2)**2)
    grad=root((Q(15,8)/(rr-rl))**2+(Q(15,8)/min(zc-zl,zr-zd))**2)
    lip=D0+move*grad
    if lip>=1:raise ArithmeticError('uniform ambient invertibility failed')
    mark=Q(1,10**7)*Q(6**6,7**7)
    offset=(2*k+k*k*mark)*mark
    return dict(H=str(H),ambient_shift_upper=str(move),ambient_derivative_upper=str(lip),
        marker_gram_upper=str(offset),display=dict(shift=float(move),derivative=float(lip),marker=float(offset)))

def witness(f):
    u=np.arange(64)*2*np.pi/64
    # Both true material circles have the same native positive-r direction.
    out=[]
    for chart,sgn,x in [(1,1.,(f.m.rf-f.m.ri)/f.m.flat),(4,-1.,(f.m.ri-1)/f.m.flat)]:
        for h in (0.,np.pi/6,np.pi/3):
            p=f.six(chart,np.array([x]),u,h)[:,0]
            n=np.cross(p[1],p[2]);n/=np.linalg.norm(n,axis=1)[:,None]
            g=f.original.geometry(chart,np.array([x]),u)[0][0]
            tang=p[1:3].transpose(1,0,2)
            err=float(np.max(abs(tang@tang.transpose(0,2,1)-g)))
            ku=np.sum(n*p[5],axis=1)/g[:,1,1]
            # Upper native x points radially inward and lower points outward.
            theory=-f.k*np.sin(u)**2
            diff=float(np.max(abs(ku-theory)))
            if err>3e-10 or diff>3e-7:raise ArithmeticError(('literal rim frame or target mismatch',chart,h,err,diff))
            out.append(dict(chart=chart,phase=h,gram_error=err,ku_error=diff,range=[float(ku.min()),float(ku.max())]))
    return out


def main():
    p=argparse.ArgumentParser()
    for n in ('position','reference','overlay','height','ray','archive'):p.add_argument(n,type=Path)
    p.add_argument('--curvature',type=float,default=.004)
    p.add_argument('--radial',nargs=2,type=float,default=[1.095,1.34])
    p.add_argument('--vertical',nargs=4,type=float,default=[.68,1.08,1.43,1.84])
    p.add_argument('--observe',nargs=3,type=int,default=[135,131,7])
    o=p.parse_args()
    base=R.load_family(o.position,o.reference,o.overlay,o.height,o.ray)
    f=Family(base,o.curvature,o.radial,o.vertical)
    np.savez(o.archive,parent=base.physical,target=base.original.metric_id,source=R.C.F.sha(Path(__file__)),
        curvature=o.curvature,radial=o.radial,vertical=o.vertical)
    f=load_family(o.position,o.reference,o.overlay,o.height,o.ray,o.archive)
    print(json.dumps(dict(physical=f.physical,identity=f.identity,curved_material_rims=witness(f),ambient=ambient_bounds(f))),flush=True)
    print(json.dumps(dict(independent=R.C.observe(f,*o.observe))),flush=True)


if __name__=='__main__':
    main()
