"""Complete cubic torus world from explicit meridian and mean parameters.

Only the explicit-input model is exposed. No optional search-state files or
unpublished parameter solvers are needed by this module.
"""
import numpy as np
from torus_second_order import SecondOrder
from torus_sixth import Sixth
from torus_mode import Mode2

class Cubic:
    def __init__(self,v,mean):
        self.v=np.asarray(v)
        self.low=SecondOrder(v)
        self.six=Sixth(v,self.low)
        self.Z=v[-1]
        self.mean=np.asarray(mean)
        self.delta=4e-6/max(1,float(np.max(abs(self.mean))))
        self.up=Mode2(v+self.delta*self.mean)
        self.down=Mode2(v-self.delta*self.mean)
        self.m2_residual=self.six.ends[2][:,0]+(self.up.residual()-self.down.residual())/(2*self.delta)
        end=self.six.ends[6]
        self.launch=-np.dot(end[:,0],end[:,2])/np.dot(end[:,2],end[:,2])
        self.m6_residual=end[:,0]+self.launch*end[:,2]
    def complete(self,s):
        s=np.asarray(s)%(2*np.pi);sign=np.where(s>np.pi,-1.,1.);fold=np.where(s>np.pi,2*np.pi-s,s);r,U,V,W,u,v,a=self.low.radial_fields(s);rows={}
        for m in (2,6):
            ur=np.empty(s.shape);zz=ur.copy();t=self.launch if m==6 else 0.
            for idx,mask in enumerate([fold<=np.pi/2,fold>np.pi/2]):
                w=np.abs(fold[mask]-np.pi/2)
                if not w.size:continue
                q=self.six.branches[m][idx].sol(w);ur[mask]=sign[mask]*(q[0]+t*q[2]);zz[mask]=q[1]+t*q[3]
            rows[m]=[ur,zz]
        pu,pw=self.up.fields(s);du,dw=self.down.fields(s);rows[2][0]+=(pu-du)/(2*self.delta);rows[2][1]+=(pw-dw)/(2*self.delta)
        J6=(1.5*U*(4*u+v)+8*W*a)/(2*r);u2,z2=rows[2];u6,z6=rows[6];b=np.cos(s[...,None]*np.arange(1,len(self.v)))@self.mean[:-1]
        return r,b,U,V,W,u,v,a,u2,(-J6-u2)/2,z2,u6,(J6-u6)/6,z6
    def world(self,s,q,mu):
        s,q=np.broadcast_arrays(s,q);r,b,U,V,W,u,v,a,u2,v2,z2,u6,v6,z6=self.complete(s)
        R=r+mu*U*np.cos(2*q)+mu**2*(b+u*np.cos(4*q))+mu**3*(u2*np.cos(2*q)+u6*np.cos(6*q));T=mu*V*np.sin(2*q)+mu**2*v*np.sin(4*q)+mu**3*(v2*np.sin(2*q)+v6*np.sin(6*q));h=self.Z*np.sin(s)+mu*W*np.cos(2*q)+mu**2*a*np.cos(4*q)+mu**3*(z2*np.cos(2*q)+z6*np.cos(6*q))
        return np.stack([R*np.cos(q)-T*np.sin(q),R*np.sin(q)+T*np.cos(q),h],axis=-1)
