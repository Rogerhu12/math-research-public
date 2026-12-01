"""A unit-speed bent material rim, with exact preservation of the four marked flat disks."""
import argparse
import importlib.util
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial as Poly

spec=importlib.util.spec_from_file_location('cylinder',Path(__file__).with_name('3f95_strong_waist_rich_projective_cylindrical_rim.py'))
B=importlib.util.module_from_spec(spec);spec.loader.exec_module(B)
R=B.R
S=Poly([0,0,0,10,-15,6])


def clipped_step(left,right,start,width):
    if right<=start:return Poly([0.])
    if left>=start+width:return Poly([1.])
    return S(Poly([(left-start)/width,(right-left)/width]))


class Section:
    def __init__(self,k,guard,ramp):
        self.k=k
        self.centers=(-.505,1.01)
        self.guard=guard
        if not .00301<guard<.02 or not .001<ramp<.02 or not 0<k<.02:
            raise ValueError('marker windows and cylinder curvature out of range')
        windows=[(a-guard-ramp,a-guard,a+guard,a+guard+ramp) for a in self.centers]
        self.edge=np.array(sorted([-2.,0.,2.]+[v for w in windows for v in w]))
        self.angle=[];self.cx=[];self.sz=[]
        origin=np.flatnonzero(self.edge==0.)[0]
        for l,r in zip(self.edge,self.edge[1:]):
            derivative=Poly([1.])
            for a,b,c,d in windows:
                derivative-=clipped_step(l,r,a,b-a)-clipped_step(l,r,c,d-c)
            self.angle.append((k*(r-l)*derivative).integ())
        self.continuous(self.angle,origin)
        for l,r,theta in zip(self.edge,self.edge[1:],self.angle):
            # Primitive only. Its tails before rounding are bounded by |theta|^16/16!
            # and |theta|^17/17! on the physical interval. Jets use exact trig of theta.
            square=theta*theta
            sine=Poly([0.]);cosm=Poly([0.]);power=Poly([1.])
            for j in range(8):
                sine+=((-1)**j/math.factorial(2*j+1))*theta*power
                if j:cosm+=((-1)**j/math.factorial(2*j))*power
                power*=square
            self.cx.append(((r-l)*cosm).integ())
            self.sz.append(((r-l)*sine).integ())
        self.continuous(self.cx,origin);self.continuous(self.sz,origin)

    @staticmethod
    def continuous(pieces,origin):
        offset=0.
        for i in range(origin,len(pieces)):
            pieces[i]=pieces[i]+offset
            offset=pieces[i](1.)
        offset=0.
        for i in range(origin-1,-1,-1):
            pieces[i]=pieces[i]+(offset-pieces[i](1.))
            offset=pieces[i](0.)

    def values(self,x):
        # x outside this interval has vanishing radial gate together with its derivatives.
        clipped=np.clip(x,self.edge[0],self.edge[-1])
        select=np.clip(np.searchsorted(self.edge,clipped,side='right')-1,0,len(self.angle)-1)
        vals=np.zeros((5,)+x.shape)
        for i,(l,r,th,c,z) in enumerate(zip(self.edge,self.edge[1:],self.angle,self.cx,self.sz)):
            mask=select==i
            if not np.any(mask):continue
            q=(clipped[mask]-l)/(r-l)
            for j,arr in enumerate((th(q),th.deriv(1)(q)/(r-l),th.deriv(2)(q)/(r-l)**2,c(q),z(q))):
                vals[j][mask]=arr
        return vals


class Family(B.Family):
    def __init__(self,parent,k,radial,vertical,guard,ramp):
        super().__init__(parent,k,radial,vertical)
        self.section=Section(k,guard,ramp)
    def warp(self,p):
        x,y,z=[B.Jet(p[...,i]) for i in range(3)]
        gate=1-(x*x+y*y).sqrt().step(*self.radial)
        th,tp,tpp,dx0,dz0=self.section.values(x.q[0])
        st=np.sin(th);ct=np.cos(th);cm=-2*np.sin(th/2)**2
        tx=x.compose(th,tp,tpp)
        dx=x.compose(dx0,cm,-st*tp)
        dz=x.compose(dz0,st,ct*tp)
        dest=p.copy()
        for side in (1,-1):
            zz=side*z
            g=gate*zz.step(*self.vertical[:2])*(1-zz.step(*self.vertical[2:]))
            d=z-side*self.m.h
            dest[...,0]+=(g*(dx-side*d*tx.sin())).q
            dest[...,2]+=(g*(side*dz+d*tx.cosm1())).q
        return dest


def load_family(position,reference,overlay,height,ray,bend):
    base=R.load_family(position,reference,overlay,height,ray)
    with np.load(bend,allow_pickle=False) as z:
        if str(z['parent'])!=base.physical or str(z['target'])!=base.original.metric_id or str(z['source'])!=R.C.F.sha(__file__):
            raise ValueError('different parent, target or positional evaluator')
        f=Family(base,float(z['curvature']),z['radial'],z['vertical'],float(z['guard']),float(z['ramp']))
    f.identity=dict(parent=base.physical,target=base.original.metric_id,source=R.C.F.sha(__file__),archive=R.C.F.sha(bend))
    f.physical=hashlib.sha256(json.dumps(f.identity,sort_keys=True).encode()).hexdigest()
    return f


def structural_test(f):
    u=np.arange(256)*2*np.pi/256
    xx=1.02*np.cos(u)
    slope=f.section.values(xx)[1]
    ku=-slope*np.sin(u)**2
    tests=[]
    for j,x in ((1,(f.m.rf-f.m.ri)/f.m.flat),(4,(f.m.ri-1)/f.m.flat)):
        for h in (0.,np.pi/6,np.pi/3):
            p=f.six(j,np.array([x]),u,h)[:,0]
            n=np.cross(p[1],p[2]);n/=np.linalg.norm(n,axis=1)[:,None]
            g=f.original.geometry(j,np.array([x]),u)[0][0]
            v=p[1:3].transpose(1,0,2)
            err=float(np.max(abs(v@v.transpose(0,2,1)-g)))
            normal=float(np.max(abs(np.sum(n*p[5],axis=-1)/g[:,1,1]-ku)))
            if err>3e-10 or normal>3e-7:raise ArithmeticError((j,h,err,normal))
            tests.append([j,h,err,normal])
    return tests


def fixture():
    s=Section(.004,.0033,.006)
    xx=np.linspace(-1.34,1.34,1961)
    th,tp,tpp,c,z=s.values(xx)
    if np.min(tp)<-1e-13 or np.max(tp)>.0040000000001:raise ArithmeticError('signed curvature profile')
    delta=3e-7
    plus=s.values(xx+delta);minus=s.values(xx-delta)
    fd=float(max(np.max(abs((plus[3]-minus[3])/(2*delta)+2*np.sin(th/2)**2)),
                 np.max(abs((plus[4]-minus[4])/(2*delta)-np.sin(th)))))
    marker=0.
    for x0 in s.centers:
        x=x0+np.linspace(-.003,.003,31);ang=s.values(x)
        if np.any(ang[1]) or np.any(ang[2]):raise ArithmeticError('mark not rigid')
        U=np.stack((np.cos(ang[0]),np.zeros_like(x),np.sin(ang[0])),axis=-1)
        normal=np.stack((-np.sin(ang[0]),np.zeros_like(x),np.cos(ang[0])),axis=-1)
        fx=.43*np.sin(120*x);fy=.32*np.cos(91*x)
        a=U+fx[:,None]*normal;b=np.array([0.,1.,0.])+fy[:,None]*normal
        marker=max(marker,np.max(abs(np.sum(a*a,axis=-1)-1-fx*fx)),np.max(abs(np.sum(a*b,axis=-1)-fx*fy)),np.max(abs(np.sum(b*b,axis=-1)-1-fy*fy)))
    if fd>3e-10 or marker>2e-15:raise ArithmeticError((fd,marker))
    print(json.dumps(dict(field_primitive_derivative_error=fd,marked_mixed_gram=float(marker),curvature=[float(tp.min()),float(tp.max())])),flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('files',nargs='*',type=Path)
    p.add_argument('--fixture',action='store_true');p.add_argument('--observe',nargs=3,type=int,default=[135,131,7]);o=p.parse_args()
    if o.fixture:fixture();return
    if len(o.files)!=6:p.error('POSITION REFERENCE OVERLAY HEIGHT RAY BEND')
    *fields,out=o.files;base=R.load_family(*fields)
    np.savez(out,parent=base.physical,target=base.original.metric_id,source=R.C.F.sha(__file__),
             curvature=.004,radial=[1.095,1.34],vertical=[.68,1.08,1.43,1.84],guard=.0033,ramp=.006)
    f=load_family(*fields,out)
    proof=B.ambient_bounds(f);proof.pop('marker_gram_upper');proof['display'].pop('marker');proof['whole_flat_and_mark_error']=0
    print(json.dumps(dict(identity=f.identity,physical=f.physical,rims=structural_test(f),ambient=proof)),flush=True)
    print(json.dumps(dict(independent=R.C.observe(f,*o.observe))),flush=True)


if __name__=='__main__':main()
