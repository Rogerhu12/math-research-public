"""Periodic Cartesian cubic controls for a closest fixed-metric coframe with exact terminal cardinal anchoring."""
import numpy as np
from scipy.sparse import csr_matrix,eye,vstack,diags
from scipy.sparse.linalg import splu


def weights(x,n):
    p=(x%1.)*n;i=np.floor(p).astype(int);u=p-i
    b=np.array([(1-u)**3,4-6*u*u+3*u**3,1+3*u+3*u*u-3*u**3,u**3]).T/6
    d=n*np.array([-.5*(1-u)**2,-2*u+1.5*u*u,.5+u-1.5*u*u,.5*u*u]).T
    dd=n*n*np.array([1-u,-2+3*u,1-3*u,u]).T
    return (i[:,None]+np.arange(-1,3))%n,(b,d,dd)


def cubic(q,shape):
    nx,ny=shape;i,a=weights(q[:,0],nx);j,b=weights(q[:,1],ny)
    ind=(i[:,:,None]*ny+j[:,None,:]).reshape(-1);ptr=np.arange(0,len(ind)+1,16)
    orders=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    return [csr_matrix(((a[h][:,:,None]*b[k][:,None,:]).ravel(),ind,ptr),shape=(len(q),nx*ny)) for h,k in orders]


def bump(q,anchors):
    d=((anchors[:,None]-anchors[None,:]+.5)%1)-.5
    D=np.linalg.norm(d,axis=2);np.fill_diagonal(D,np.inf)
    width=min(.042,float(D.min())/3)
    if width<1.e-9:raise ValueError('unresolved duplicate material marks')
    z=(q[:,None]-anchors[None,:]+.5)%1-.5;h=width**-2
    r=np.maximum(0.,1-h*np.sum(z*z,axis=2));a=z[:,:,0];b=z[:,:,1]
    return [csr_matrix(v) for v in (r**4,-8*h*r**3*a,-8*h*r**3*b,
            48*h*h*r*r*a*a-8*h*r**3,48*h*h*r*r*a*b,48*h*h*r*r*b*b-8*h*r**3)]


class Basis:
    def __init__(self,q,shape,anchors):
        self.q=q;self.shape=shape;self.raw=cubic(q,shape)
        values=cubic(anchors,shape)[0]
        self.correction=[l@values for l in bump(q,anchors)]

    def at(self,t):
        if t==0:return self.raw
        return [b-(t**4)*l for b,l in zip(self.raw,self.correction)]


def polar(Z):
    G=Z@Z.swapaxes(1,2);e,E=np.linalg.eigh(G)
    if np.min(e)<=0:raise ArithmeticError('singular actual immersion frame')
    U=(E*(1/np.sqrt(e))[:,None,:])@E.swapaxes(1,2)@Z
    return U,e


def fit(T,w,basis,previous,damping,iterations=3):
    b,dx,dy,xx,xy,yy=basis;coeff=previous.copy();n=dx.shape[1]
    J=[dx.multiply(w[:,k,0,None])+dy.multiply(w[:,k,1,None]) for k in (0,1)]
    area=1/(w[:,0,0]*w[:,1,1]);area=area/area.sum()
    Z=w@T;Q=xx.T@xx+2*(xy.T@xy)+yy.T@yy
    # The displacement mean is immaterial to induced metrics. Keep the material gauge stable.
    P=damping*Q/len(T)+(.0004/len(T))*(b.T@b)+eye(n,format='csr')*1.e-10
    before=None;hist=[]
    for k in range(iterations):
        step=np.stack([j@coeff for j in J],axis=1);current=Z+step;U,e=polar(current)
        defect=np.max(abs(e-1),axis=1);peak=defect.max()
        if before is None:before=float(peak)
        wt=area*(.03+(defect/max(peak,1.e-7))**4)
        A=vstack([j.multiply(np.sqrt(wt)[:,None]) for j in J],format='csr')
        rhs=np.vstack([(U[:,i]-Z[:,i])*np.sqrt(wt)[:,None] for i in (0,1)])
        candidate=splu((A.T@A+P).tocsc()).solve(A.T@rhs)
        # Retain the actual sampled peak, including both eigenvalues of every registered matrix.
        best=coeff;record=float(peak)
        for alpha in (1.,.5,.25,.125,.0625):
            v=coeff+alpha*(candidate-coeff);Y=Z+np.stack([j@v for j in J],axis=1)
            new=float(np.max(abs(np.linalg.eigvalsh(Y@Y.swapaxes(1,2))-1)))
            if new<record-1.e-11:best=v;record=new
        hist.append(record);coeff=best
    return coeff,(before,hist)


def evalsix(B,C):
    return np.stack([a@C for a in B],axis=1)


def registered_six(body,q,eps=2**-15):
    y=body.physical(q);ds=[]
    for axis in np.eye(2):
        h=axis*eps;z=(body.physical((q+h)%1)[:,1:3]-body.physical((q-h)%1)[:,1:3])/(2*eps)
        ds.append(z)
    error=np.linalg.norm(ds[0][:,1]-ds[1][:,0],axis=1).max()
    raw=np.stack((y[:,0],y[:,1],y[:,2],ds[0][:,0],.5*(ds[0][:,1]+ds[1][:,0]),ds[1][:,1]),axis=1)
    return raw,float(error)
