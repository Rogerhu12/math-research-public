"""Evaluate the registered complete height and ray field on paired outer-wall material coordinates.

Only the meridional collar outside its cap is accepted. Each derivative comes
from the same finite Cartesian coefficients as the complete tensor-grid API.
"""
import argparse
import copy
import importlib.util
import json
from pathlib import Path
import numpy as np
p=importlib.util.spec_from_file_location('projective',Path(__file__).with_name('3f95_strong_waist_rich_projective_graph_family.py'))
R=importlib.util.module_from_spec(p);p.loader.exec_module(R)
A=R.P.G.P.R.A
B=R.P.G.P.R.F

class Native:
    def __init__(self,f):self.f=f
    def six(self,j,x,u,h=0.):
        if j not in (0,1,4,5):raise ValueError('paired evaluator is for the outer annulus')
        x=np.asarray(x);u=np.asarray(u)
        if x.ndim!=1 or x.shape!=u.shape:raise ValueError('expected paired one-dimensional material coordinates')
        ff=self.f
        o=ff.original
        r,z,b,c,rv,zv,bv,cv,rr,zz,bb,cc=o._data(j,x)
        if r.min()<=max(ff.base.cap,1.02):raise ValueError('paired position crossed the native cap')
        co=np.cos(3*(u-h));si=np.sin(3*(u-h));ec=np.cos(u);es=np.sin(u);ep=o.m.eps
        def xyz(R,T,Z):return np.stack((R*ec-T*es,R*es+T*ec,Z),-1)
        y=np.stack((xyz(r-3*ep*b*co,ep*b*si,z+ep*c*co),
            xyz(rv-3*ep*bv*co,ep*bv*si,zv+ep*cv*co),
            xyz(8*ep*b*si,r,-3*ep*c*si),
            xyz(rr-3*ep*bb*co,ep*bb*si,zz+ep*cc*co),
            xyz(8*ep*bv*si,rv,-3*ep*cv*si),
            xyz(24*ep*b*co-r,8*ep*b*si,-9*ep*c*co)))
        speed=np.hypot(rv,zv);accel=(rv*rr+zv*zz)/speed
        co,si=np.cos(h),np.sin(h);rot=np.array([[co,si,0.],[-si,co,0.],[0.,0.,1.]])
        az=u-h
        for remap,s,C in ((False,o.field[0],o.field[1]),(True,ff.s,ff.c)):
            q=A.qpos(s,j,x);period=s.L
            if remap:
                delta=ff.base.cap-1.02
                q=(q-delta/period)/(1-2*delta/period);period-=2*delta
            active=(q>0)&(q<1);q=np.clip(q,0,1);v=speed/period
            rad=[s.bs(q),s.bs(q,1)*v[:,None],s.bs(q,2)*v[:,None]**2+s.bs(q,1)*(accel/period)[:,None]]
            ang=[A.W.A.J.fs(az,s.ks,k) for k in range(3)]
            for k,(dr,du) in enumerate(A.W.JET):
                # A chunk restricts intermediate memory without modifying the tensor product.
                y[k]+=active[:,None]*(np.einsum('nr,rmd,nm->nd',rad[dr],C,ang[du],optimize=True)@rot)
        active=r<ff.base.outside
        if active.any():
            side=1 if j<3 else 4;span=ff.base.outside-ff.base.cap
            key=np.ascontiguousarray(az[active],dtype='<f8').tobytes()
            tab=ff.base.traces(side,float(ff.base.cap),key)
            t=(r[active]-ff.base.cap)/span
            weights=[B.R.hermite(t,span,k) for k in range(3)]
            inc=[np.einsum('ln,lnc->nc',weights[a],tab[:,k]) for a,k in B.R.ORDERS]
            v=rv[active,None];a=rr[active,None]
            pos,V,U,aa,ab,uu=inc
            for idx,val in enumerate((pos,v*V,U,v**2*aa+a*V,v*ab,uu)):y[idx,active]+=val@rot
        return y

class Paired:
    def __init__(self,f):
        self.base=f
        self.ray=copy.copy(f)
        self.ray.previous=copy.copy(f.previous)
        self.ray.previous.previous=Native(f.previous.previous)
    def six(self,j,x,u,h,chunk=192):
        x=np.asarray(x);u=np.asarray(u)
        if x.shape!=u.shape:raise ValueError('incompatible paired evaluations')
        shape=x.shape;x=x.ravel();u=u.ravel()
        blocks=[self.ray.six(j,x[i:i+chunk],u[i:i+chunk],h) for i in range(0,len(x),chunk)]
        return np.concatenate(blocks,axis=1).reshape((6,)+shape+(3,))

def fixture(f):
    paired=Paired(f);err=np.zeros(6);fd=np.zeros(5)
    for j in (0,1,4,5):
        for h in (0.,.278,np.pi/3):
            x=np.linspace(.032,.32,11);x=1-x if j in (0,4) else x
            a=(np.arange(11)*.726+.032)%(2*np.pi)
            grid=f.six(j,x,a,h)[:,np.arange(len(x)),np.arange(len(x))]
            actual=paired.six(j,x,a,h,3)
            err=np.maximum(err,np.max(abs(grid-actual),axis=(1,2)))
            k=1.5e-6
            dx=(paired.six(j,x+k,a,h)-paired.six(j,x-k,a,h))/(2*k)
            da=(paired.six(j,x,a+k,h)-paired.six(j,x,a-k,h))/(2*k)
            dif=[dx[0]-actual[1],da[0]-actual[2],dx[1]-actual[3],dx[2]-actual[4],da[2]-actual[5]]
            fd=np.maximum(fd,np.max(abs(np.array(dif)),axis=(1,2)))
    if np.max(err)>1e-10 or np.max(fd)>3e-6:raise ArithmeticError(('paired six jets differ',err,fd))
    return dict(paired_error=err.tolist(),finite_difference=fd.tolist(),parent=f.physical)

if __name__=='__main__':
    par=argparse.ArgumentParser()
    for key in ('position','reference','overlay','height','ray'):par.add_argument(key,type=Path)
    o=par.parse_args()
    print(json.dumps(fixture(R.load_family(o.position,o.reference,o.overlay,o.height,o.ray))),flush=True)
