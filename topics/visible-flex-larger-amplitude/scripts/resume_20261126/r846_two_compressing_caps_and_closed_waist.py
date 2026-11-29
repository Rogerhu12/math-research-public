#!/usr/bin/env python3
"""R846 true two cap profiles, exact convex compressed waist and one spatial interpolation of the remaining matter."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import brentq
from r742_tilted_disk_two_jets import J,unary,gather
import r846_flat_plateau_and_true_material_sphere as material
import r808_balanced_two_caps_and_whole_graph as balanced

Z=1.18;L=2*Z;LP=1.05;S=material.B+material.T
def bind_reference():
    # All sources used by the independent worker import their material model from this explicit binding.
    # The preceding R808/R809 jobs run in independent processes and keep their own fixed source.
    balanced.material=material
def angles(s,sg,phi,A):
    s=np.asarray(s,float);v=np.clip(np.minimum(s,L-s),0.,Z)
    tt=np.clip((v-.08)/LP,0.,1.);p=np.sin(np.pi*tt)**2
    dp=np.where((v>.08)&(v<1.13),np.pi*np.sin(2*np.pi*tt)/LP,0.)
    e=1-balanced.ramp(v/.08);de=-balanced.ramp_prime(v/.08)/.08
    a=A if sg>0 else A/2;return np.where(s<=Z,1.,-1.)*(-phi*e-a*p),np.where((s>=0)&(s<=L),-phi*de-a*dp,0.)

def moments(u,d,o):
    u=np.asarray(u,float);q,w=material.rule(o);B=material.B
    cuts=np.unique(np.r_[0,S,B+np.array(material.MC),B-d+np.array(material.MC)])
    cuts=cuts[(cuts>=0)&(cuts<=S)];z=np.zeros(u.shape+(2,))
    for a,b in zip(cuts,cuts[1:]):
        h=np.clip(u-a,0,b-a)/2;v=a+h[...,None]*(1+q)
        ang=.09*material.alpha(v-B)[0]+.91*material.alpha(v-B+d)[0]
        z+=np.stack((h*(np.cos(ang)@w),h*(np.sin(ang)@w)),axis=-1)
    return z

class Profile(balanced.Profile):
    def __init__(self,sg,phi,A,m,n,Y,x,g,w):
        self.x=x;self.sign=sg
        def data(s):
            B,k=angles(s,sg,phi,A);T=np.stack((np.cos(B),np.sin(B)),axis=-1)
            return T,k[...,None]*np.stack((-T[...,1],T[...,0]),axis=-1)
        T,H=data(x);dx=np.diff(x);s0=x[:-1,None]+dx[:,None]*(1+g)/2
        inc=dx[:,None]*(np.einsum('iqc,q->ic',data(s0)[0],w))/2
        start=np.array([m@[Z,sg*Y],n@[Z,sg*Y]])
        pos=np.vstack((start,start+np.cumsum(inc,axis=0)))
        self.sp=BPoly.from_derivatives(x,list(zip(pos,T,H)));self.ends=np.stack((pos[[0,-1]],T[[0,-1]]))
        self.minimum_graph_derivative=float(np.min(self.sp.derivative().c[...,0]))
        if self.minimum_graph_derivative<=0:raise ArithmeticError('R846 cap interpolation ceased to be a monotone graph')

class Guide(balanced.Guide):
    def __init__(self,phase,o):
        bind_reference()
        self.phase=phase;self.order=o;self.Y0,dt=material.end(o);self.phi=.28*material.smooth(phase/.9);p=self.phi
        self.m=np.array([-np.cos(p),np.sin(p)]);self.n=np.array([np.sin(p),np.cos(p)])
        self.Q=np.array([[np.cos(2*p),np.sin(2*p),0.],[-np.sin(2*p),np.cos(2*p),0.],[0.,0.,1.]])
        g,w=material.rule(o);cuts=np.array([0.,.0008,.0792,.08,1.13,Z]);bins=[]
        for a,b in zip(cuts,cuts[1:]):bins.extend(np.linspace(a,b,max(2,int(np.ceil((b-a)*3*o)))+1)[:-1])
        half=np.r_[bins,Z];dx=np.diff(half);v=half[:-1,None]+dx[:,None]*(1+g)/2
        pc=np.sin(np.pi*np.clip((v-.08)/LP,0.,1.))**2
        def eq(A):return np.sum(dx*((2*np.sin(.75*A*pc)*np.sin(.25*A*pc))@w))/2-2*self.Y0*np.sin(p)
        self.A=brentq(eq,0,1.5,xtol=5e-15) if phase else 0.
        x=np.r_[half,L-half[-2::-1]]
        self.profiles={sg:Profile(sg,p,self.A,self.m,self.n,self.Y0,x,g,w) for sg in (-1,1)}
        C=[self.profiles[sg].ends[0,1,0]-self.profiles[sg].ends[0,0,0] for sg in (-1,1)]
        self.d=np.r_[(sum(C)/2-L*np.cos(p))*self.m,0.]
        A0=self.profiles[-1].values(np.array([Z]))[0][0];A1=self.profiles[1].values(np.array([Z]))[0][0]
        self.J=(A1[1]-A0[1])/2;self.axial_offset=A1[0]-A0[0];self.center=(A0+A1)/2
        self.dclock=brentq(lambda z:moments(S,z,o)[0]-self.J,0,material.B,xtol=2e-14) if phase and self.J<self.Y0 else 0.
        self.drop=moments(S,self.dclock,o)[1];self.dt=dt
    def field(self,ch,s,u):
        if ch.startswith('roll'):ch='round'+ch[-1]
        if ch.startswith('disk'):ch='cap-'+ch[-1]
        s,u=np.broadcast_arrays(np.asarray(s,float),np.asarray(u,float));shape=s.shape
        sj=J(s.ravel(),s=1.);uj=J(u.ravel(),a=1.)
        p=[balanced.cast(v,sj.v.shape) for v in balanced.ref(ch,sj,uj,self.order)]
        geom=self.physical(*p)
        if self.phase and ch in ('center','round-','round+'):
            (qx,_),(qz,_)=material.section(sj,self.order);absx=unary(qx,abs(qx.v),np.sign(qx.v),0*qx.v)
            keep=absx.v<.037
            if not np.any(keep):return gather(geom,s.size).reshape(shape+(6,3))
            def part(a):return J(*(np.broadcast_to(v,sj.v.shape)[keep] for v in a.parts()))
            absx=part(absx);localu=part(uj);localy=part(p[1]);k=(.037-absx.v)/.012
            w=unary(absx,material.smooth(k),-material.smoothp(k)/.012,
                60*np.clip(k,0,1)*(1-np.clip(k,0,1))*(1-2*np.clip(k,0,1))/.012**2)
            sg=1 if ch.endswith('+') else -1;v=localu if ch=='center' else sg*(material.B+localu);a=abs(v.v);sign=np.sign(v.v)
            xy=moments(a,self.dclock,self.order);old=moments(a,0.,self.order)
            a0,k0,_=material.alpha(a-material.B);a1,k1,_=material.alpha(a-material.B+self.dclock)
            b=.09*a0+.91*a1;k=.09*k0+.91*k1
            D=unary(v,sign*xy[:,0],np.cos(b),-sign*np.sin(b)*k)-localy*(self.J/self.Y0)
            dz=unary(v,self.drop-self.dt-xy[:,1]+old[:,1],sign*(np.sin(a0)-np.sin(b)),np.cos(a0)*k0-np.cos(b)*k)
            extra=(w*D*self.n[0],w*D*self.n[1],w*dz*np.sign(qz.v[keep]))
            result=gather(geom,s.size);result[keep]+=gather(extra,int(np.sum(keep)))
            return result.reshape(shape+(6,3))
        return gather(geom,s.size).reshape(shape+(6,3))

@lru_cache(maxsize=20)
def guide_at(phase,o):return Guide(float(phase),int(o))
