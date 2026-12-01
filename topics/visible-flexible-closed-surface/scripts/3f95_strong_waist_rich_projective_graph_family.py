"""Complete R436 ambient height followed by a compact projective-radius correction.

This position rule uses only the world point and is common to all chart seams.
On the outer band write X=(er,s)/f with s=z/rho, f=1/rho. The convexity matrix
in these coordinates is [[f_ss,f_st],[f_st,f_tt+f-s*f_s]]. A radial change of f
therefore controls the weak meridional curvature at the far elliptic boundary.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial
spec=importlib.util.spec_from_file_location('polar_height',Path(__file__).with_name('3f95_strong_waist_rich_polar_graph_family.py'))
P=importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)
C=P.C
dot=C.F.dot
bump=Polynomial([1.,0.,-1.])**5

def coefficients(center,width,amplitude,gate):
    values=np.asarray([center,width,amplitude,*gate],dtype='<f8')
    if not np.all(np.isfinite(values)) or not (0<width<center and 0<gate[0]<gate[1]):
        raise ValueError('invalid compact projective band')
    return values

class Family:
    def __init__(self,base,values):
        self.previous=base
        self.original=base.original
        self.native=self.original
        self.m=base.m
        self.c=values
    def six(self,j,x,u,h=0.):
        y=self.previous.six(j,x,u,h)
        p,v,w,a,b,d=y
        rho=np.linalg.norm(p[...,:2],axis=-1)
        s=p[...,2]/rho
        center,width,amp,left,right=self.c
        t=(abs(s)-center)/width
        active=(abs(t)<1)&(rho>left)
        if not active.any():return y
        t=np.clip(t,-1,1)
        sign=np.sign(s)
        val=-amp*bump(t)*active
        ds=-amp*bump.deriv(1)(t)*sign*active/width
        dss=-amp*bump.deriv(2)(t)*active/width**2
        z=np.clip((rho-left)/(right-left),0,1)
        mask=(rho>left)&(rho<right)
        H=C.STEP(z)
        Hr=C.STEP.deriv(1)(z)*mask/(right-left)
        Hrr=C.STEP.deriv(2)(z)*mask/(right-left)**2
        R=rho*H
        Rr=H+rho*Hr
        Rrr=2*Hr+rho*Hrr
        er=p[...,:2]/rho[...,None]
        et=np.stack((-er[...,1],er[...,0]),-1)
        def first(q):
            qr=dot(q[...,:2],er)
            qs=(q[...,2]-s*qr)/rho
            qe=dot(q[...,:2],et)
            return qr,qs,qe,Rr*qr*val+R*ds*qs
        vj,wj=first(v),first(w)
        rate=1./(1+R*val)
        if np.min(rate)<=0:raise ArithmeticError('radial projection crossed its origin')
        vr=-rate**2*vj[3];wr=-rate**2*wj[3]
        def second(q,l,k):
            r2=dot(q[...,:2],er)+l[2]*k[2]/rho
            s2=(q[...,2]-s*r2-l[0]*k[1]-k[0]*l[1])/rho
            l2=(Rrr*l[0]*k[0]+Rr*r2)*val+Rr*ds*(l[0]*k[1]+l[1]*k[0])+R*(dss*l[1]*k[1]+ds*s2)
            return 2*rate**3*l[3]*k[3]-rate**2*l2
        S=rate[...,None];V=vr[...,None];W=wr[...,None]
        return np.stack((S*p,S*v+V*p,S*w+W*p,
            S*a+2*V*v+second(a,vj,vj)[...,None]*p,
            S*b+V*w+W*v+second(b,vj,wj)[...,None]*p,
            S*d+2*W*w+second(d,wj,wj)[...,None]*p))
    def jets(self,j,x,u,h=0.):return np.moveaxis(self.six(j,x,u,h),0,-2)

def load_family(position,reference,overlay,polar_archive,ray_archive):
    base=P.load_family(position,reference,overlay,polar_archive)
    raw=C.F.sha(Path(ray_archive))
    with np.load(ray_archive,allow_pickle=False) as data:
        vals=data['coefficients']
        if vals.shape!=(5,) or vals.dtype!=np.dtype('<f8'):raise ValueError('invalid radius coefficients')
        if str(data['parent'])!=base.physical or str(data['target'])!=base.original.metric_id:raise ValueError('different height or fixed metric')
        source=C.F.sha(Path(__file__))
        if str(data['source'])!=source:raise ValueError('changed geometric source')
        f=Family(base,coefficients(*vals[:3],vals[3:]))
    f.identity=dict(parent=base.physical,target=base.original.metric_id,source=source,archive=raw,
        coefficients=hashlib.sha256(vals.tobytes()).hexdigest(),parameters=[v.hex() for v in vals])
    f.physical=hashlib.sha256(json.dumps(f.identity,sort_keys=True).encode()).hexdigest()
    return f

def main():
    parser=argparse.ArgumentParser()
    for key in ('position','reference','overlay','polar_archive','ray_archive'):parser.add_argument(key,type=Path)
    parser.add_argument('--center',type=float,default=.264)
    parser.add_argument('--width',type=float,default=.04)
    parser.add_argument('--amplitude',type=float,default=.000016)
    parser.add_argument('--gate',nargs=2,type=float,default=[1.35,1.47])
    opt=parser.parse_args()
    base=P.load_family(opt.position,opt.reference,opt.overlay,opt.polar_archive)
    vals=coefficients(opt.center,opt.width,opt.amplitude,opt.gate)
    np.savez(opt.ray_archive,parent=base.physical,target=base.original.metric_id,
        source=C.F.sha(Path(__file__)),coefficients=vals)
    f=load_family(opt.position,opt.reference,opt.overlay,opt.polar_archive,opt.ray_archive)
    print(json.dumps(dict(identity=f.identity,physical=f.physical)),flush=True)

if __name__=='__main__':main()
