"""Registered whole-bridge Cartesian changes with independent interior tangents at the shoulder."""
import numpy as np
from scipy.interpolate import BSpline

from r885_complete_named_scientific_operands import aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_long_shoulder_and_shallow_cap_material_for_reach_one_tenth import B


class WholeBasis:
    def __init__(self,breaks):
        self.breaks=tuple(float(v) for v in breaks)
        if self.breaks[0]!=0 or self.breaks[-1]!=B or np.min(np.diff(self.breaks))<=0:
            raise ValueError('invalid physical support interval')
        knots=np.r_[np.repeat(0.,3),self.breaks,np.repeat(B,3)]
        n=len(knots)-4
        self.table=BSpline(knots,np.eye(n)[:,3:-3],3,extrapolate=False)
        self.count=(n-6)*7+2
        self.description=['C2 cross-shoulder splines with rigid shared waist xy',self.breaks,
                          ['x','z','radial','elliptic radial','cosine vertical','sine vertical','sine tangential']]
    def jets(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        t=np.clip(y/B,0.,1.);one=np.ones_like(t);zero=np.zeros_like(t)
        gate=[1.-t**3*(10.-15.*t+6.*t*t),
              -30.*t*t*(1.-t)**2/B,-60.*t*(1.-t)*(1.-2.*t)/(B*B)]
        ds=[]
        for i in range(3):
            v=self.table(np.clip(y,0.,B),i)
            ds.append(np.where(((y>0.)&(y<B))[...,None],v,0.))
        a=p+beta;c=np.cos(a);s=np.sin(a)
        vector=lambda x,y,z:np.stack((x,y,z),axis=-1)
        ex=vector(one,zero,zero);ey=vector(zero,one,zero);ez=vector(zero,zero,one)
        er=vector(c,s,zero);et=vector(-s,c,zero);nul=np.zeros_like(er)
        def scalar_prod(f,fp,fpp,v,vp,vpp):
            return (f[...,None]*v,fp[...,None]*v+f[...,None]*vp,
                    fpp[...,None]*v+2*fp[...,None]*vp+f[...,None]*vpp)
        modes=[(ex,nul,nul),(ez,nul,nul),(er,et,-er),
               scalar_prod(np.cos(2*a),-2*np.sin(2*a),-4*np.cos(2*a),er,et,-er),
               scalar_prod(c,-s,-c,ez,nul,nul),scalar_prod(s,c,-s,ez,nul,nul),
               scalar_prod(s,c,-s,et,-er,-et)]
        def product(f,v):
            b,d,h=f;x,u,w=v
            return np.stack([b[...,None]*x,d[...,None]*x,b[...,None]*u,
                             h[...,None]*x,d[...,None]*u,b[...,None]*w],axis=-2)
        cols=[product(gate,(ex,nul,nul)),product(gate,(ey,nul,nul))]
        for i in range(ds[0].shape[-1]):
            f=[g[...,i] for g in ds]
            cols.extend(product(f,v) for v in modes)
        return rotate(np.stack(cols,axis=-3),beta)


class SpatialSurface:
    def __init__(self,parent,basis,q):
        self.parent=parent;self.book=parent.book;self.base=parent.base
        self.basis=basis;self.q=np.asarray(q,float).copy()
        if self.q.shape!=(basis.count,) or not np.isfinite(self.q).all():
            raise ValueError('invalid complete spatial control')
        self.own_waist_translation=self.q[:2]
    def original(self,*args):return self.parent.original(*args)
    def tag(self):return [self.parent.tag(),self.basis.description,self.q.tolist()]
    def added_displacement(self):
        return self.parent.added_displacement()+float(np.sum(np.abs(self.q)))
    def orbit(self,y,p,beta):
        if not np.any(self.q):return self.parent.orbit(y,p,beta)
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def compute():
            Z=self.basis.jets(y,p,beta)
            return dict(six=self.parent.orbit(y,p,beta)['six']+np.einsum('...kij,k->...ij',Z,self.q))
        return self.book.unit('whole registered Cartesian cross-shoulder motion',[
            self.tag(),aid(y),aid(p),float(beta)],compute)
