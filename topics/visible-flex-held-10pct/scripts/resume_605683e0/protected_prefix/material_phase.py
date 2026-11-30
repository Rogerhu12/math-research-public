"""A closed unit-speed material curve defined by finite shared phase jets.

The exact mathematical definition uses L=pi/2 and the stored physical
phase jets as real numbers. Normalizing products below are evaluation
operations; interval.py reconstructs them before outward rounding.
"""
from fractions import Fraction
import numpy as np
from smallcut_c2_representative import SharedJetQuintic

class FinitePhaseCurve:
    def __init__(self,core,count=2048,exact_arc=False,curvature=.72,halfwidth=.83):
        if count<16 or count&(count-1):raise ValueError("Use a dyadic phase grid")
        self.count=count;self.arc=bool(exact_arc);self.k=float(curvature);self.S=float(halfwidth)
        self.L=np.pi/2;self.T=self.L-self.S if self.arc else self.L
        t=np.arange(count+1,dtype=float)/count;u=self.T*t
        fields=core._phase_fields(u)
        self.physical_jets=np.stack((fields["phi"],fields["kappa"],fields["kappa_u"]))
        self.physical_jets[0,0]=0.;self.physical_jets[2,0]=0.
        if self.arc:self.physical_jets[:,-1]=[self.L-self.k*self.S,self.k,0.]
        else:self.physical_jets[0,-1]=self.L;self.physical_jets[2,-1]=0.
        scaled=self.physical_jets*np.array([1.,self.T,self.T**2])[:,None]
        self.rep=SharedJetQuintic(t,scaled[:,None,:])
        nodes,weights=np.polynomial.legendre.leggauss(12)
        self.gx=nodes;self.gw=weights
        left=self.T*np.arange(count)/count;right=self.T*np.arange(1,count+1)/count
        increments=self.integral(left,right)
        self.cumulative=np.vstack((np.zeros(2),np.cumsum(increments,axis=0)))
        tail=np.array([-np.sin(self.k*self.S)/self.k,
                        (1-np.cos(self.k*self.S))/self.k]) if self.arc else np.zeros(2)
        total=self.cumulative[-1]+tail
        self.origin=np.array([-total[0],0.])
        self.Y=total[1]

    def phase(self,u,derivative=0):
        u=np.asarray(u,float)
        if np.min(u)<-2e-14 or np.max(u)>self.L+2e-14:raise ValueError("Outside material quarter")
        v=np.clip(u/self.T,0.,1.)
        result=self.rep(v,derivative)[0]/self.T**derivative
        if self.arc:
            if derivative==0:tail=self.L+self.k*(u-self.L)
            elif derivative==1:tail=np.full_like(u,self.k)
            else:tail=np.zeros_like(u)
            result=np.where(u>=self.T,tail,result)
        return result

    def integral(self,left,right):
        left,right=np.asarray(left),np.asarray(right)
        u=((left+right)[:,None]+(right-left)[:,None]*self.gx)/2
        phi=self.phase(u.ravel()).reshape(u.shape)
        tangent=np.stack((-np.sin(phi),np.cos(phi)),axis=2)
        return (right-left)[:,None]*np.einsum("j,ijc->ic",self.gw,tangent)/2

    def evaluate(self,u):
        u=np.asarray(u,float)
        turn=np.floor(u/np.pi).astype(np.int64)
        v=np.remainder(u,np.pi)
        upper=v>self.L
        w=np.where(upper,np.pi-v,v)
        ix=np.minimum(self.count-1,np.floor(np.clip(w/self.T,0,1)*self.count).astype(int))
        left=self.T*ix/self.count
        pos=self.origin+self.cumulative[ix]+self.integral(left,np.minimum(w,self.T))
        if self.arc:
            circle=np.stack((np.sin(self.k*(self.L-w))/self.k,
                             self.Y-(1-np.cos(self.k*(self.L-w)))/self.k),axis=1)
            pos=np.where((w>=self.T)[:,None],circle,pos)
        parity=np.where(turn%2, -1.,1.)
        pos[:,0]*=np.where(upper,-1.,1.)*parity;pos[:,1]*=parity
        phase=self.phase(w)
        phase=np.where(upper,np.pi-phase,phase)+turn*np.pi
        kap=self.phase(w,1)
        zero=np.zeros_like(w)
        return dict(F=np.column_stack((pos,zero)),
                    Ft=np.column_stack((-np.sin(phase),np.cos(phase),zero)),
                    Ftt=np.column_stack((-kap*np.cos(phase),-kap*np.sin(phase),zero)),
                    phi=phase,rho=1/kap)
