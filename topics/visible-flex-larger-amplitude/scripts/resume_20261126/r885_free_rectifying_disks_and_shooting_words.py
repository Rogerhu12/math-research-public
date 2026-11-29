#!/usr/bin/env python3
"""Independent full cap disks: free SE(3) and one-dimensional curvature/rectifying data on each real disk."""
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly
from scipy.spatial.transform import Rotation
import r885_consistent_finite_geometry_and_cartesian_jets as ref


def modes(x, n, derivative=0):
    x = np.asarray(x)
    freq = np.arange(1,n+1)*np.pi/6.
    arg = x[...,None]*freq
    if derivative == 0:
        return np.concatenate((np.ones(x.shape+(1,)),np.sin(arg),np.cos(arg)),axis=-1)
    if derivative == 1:
        return np.concatenate((np.zeros(x.shape+(1,)),freq*np.cos(arg),-freq*np.sin(arg)),axis=-1)
    return np.concatenate((np.zeros(x.shape+(1,)),-freq**2*np.sin(arg),-freq**2*np.cos(arg)),axis=-1)


@lru_cache(maxsize=64)
def cap_center(n):
    xz=ref.source_core_center(n)
    return np.array([xz[0],0.,xz[1]])


class Disk:
    def __init__(self, sign, controls, n, rectifying, order):
        self.sign=sign
        self.n=n
        self.p=1+2*n
        self.kraw=np.asarray(controls[:self.p])
        eraw=np.asarray(controls[self.p:2*self.p])
        freq=np.r_[0.,np.arange(1,n+1)*np.pi/6.,np.arange(1,n+1)*np.pi/6.]
        # The whole original cap satisfies |z-zc|<1.20; retain a wider extrapolated shoulder ray box.
        self.eta=eraw*.27/(1.+np.sum(np.abs(eraw)*(1.+freq))) if rectifying else 0.*eraw
        self.rot=Rotation.from_rotvec(controls[-6:-3]).as_matrix()
        self.translation=controls[-3:]
        self.origin=cap_center(order)
        self.origin=self.origin+np.array([0.,sign*(ref.B+ref.profile(ref.ROLL,order)[1]),0.])
        initial=np.r_[np.zeros(3),[1.,0.,0.],[0.,1.,0.],[0.,0.,1.]]
        self.flat=not np.any(self.kraw)
        if not self.flat:
            def ode(x,f):
                P,T,N,B=f.reshape(4,3)
                basis=modes(x,self.n)
                k=float(basis@self.kraw)
                e=float(basis@self.eta)
                return np.r_[T,k*N,-k*T+k*e*B,-k*e*N]
            args=dict(method="DOP853",rtol=2e-11,atol=2e-12,dense_output=True,
                      max_step=min(.85,3./max(1,n)))
            self.pos=solve_ivp(ode,(0.,6.5),initial,**args)
            self.neg=solve_ivp(ode,(0.,-6.5),initial,**args)
            if not (self.pos.success and self.neg.success):
                raise ArithmeticError("cap material frame integration failed")

            # The ODE supplies nodal reference jets. The evaluated finite surface below is
            # defined by a single C2 polynomial for each P,D, differentiated as such.
            steps=2*int(np.ceil(6.5*max(12,order)))
            x=np.linspace(-6.5,6.5,steps+1)
            P,T,N,B=np.moveaxis(np.concatenate((self.neg.sol(x[:steps//2]).T,
                                                self.pos.sol(x[steps//2:]).T)).reshape(-1,4,3),1,0)
            k=(modes(x,n)@self.kraw)[:,None]
            e=(modes(x,n)@self.eta)[:,None]
            ep=(modes(x,n,1)@self.eta)[:,None]
            epp=(modes(x,n,2)@self.eta)[:,None]
            p0=np.stack((P,B+e*T),axis=1)
            p1=np.stack((T,ep*T),axis=1)
            p2=np.stack((k*N,epp*T+ep*k*N),axis=1)
            self.position=BPoly.from_derivatives(x,np.stack((p0,p1,p2),axis=1))
            self.first=self.position.derivative()
            self.second=self.first.derivative()

    def jet(self,x,z):
        x,z=np.broadcast_arrays(np.asarray(x,dtype=float),np.asarray(z,dtype=float))
        shape=x.shape
        x=x.ravel()-self.origin[0]
        z=z.ravel()-self.origin[2]
        xi=x.copy()
        for _ in range(7):
            b=modes(xi,self.n)
            e=b@self.eta
            ep=modes(xi,self.n,1)@self.eta
            xi-=(xi+z*e-x)/(1.+z*ep)
        b=modes(xi,self.n)
        e=b@self.eta
        D=1.+z*(modes(xi,self.n,1)@self.eta)
        residual=np.abs(xi+z*e-x)
        if min(D,default=1.)<=0. or max(residual,default=0.)>5e-10 or max(abs(xi),default=0.)>6.5:
            raise ArithmeticError("full-width cap generator inverse left its certified coordinate interval")
        if self.flat:
            point=np.stack((x,np.zeros_like(x),z),axis=-1)
            tx=np.zeros_like(point);tx[:,0]=1.
            tz=np.zeros_like(point);tz[:,2]=1.
            J=np.stack((point,tx,tz,0.*tx,0.*tx,0.*tx),axis=1)@self.rot.T
        else:
            P,V=np.moveaxis(self.position(xi),1,0)
            P1,V1=np.moveaxis(self.first(xi),1,0)
            P2,V2=np.moveaxis(self.second(xi),1,0)
            A=P1+z[:,None]*V1;AA=P2+z[:,None]*V2
            e1=modes(xi,self.n,1)@self.eta
            e2=modes(xi,self.n,2)@self.eta
            X=1./D;Z=-e/D
            XX=-z*e2*X**2/D;XZ=-(e1*X+z*e2*X*Z)/D
            ZZ=-(2*e1*Z+z*e2*Z**2)/D
            J=np.stack((P+z[:,None]*V,X[:,None]*A,V+Z[:,None]*A,
                        (X*X)[:,None]*AA+XX[:,None]*A,
                        (X*Z)[:,None]*AA+X[:,None]*V1+XZ[:,None]*A,
                        (Z*Z)[:,None]*AA+2*Z[:,None]*V1+ZZ[:,None]*A),axis=1)@self.rot.T
        J[:,0]+=self.origin+self.translation
        return J.reshape(shape+(6,3))


def pose_seed(phase,n):
    """Initialize both free disks from the exact middle's original-to-current endpoint chord."""
    i=ref.direct(ref.LONG,0.,n)
    q=ref.direct(ref.LONG,phase,n)
    alpha=np.arctan2(q[1],q[0])-np.arctan2(i[1],i[0])
    return np.r_[[0.,-alpha,0.],(i[0]-q[0])/2,0.,(i[1]-q[1])/2]


class Words:
    def __init__(self,f,r,k,rectifying):
        self.f=f
        self.r=r
        self.k=k
        self.rectifying=rectifying
        self.nf=1+2*f
        self.nk=1+2*k
        self.nc=2*self.nk+6
        self.count=2*self.nc+2*self.nf*r*3

    def parts(self,x):
        return x[:2*self.nc].reshape(2,self.nc),x[2*self.nc:].reshape(2,self.nf,self.r,3)

    def seed(self,phase,n):
        x=np.zeros(self.count)
        c,_=self.parts(x)
        c[:,-6:]=pose_seed(phase,n)
        return x

    def prolong(self,old,x):
        out=np.zeros(self.count)
        C,A=self.parts(out)
        c,a=old.parts(x)
        for i in range(2):
            C[i,-6:]=c[i,-6:]
            for newstart,oldstart in ((0,0),(self.nk,old.nk)):
                C[i,newstart]=c[i,oldstart]
                for newoff,oldoff in ((1,1),(self.k+1,old.k+1)):
                    m=min(self.k,old.k)
                    C[i,newstart+newoff:newstart+newoff+m]=c[i,oldstart+oldoff:oldstart+oldoff+m]
        nr=min(self.r,old.r)
        A[:,0,:nr]=a[:,0,:nr]
        m=min(self.f,old.f)
        A[:,1:1+m,:nr]=a[:,1:1+m,:nr]
        A[:,self.f+1:self.f+1+m,:nr]=a[:,old.f+1:old.f+1+m,:nr]
        return out
