"""Simultaneous physical-support and two-coordinate variations on a single polar metric."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, eye, hstack, vstack

import r938_evaluate_general_horizontal_support_sections_and_recover_the_true_spatial_jet_in_world_azimuth as common


class CoordinateBasis:
    """Positive-degree maps of the old material cylinder that equal identity in both collars."""
    def __init__(self,knots,modes):
        self.knots=np.asarray(knots)
        t=np.r_[np.repeat(knots[0],5),knots,np.repeat(knots[-1],5)]
        self.B=BSpline(t,np.eye(len(t)-6)[:,3:-3],5,extrapolate=False)
        self.rad=self.B.c.shape[1]
        self.freq=[2*np.arange(modes+1),2*np.arange(1,modes+1)]
        self.count=[self.rad*len(f) for f in self.freq]
        self.size=sum(self.count)

    def design(self,q,a,which):
        rad=[np.nan_to_num(self.B(q,i)) for i in range(3)]
        freq=self.freq[which];wave=np.cos if which==0 else np.sin
        angular=[freq**k*wave(a[:,None]*freq+k*np.pi/2) for k in range(3)]
        orders=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        return np.stack([np.einsum('ni,nj->nij',rad[i],angular[j]).reshape(len(q),-1)
                         for i,j in orders])

    def evaluate(self,q,a,c):
        qs=self.design(q,a,0);az=self.design(q,a,1)
        split=self.count[0]
        Q=qs@c[:split];A=az@c[split:]
        Q[0]+=q;Q[1]+=1;A[0]+=a;A[2]+=1
        return Q,A

    def global_bound(self,c):
        mats=[]
        for B,freq in enumerate(self.freq):
            offset=0 if B==0 else self.count[0]
            co=c[offset:offset+self.count[B]].reshape(self.rad,-1)
            W=BSpline(self.B.t,self.B.c@co,5)
            mats.append([abs(W.derivative().c).sum(axis=1).max(),
                         (abs(W.c)*freq).sum(axis=1).max()])
        return float(np.linalg.norm(mats,2))


def compose(value,q,a):
    F,Fq,Fa,Fqq,Fqa,Faa=value
    out=np.empty_like(value);out[0]=F
    out[1]=Fq*q[1]+Fa*a[1];out[2]=Fq*q[2]+Fa*a[2]
    for at,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        out[at]=Fq*q[at]+Fa*a[at]+Fqq*q[i]*q[j]+Faa*a[i]*a[j]+Fqa*(q[i]*a[j]+a[i]*q[j])
    return out


def metric_read(Z,metric,Q):
    P,lam,dP,dlam=metric.first(Q)
    frames=np.stack((Z[1]/lam[:,None],Z[2]/P[:,None]),axis=1)
    G=frames@np.swapaxes(frames,1,2)
    e,V=np.linalg.eigh(G)
    if np.min(e)<=1e-13:raise ArithmeticError("physical/material tangent-rank loss")
    shear=G[:,0,1]/np.sqrt(G[:,0,0]*G[:,1,1])
    return dict(gram=float(abs(e-1).max()),log_error=float(abs(np.log(e)).max()),
                min_eigen=float(e.min()),max_eigen=float(e.max()),shear=float(abs(shear).max())),(frames,e,V)


def metric_derivative(Z,metric,Q,A,B,az,shape_tangent):
    P,lam,dP,dlam=metric.first(Q[0]);measure,(frames,e,V)=metric_read(Z,metric,Q[0])
    J=np.stack((Q[1:3].T,A[1:3].T),axis=2);inv=np.linalg.inv(J)
    normalized=np.stack((lam,P),axis=1)
    unscaled=Z[1:3].transpose(1,0,2)
    dQ=-np.einsum('nij,jnm,nc->nicm',inv,B[1:3],unscaled[:,0,:])
    dA=-np.einsum('nij,jnm,nc->nicm',inv,az[1:3],unscaled[:,1,:])
    drift=np.stack((dlam,dP),axis=1)
    dQ=dQ/normalized[:,:,None,None]-np.einsum('ni,nic,nm->nicm',drift,frames,B[0])
    dA/=normalized[:,:,None,None]
    sh=(inv@shape_tangent[1:3].transpose(1,0,2))/normalized[:,:,None]
    D=np.concatenate((sh[:,:,:,None],dQ,dA),axis=3)
    out=[]
    for j in (0,1):
        eig=V[:,:,j]
        actual=np.einsum('ni,nic->nc',eig,frames)
        rows=2*np.einsum('ni,nc,nicm->nm',eig,actual,D)/e[:,j,None]
        out.append((np.log(e[:,j]),rows))
    return measure,out


def update_step(rows,basis,coeff,tau,limits):
    n=1+basis.size;mat=[];rhs=[]
    scale=np.r_[limits[0],np.full(basis.count[0],limits[1]),np.full(basis.count[1],limits[2])]
    for val,J in rows:
        for sign in (-1,1):
            score=sign*val;ids=np.argsort(-score)[:180]
            mat.append(hstack((csr_matrix(sign*J[ids]*scale),csr_matrix(-np.ones((len(ids),1)))),format='csr'))
            rhs.extend(-score[ids])
    M=vstack(mat,format='csr');I=eye(n);zz=csr_matrix((n,1))
    A=vstack((hstack((M,csr_matrix((M.shape[0],n)))),hstack((I,zz,-I)),hstack((-I,zz,-I))),format='csr')
    c=np.r_[np.zeros(n),1.,np.full(n,.018/n)]
    bounds=[(max(-1.,-tau/scale[0]),min(1.,(1-tau)/scale[0]))]+[(-1,1)]*(n-1)+[(0,None)]+[(0,1)]*n
    sol=linprog(c,A_ub=A,b_ub=np.r_[rhs,np.zeros(2*n)],bounds=bounds,method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    return sol.x[:n]*scale,float(sol.x[n])


class CombinedSupport:
    """One full physical support between two independently fitted candidate supports."""
    def __init__(self,one,two,c1,c2,tau):
        self.lo,self.hi=one.lo,one.hi
        self.one,self.two=one,two
        self.weights=c1,c2;self.tau=tau;self.span=one.span
        self.nrad=one.nrad;self.freq=one.freq;self.sin=one.sin;self.b=one.b
        self.controls=(1-tau)*c1+tau*c2
    def hard(self,side,z,order):
        return (1-self.tau)*self.one.hard(side,z,order)+self.tau*self.two.hard(side,z,order)


def physical_measures(W,r):
    X,T,U,A,M,C=W;raw=np.cross(U,T);area=np.linalg.norm(raw,axis=1)
    if area.min()<=1e-10:raise ArithmeticError("the reconstructed material immersion lost rank")
    N=raw/area[:,None];E=np.sum(T*T,axis=1);F=np.sum(T*U,axis=1);G=np.sum(U*U,axis=1)
    l,m,n=-np.einsum('ni,kni->kn',N,W[3:6])
    half=(G*l-2*F*m+E*n)/(2*area**2);gauss=(l*n-m*m)/area**2
    dev=np.sqrt(np.maximum(0.,half*half-gauss))
    nh2=np.sum(N[:,:2]**2,axis=1)
    return dict(k=float(np.max(abs(half)+dev)),support=float(np.min(np.sum(X[:,:2]*N[:,:2],axis=1)-r*nh2)),
                radius=float(np.linalg.norm(X,axis=1).max()),area_min=float(area.min())),N,gauss
