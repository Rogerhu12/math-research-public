"""Sparse cubic-or-better ambient scalar jets on a periodic Cartesian lattice."""
from math import factorial,comb
import numpy as np
from scipy.sparse import csr_matrix,coo_matrix,vstack

MULTI=((0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,0,0),(1,1,0),(1,0,1),(0,2,0),(0,1,1),(0,0,2))


def axes(X,n,length):
    u=n*X/length
    starts=np.floor(u-2.5).astype(int)+1
    inds=starts[...,None]+np.arange(5)
    t=u[...,None]-inds;p=2.5-abs(t);B=[]
    for k in range(3):
        z=sum((-1)**j*comb(5,j)*np.maximum(p-j,0.)**(4-k) for j in range(3))/factorial(4-k)
        if k==1:z*=-np.sign(t)
        B.append(z*(n/length)**k)
    return inds%n,B


def sample(X,c,n=13,length=4.):
    if not np.any(c):return np.zeros(len(X)),np.zeros_like(X),np.zeros((len(X),3,3))
    ind,B=axes(X,n,length)
    loc=c.reshape(n,n,n)[ind[:,0,:,None,None],ind[:,1,None,:,None],ind[:,2,None,None,:]]
    x=[np.einsum('pijk,pi->pjk',loc,b[:,0]) for b in B]
    xy={(i,j):np.einsum('pjk,pj->pk',x[i],B[j][:,1]) for i in range(3) for j in range(3-i)}
    v=np.stack([np.einsum('pk,pk->p',xy[a,b],B[d][:,2]) for a,b,d in MULTI],axis=1)
    return v[:,0],v[:,1:4],v[:,[4,5,6,5,7,8,6,8,9]].reshape(-1,3,3)


class AmbientQuartic:
    def __init__(self,X,n=13,length=4.):
        self.X=X;self.n=n;self.length=length;self.size=n**3
        inds,B=axes(X,n,length)
        I,J,K=(inds[:,i] for i in range(3))
        columns=((I[:,:,None,None]*n+J[:,None,:,None])*n+K[:,None,None,:]).reshape(len(X),125)
        self.indptr=np.arange(0,125*(len(X)+1),125,dtype=np.int32)
        self.indices=columns.astype(np.int32).ravel();self.rows=[]
        for dx,dy,dz in MULTI:
            D=(B[dx][:,0,:,None,None]*B[dy][:,1,None,:,None]*B[dz][:,2,None,None,:]).ravel()
            self.rows.append(csr_matrix((D,self.indices,self.indptr),shape=(len(X),self.size)))
        err=max(float(abs(z@np.ones(self.size)-(1. if j==0 else 0.)).max()) for j,z in enumerate(self.rows))
        if err>5e-11:raise ArithmeticError(('ambient spline partition and its derivatives',err))
    def action(self,c):
        v=np.stack([r@c for r in self.rows],axis=-1)
        return v[:,0],v[:,1:4],v[:,[4,5,6,5,7,8,6,8,9]].reshape(-1,3,3)
    def sparse(self,loads,indices=None):
        """Each material row uses the same local set of ambient basis functions for all ten entries."""
        if indices is None:indices=np.arange(len(self.X))
        indices=np.asarray(indices);nz=self.indices.reshape(-1,125)[indices].copy().ravel()
        data=np.zeros((len(indices),125))
        for j,r in enumerate(self.rows):data+=loads[:,j,None]*r.data.reshape(-1,125)[indices]
        ptr=np.arange(0,125*(len(indices)+1),125,dtype=np.int32)
        return csr_matrix((data.ravel(),nz,ptr),shape=(len(indices),self.size))
    def integral(self,loads):
        return sum(np.asarray(r.T@loads[:,j]).ravel() for j,r in enumerate(self.rows))
    def terminal_factors(self,marks):
        q=np.stack(np.meshgrid(*[np.arange(self.n)*self.length/self.n]*3,indexing='ij'),axis=-1).reshape(-1,3)
        delta=(q[:,None]-marks[None,:]+self.length/2)%self.length-self.length/2
        dist=np.max(abs(delta),axis=2).min(1);a=2.5*self.length/self.n
        return np.clip((dist-a)/(.12*self.length/self.n),0.,1.)
    def differences(self):
        I=np.arange(self.size,dtype=int).reshape((self.n,)*3)
        i=I.ravel();out=[]
        for k in range(3):
            j=np.roll(I,-1,axis=k).ravel()
            out.append(coo_matrix((np.r_[-np.ones(len(i)),np.ones(len(i))],(np.r_[i,i],np.r_[i,j])),shape=(len(i),len(i))).tocsr())
        return vstack(out,format='csr')


def response_columns(S):
    result=[]
    for j,(a,b,c) in enumerate(MULTI):
        h=np.zeros(len(S.X));g=np.zeros_like(S.X);D=np.zeros((len(h),3,3))
        if j==0:h+=1.
        elif j<=3:g[:,j-1]=1.
        else:
            ii,jj=([k for k,m in enumerate((a,b,c)) for _ in range(m)])
            D[:,ii,jj]=1.;D[:,jj,ii]=1.
        result.append(S.response(h,g,D))
    return tuple(np.stack(v,axis=-1) for v in zip(*result))
