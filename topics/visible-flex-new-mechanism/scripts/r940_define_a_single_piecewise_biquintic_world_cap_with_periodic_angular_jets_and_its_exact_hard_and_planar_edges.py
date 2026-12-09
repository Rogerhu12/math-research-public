"""Fix one C2 cap by compatible periodic Hermite jets, keeping the physical edge and a regular planar pole."""
import numpy as np
from pathlib import Path
import json
import r940_apply_the_two_positive_material_clocks_to_the_actual_combined_cap_and_price_its_full_radial_metric_and_world_two_jets as registered
cap=registered.cap


def fourier(v):
    n=v.shape[0]
    a=np.fft.rfft(v,axis=0)/n;a[1:-1]*=2
    return a


def nodal_derivative(x,order):
    n=len(x);m=np.arange(n//2+1)
    factor=(1j*m)**order
    if order%2:factor[-1]=0.
    return np.fft.irfft(np.fft.rfft(x,axis=0)*factor[:,None],n=n,axis=0)


def basis(z,j=0):
    # Full Hermite data are values, first and second derivatives at each endpoint in the unit parameter.
    t=np.array([[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,.5,0,0,0],[-10,-6,-1.5,10,-4,.5],
                [15,8,1.5,-15,7,-1],[-6,-3,-.5,6,-3,.5]])
    coef=t.copy()
    for k in range(j):coef=coef[1:]*np.arange(1,len(coef))[:,None]
    return np.stack([z**i for i in range(len(coef))],axis=-1)@coef


def six_layout(w):
    # The frozen nodal data include all nine (s derivative, angle derivative) tensor entries.
    n=len(w);a=np.empty((n,3,3,3));a[:,0,0]=w[:,0];a[:,0,1]=w[:,2];a[:,0,2]=w[:,5]
    a[:,1,0]=w[:,1];a[:,1,1]=w[:,4];a[:,1,2]=nodal_derivative(w[:,1],2)
    a[:,2,0]=w[:,3];a[:,2,1]=nodal_derivative(w[:,3],1);a[:,2,2]=nodal_derivative(w[:,3],2)
    return a


class Canonical:
    def __init__(self,s,jet,hard,tip,flat,S):
        self.s=s;self.jet=jet;self.n=jet.shape[1]
        self.hard=hard;self.tip=tip;self.flat=flat;self.S=S
        self.h=2*np.pi/self.n;self.k=np.arange(hard.shape[0])

    def edge(self,u,i,j,sign):
        if sign==0:
            a=self.hard[:,i];factors=(1j*self.k)**j
            return np.einsum("nk,k,kc->nc",np.exp(1j*u[:,None]*self.k),factors,a).real
        e=np.stack((np.cos(u+j*np.pi/2),np.zeros(len(u)),np.sin(u+j*np.pi/2)),axis=1)
        if i==0:
            z=self.flat*(self.S-self.s[-1])*e
            if j==0:z[:,1]=self.tip
            return z
        return -self.flat*e if i==1 else np.zeros_like(e)

    def ring(self,i,u,ds,du):
        if i==0:return self.edge(u,ds,du,0)
        if i==len(self.s)-1:return self.edge(u,ds,du,1)
        a=(u%(2*np.pi))/self.h;lo=np.floor(a).astype(int)%self.n;t=a-np.floor(a)
        B=basis(t,du)/self.h**du
        V=np.concatenate([self.jet[i,lo,ds],self.jet[i,(lo+1)%self.n,ds]],axis=1)
        V=V*np.tile(self.h**np.arange(3),2)[None,:,None]
        return np.einsum("nk,nkc->nc",B,V)

    def field(self,s,u):
        s=np.asarray(s);u=np.asarray(u)
        if len(s)!=len(u) or np.any(s<0) or np.any(s>self.S):raise ValueError("cap coordinate outside the specified disk")
        order=registered.shapes.ORDER
        out=np.empty((len(s),6,3))
        edge=s>=self.s[-1]
        for j,(ds,du) in enumerate(order):
            if edge.any():
                v=self.edge(u[edge],ds,du,1)
                if ds==0:
                    v+=(s[edge]-self.s[-1])[:,None]*self.edge(u[edge],1,du,1)
                out[edge,j]=v
        indices=np.where(~edge)[0]
        segments=np.clip(np.searchsorted(self.s,s[indices],side="right")-1,0,len(self.s)-2)
        for i in np.unique(segments):
            mask=indices[segments==i];wid=self.s[i+1]-self.s[i];t=(s[mask]-self.s[i])/wid
            for du in range(3):
                V=np.stack([self.ring(i+di,u[mask],j,du)*wid**j for di in (0,1) for j in range(3)],axis=1)
                for j,(ds,ku) in enumerate(order):
                    if ku==du:out[mask,j]=np.einsum("nk,nkc->nc",basis(t,ds)/wid**ds,V)
        return out


def build(parent,world,x,radial=200,angular=256):
    # The first and last radial profiles are evaluated separately, so angular interpolation never changes either edge.
    s=np.linspace(0.,parent.D,radial+1)
    valid=np.unique(np.r_[s,parent.d.nodes[(parent.d.nodes>0)&(parent.d.nodes<parent.D)]])
    keep=[0.]
    for v in valid:
        if v-keep[-1]>2e-4 and parent.D-v>2e-4:keep.append(v)
    s=np.r_[keep,parent.D]
    a=np.empty((len(s),angular,3,3,3));stride=2048//angular
    for i,si in enumerate(s):
        n=2048 if i==0 else angular
        W=world.true_world(np.array([si]),n,x)[0]
        if i==0:hard=np.stack([fourier(W[:,j]) for j in (0,1,3)],axis=1);W=W[::stride]
        a[i]=six_layout(W)
    tip=float(world.true_world(np.array([parent.total]),4,x)[0,0,0,1])
    return Canonical(s,a,hard,tip,parent.flat,parent.total)
