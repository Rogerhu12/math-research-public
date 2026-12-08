"""Periodic positive-density transport with two marked particles, up to second material jets."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.ndimage import spline_filter
S={j:BSpline.basis_element(np.arange(j+2,dtype=float),extrapolate=False) for j in (5,6)}
A=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def table(p,n,deg,order):
    x=p*n;i=np.floor(x).astype(int)[:,None]+np.arange(3-deg,4)
    z=x[:,None]-i+3
    return i%n,[n**j*np.nan_to_num(S[deg](z,nu=j),nan=0.) for j in range(order+1)]


def tensor(c,ix,X,iy,Y,order):
    vals=c[ix[:,:,None],iy[:,None,:]]
    return np.stack([np.einsum('pi,pij,pj->p',X[i],vals,Y[j],optimize=True) for i,j in A[:(1,3,6)[order]]],axis=1)


def interpolate_positive(f):
    f=np.array(f,float)
    if np.min(f)<=0:raise ArithmeticError('nonpositive density sample')
    s=spline_filter(f,order=5,mode='grid-wrap')
    if s.min()<=0:
        # Geometry remains unchanged. The surrogate density remains positive and
        # its discrepancy with the original is included in the held checks.
        ratio=float(np.min(f)/(np.min(f)-np.min(s)+np.finfo(float).eps))
        s=f+.80*min(1.,ratio)*(s-f)
    if s.min()<=0:raise ArithmeticError('invalid positive control net')
    return s/np.mean(s)


class Flux:
    def __init__(self,reference,moving,marks):
        self.r=interpolate_positive(reference);self.s=interpolate_positive(moving)
        self.shape=self.r.shape;d=self.r-self.s;nx,ny=d.shape
        # Removing the final mean only affects floating roundoff. The exact
        # definitions have average one, so both primitives are periodic.
        d-=np.mean(d);f=d.mean(axis=1);self.Jx=np.cumsum(f)/nx
        self.Jy=np.cumsum(d-f[:,None],axis=1)/ny
        self.marks=np.array(marks);self.ks=np.array([[1,0],[0,1],[1,1],[1,-1],[2,1],[1,2],[2,-1],[1,-2]],float)
        self.phi=2*np.pi*self.ks
        self.v=np.stack([-self.ks[:,1],self.ks[:,0]],axis=1)/np.linalg.norm(self.ks,axis=1)[:,None]
        # All cosine modes individually have zero divergence. A constant
        # and two independent combinations suffice to correct both values.
        raw=self.raw(self.marks,0)[0][:,0,:]
        self.c0=-raw[0];delta=np.cos(self.phi@(self.marks[1]-self.marks[0]))-1
        mat=(delta[:,None]*self.v).T;inv=np.diag(1/np.sum(self.ks**2,axis=1)**2)
        mm=mat@inv@mat.T;self.control_condition=float(np.linalg.cond(mm))
        self.coeff=inv@mat.T@np.linalg.solve(mm,raw[0]-raw[1])
        self.zero_mass_error=float(abs((self.r-self.s).mean()))
    def raw(self,p,order):
        nx,ny=self.shape
        a,A5=table(p[:,0],nx,5,order);b,B5=table(p[:,1],ny,5,order)
        b6,B6=table(p[:,1],ny,6,order);a6,A6=table(p[:,0],nx,6,order)
        r=tensor(self.r,a,A5,b,B5,order);s=tensor(self.s,a,A5,b,B5,order)
        y=tensor(self.Jy,a,A5,b6,B6,order)
        x=np.zeros_like(y)
        for k,(i,j) in enumerate(A[:x.shape[1]]):
            if j==0:x[:,k]=np.einsum('pi,pi->p',self.Jx[a6],A6[i])
        return np.stack([x,y],axis=-1),r,s
    def spatial(self,p,u,order):
        p=np.asarray(p)%1
        J,r,q=self.raw(p,order);xi=(p-self.marks[0])@self.phi.T
        cos=np.cos(xi);sin=np.sin(xi);mat=self.coeff[:,None]*self.v
        J[:,0]+=self.c0+(cos-1)@mat
        for k,(i,j) in enumerate(A[1:J.shape[1]],1):
            w=self.phi[:,0]**i*self.phi[:,1]**j
            if i+j==1:J[:,k]+=(-sin)@(w[:,None]*mat)
            else:J[:,k]+=(-cos)@(w[:,None]*mat)
        rho=(1-u)*r+u*q;vel=J[:,0]/rho[:,0,None]
        if order==0:return vel
        v1=(J[:,1:3]-rho[:,1:3,None]*vel[:,None])/rho[:,0,None,None]
        if order==1:return vel,v1
        v2=np.stack([(J[:,k]-rho[:,k,None]*vel-rho[:,1+i,None]*v1[:,j]-rho[:,1+j,None]*v1[:,i])/rho[:,0,None]
                     for k,(i,j) in enumerate(((0,0),(0,1),(1,1)),3)],axis=1)
        return vel,v1,v2[:,[0,1,1,2]].reshape(-1,2,2,2)
    def rhs(self,u,x,order):
        if order==1:
            v,D=self.spatial(x[:,0],u,1)
            return np.concatenate([v[:,None],x[:,1:3]@D],axis=1)
        v,D,H=self.spatial(x[:,0],u,2);a=x[:,1:3];b=x[:,3:]
        second=np.einsum('pia,pjb,pabk->pijk',a,a,H,optimize=True)
        return np.concatenate([v[:,None],a@D,b@D+second[:,[0,0,1],[0,1,1]]],axis=1)
    def apply(self,p,steps=8,order=1):
        x=np.zeros((len(p),3 if order==1 else 6,2));x[:,0]=p;x[:,1:3]=np.eye(2);dt=1./steps
        for i in range(steps):
            u=i*dt;k1=self.rhs(u,x,order);k2=self.rhs(u+dt/2,x+dt*k1/2,order)
            k3=self.rhs(u+dt/2,x+dt*k2/2,order);k4=self.rhs(u+dt,x+dt*k3,order)
            x+=dt*(k1+2*k2+2*k3+k4)/6
        return x
    def check(self,p,X):
        J,a,b=self.raw(p,1);Q,c,d=self.raw(X[:,0]%1,1)
        err=np.linalg.det(X[:,1:3])*d[:,0]/a[:,0]-1
        return [float(np.max(abs(J[:,1,0]+J[:,2,1]-(a[:,0]-b[:,0])))),
                float(abs(err).max()),float(np.linalg.det(X[:,1:3]).min())]
