"""Two-dimensional positive material graphs and area transport using only physical second derivatives."""
import numpy as np
from scipy.interpolate import BSpline
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import L
from r940b_full_latitude_length_centers_and_physical_second_derivatives import compose
from r940b_measured_vector_area_and_its_true_Cartesian_spatial_derivative import dot


class Space:
    def __init__(self,spans=10,modes=3,lo=.055,hi=L-.055):
        self.cuts=np.r_[np.full(3,lo),np.linspace(lo,hi,spans+1),np.full(3,hi)]
        n=len(self.cuts)-4;self.B=BSpline(self.cuts,np.eye(n)[:,3:-3],3,extrapolate=False)
        self.n=n;self.nrad=n-6;self.modes=modes;self.nang=2*modes+1
        self.size=self.nrad*self.nang;self.lo=lo;self.hi=hi

    def theta(self,p,j=0):
        k=np.arange(1,self.modes+1)
        a=np.exp(1j*p[:,None]*k)*(1j*k)**j
        return np.column_stack([np.full(len(p),1. if j==0 else 0.),a.real,a.imag])

    def basis(self,t,p,i=0,j=0):
        r=self.B(np.clip(t,self.lo,self.hi),nu=i)
        r[(t<=self.lo)|(t>=self.hi)]=0.
        a=self.theta(p,j)
        return np.einsum('na,nb->nab',r,a).reshape(len(t),-1)

    def bound(self,b):
        cc=np.zeros((self.n,self.nang))
        cc[3:-3]=np.reshape(b,(self.nrad,self.nang))
        diff=3*np.diff(cc,axis=0)/(self.cuts[4:-1]-self.cuts[1:-4])[:,None]
        amp=abs(diff[:,0])+np.hypot(diff[:,1:self.modes+1],diff[:,self.modes+1:]).sum(axis=1)
        return float(max(amp))

    def graph(self,b,t,p):
        c=b.reshape(self.nrad,self.nang)
        a=[self.theta(p,j) for j in range(3)]
        r=[self.B(np.clip(t,self.lo,self.hi),nu=i) for i in range(3)]
        outside=(t<=self.lo)|(t>=self.hi)
        for x in r:x[outside]=0
        def read(i,j):return np.sum((r[i]@c)*a[j],axis=1)
        h=t+read(0,0);ht=1+read(1,0);hp=read(0,1)
        if np.any(ht<=0) or np.any(h<0) or np.any(h>L):raise ValueError('invalid finite radial graph')
        J=np.zeros((len(t),2,2));H=np.zeros((len(t),2,2,2))
        J[:,0,0]=ht;J[:,0,1]=hp;J[:,1,1]=1.
        H[:,0,0,0]=read(2,0);H[:,0,0,1]=H[:,0,1,0]=read(1,1);H[:,0,1,1]=read(0,2)
        return h,J,H


class Graph:
    def __init__(self,source,space,b):
        self.source=source;self.space=space;self.b=np.array(b,copy=True)
        if self.space.bound(b)>=.92:raise ValueError('no strict global positive radial derivative')
    def six(self,k,t,p):
        if k!='tube' or not np.any(self.b):return self.source.six(k,t,p)
        h,J,H=self.space.graph(self.b,t,p)
        return compose(self.source.six(k,h,p),J,H)


def horizontal_derivatives(Y,q):
    # Differentiate the true fixed height geometry; these identities also hold
    # for a merely C2 shape. q contains values of all candidate height basis functions.
    _,T,P,TT,TP,PP=np.moveaxis(Y,-2,0)
    J=np.cross(T,P);jj=dot(J,J);norm=np.sqrt(jj);N=J/norm[...,None]
    Jt=np.cross(TT,P)+np.cross(T,TP)
    Nt=(Jt-N*dot(N,Jt)[...,None])/norm[...,None]
    K=(dot(N,TT)*dot(N,PP)-dot(N,TP)**2)/jj
    return (K[...,None]*J)[...,None]*q[...,None,:],Nt[...,None]*q[...,None,:]


def area_graph_derivative(flux,space):
    t,p=np.meshgrid(flux.nodes, 2*np.pi*np.arange(flux.order)/flux.order,indexing='ij')
    B=space.basis(t.ravel(),p.ravel()).reshape(*t.shape,space.size)
    dArea,dN=horizontal_derivatives(flux.y,B)
    n=len(flux.edges);a=2*np.pi*np.mean(dArea[:n],axis=1)
    dn=np.mean(dN[n:],axis=1).reshape(len(flux.weights),-1,3,space.size)
    rhs=2*np.pi*np.sum(flux.weights[...,None,None]*dn,axis=1)
    return (a-a[0]-np.concatenate((np.zeros_like(a[:1]),np.cumsum(rhs,axis=0)))).reshape(-1,space.size)
