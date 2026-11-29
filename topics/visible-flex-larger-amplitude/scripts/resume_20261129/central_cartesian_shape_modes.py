"""Three Cartesian corrections on two true bounded central connectors with identically fixed open collars."""
import numpy as np
from numpy.polynomial.chebyshev import chebder,chebvander
from numpy.polynomial import Polynomial
from harmonic_lip_coordinates import TAU
import consistent_prefix_five_arc_world as common

ORDERS=common.ORDERS

class Modes:
    def __init__(self,sp,edge):
        self.r=sp["shape_graph_radial_degree"];self.k=sp["shape_graph_angular_degree"]
        self.t=sp["shape_graph_temporal_degree"];self.edge=edge
        self.length=common.control.L-2*edge
        self.c=[chebder(np.eye(self.r+1),m=j,axis=0)*(2/self.length)**j for j in range(3)]
        g=64*Polynomial([0.,1.])**3*Polynomial([1.,-1.])**3
        self.window=[g.deriv(j)/self.length**j for j in range(3)]
    @property
    def shape(self):return (2,3*(self.r+1),2*self.k+1,self.t+1,1)
    def radial(self,l):
        l=np.asarray(l).ravel();v=(l-self.edge)/self.length
        use=(v>0.)&(v<1.);x=np.clip(v,0.,1.)
        a=[chebvander(2*x-1,len(c)-1)@c for c in self.c]
        e=[w(x)[:,None]*use[:,None] for w in self.window]
        return e[0]*a[0],e[1]*a[0]+e[0]*a[1],e[2]*a[0]+2*e[1]*a[1]+e[0]*a[2]
    def angle(self,q):
        q=np.asarray(q).ravel();k=np.arange(1,self.k+1)
        out=[]
        for j in range(3):
            z=np.empty((len(q),2*self.k+1));z[:,0]=float(j==0)
            arg=q[:,None]*k+j*np.pi/2
            z[:,1::2]=k**j*np.cos(arg);z[:,2::2]=k**j*np.sin(arg);out.append(z)
        return out
    def time(self,t):return float(t)*chebvander(2*float(t)-1.,self.t).ravel()
    def unpack(self,z):return z.reshape(3,self.r+1,2*self.k+1,self.t+1)
    def value(self,z,radial,angular,clock,paired):
        C=np.einsum("crkt,t->crk",self.unpack(z),clock,optimize=True)
        if paired:
            out=[np.einsum("nr,crk,nk->nc",radial[a],C,angular[b],optimize=True) for a,b in ORDERS]
        else:
            out=[np.einsum("ir,crk,jk->ijc",radial[a],C,angular[b],optimize=True) for a,b in ORDERS]
        return np.stack(out,axis=-2)
    def adjoint(self,f,radial,angular,clock):
        force=sum(np.einsum("ir,ijc,jk->crk",radial[a],f[...,i,:],angular[b],optimize=True)
                  for i,(a,b) in enumerate(ORDERS))
        return (force[...,None]*clock).reshape(self.shape[1:])

def lift(z,sp,edge):
    m=Modes(sp,edge);out=np.zeros(m.shape)
    if z is None:return out
    nr=z.shape[1]//3;na=z.shape[2];nt=z.shape[3]
    v=out.reshape(2,3,m.r+1,2*m.k+1,m.t+1)
    v[:,:,:nr,:na,:nt]=z.reshape(2,3,nr,na,nt)
    return out
