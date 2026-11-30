"""A single C2 scalar potential produces every height and its material derivatives on both complete halves."""
import numpy as np
from scipy.interpolate import BSpline

from r885_complete_named_scientific_operands import aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_complete_sphere_geometry_with_the_released_isometric_cylinder import Mesh as WaistMesh


class ScalarBasis:
    def __init__(self,breaks,modes,axis):
        self.breaks=tuple(map(float,breaks));self.axis=np.asarray(axis,float)
        if len(self.breaks)<5 or np.any(np.diff(self.breaks)<=0) or not 0<=self.breaks[0]<self.breaks[-1]<=1:
            raise ValueError('invalid radial interval knots')
        if self.axis.shape!=(3,) or abs(np.linalg.norm(self.axis)-1)>1e-12:raise ValueError('invalid Cartesian unit direction')
        self.modes=tuple(map(int,modes))
        if not self.modes or self.modes[0]!=0 or any(b<=a for a,b in zip(self.modes,self.modes[1:])):
            raise ValueError('angle basis must start at zero and increase strictly')
        knot=np.r_[np.repeat(self.breaks[0],3),self.breaks,np.repeat(self.breaks[-1],3)]
        n=len(knot)-4;self.radial=BSpline(knot,np.eye(n)[:,3:-3],3,extrapolate=False)
        self.count=(n-6)*(2*len(self.modes)-1)
        self.description=['one actual Cartesian height with two vanishing hard traces',self.breaks,self.modes,self.axis.tolist()]
    def scalars(self,y,p,beta,indices=(0,1,2,3,4,5)):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        L,R=self.breaks[0],self.breaks[-1];t=np.clip(y,L,R);a=p+float(beta)
        active=(y>L)&(y<R)
        freq=np.array(self.modes[1:],float);arg=a[...,None]*freq
        cs=np.cos(arg);sn=np.sin(arg)
        def trig(order):
            lead=np.ones(y.shape+(1,)) if order==0 else np.zeros(y.shape+(1,))
            post=((cs,sn),(-sn*freq,cs*freq),(-cs*freq**2,-sn*freq**2))[order]
            return np.concatenate((lead,*post),axis=-1)
        orders=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        rd={i:np.where(active[...,None],self.radial(t,i),0.) for i in {orders[k][0] for k in indices}}
        ad={i:trig(i) for i in {orders[k][1] for k in indices}}
        z=[]
        for k in indices:
            j,m=orders[k];z.append((rd[j][...,None]*ad[m][...,None,:]).reshape(y.shape+(self.count,)))
        return np.stack(z,axis=-1)
    def vector(self,beta):
        u=self.axis;c=np.cos(beta);s=np.sin(beta)
        return np.array([c*u[0]+s*u[1],-s*u[0]+c*u[1],u[2]])
    def jets(self,y,p,beta):
        z=self.scalars(y,p,beta)
        return z[...,None]*self.vector(beta)
    def tangent_columns(self,y,p,beta):
        return self.scalars(y,p,beta,(1,2)).swapaxes(-1,-2)


class Shape:
    def __init__(self,parent,basis,coeff):
        self.parent=parent;self.basis=basis;self.book=parent.book;self.base=parent.base
        self.q=np.asarray(coeff,float).copy()
        if self.q.shape!=(basis.count,) or not np.isfinite(self.q).all():raise ValueError('invalid finite height coefficients')
        self.modes=parent.modes;self.port=parent.port
        self.own_waist_translation=np.zeros(2);self.waist_coefficient_offset=None
    def tag(self):return [self.parent.tag(),self.basis.description,self.q.tolist()]
    def original(self,*args):return self.parent.original(*args)
    def circle(self,*args):return self.parent.circle(*args)
    def port_summary(self):return self.parent.port_summary()
    def added_displacement(self):return self.parent.added_displacement()+float(np.sum(abs(self.q)))
    def orbit(self,y,p,beta):
        if not np.any(self.q):return self.parent.orbit(y,p,beta)
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            S=self.basis.scalars(y,p,beta)
            h=np.einsum('...ka,k->...a',S,self.q)
            return dict(six=self.parent.orbit(y,p,beta)['six']+h[...,None]*self.basis.vector(beta))
        return self.book.unit('finite same-axis integral height with original metric and both clamped rims',
                [self.tag(),aid(y),aid(p),float(beta)],read)


class Mesh(WaistMesh):
    def columns(self,ids):
        ids=np.asarray(ids,dtype=int);out=np.zeros((len(ids),self.basis.count,6,3))
        use=self.core[ids];k=ids[use]
        if len(k):
            J=self.basis.jets(self.grid.y[self.iy[k]],self.grid.p[self.ip[k]],self.beta)
            J[...,2]*=self.reflect[k,None,None];out[use]=J
        return out
