"""Certified orientation and exact signed-landmark anchoring for two periodic material shears."""
from fractions import Fraction as F
from math import comb,floor
import numpy as np
import geometry as E

DEN=2**25


def spline(x,n):
    q=n*x;j0=floor(q);weights=[]
    for j in range(j0-2,j0+4):
        z=q-j+3
        w=sum((-1)**k*comb(6,k)*max(z-k,0)**5 for k in range(7))/120
        weights.append((j%n,w))
    if sum(w for _,w in weights)!=1 or min(w for _,w in weights)<0:
        raise ArithmeticError('periodic quintic material basis')
    return weights


class FixedMarks:
    def __init__(self,q,grid=(9,13)):
        self.shape=tuple(grid);self.n=int(np.prod(grid))
        z=sorted({tuple(F(float(v))%1 for v in row) for row in np.asarray(q)})
        self.q=np.asarray(z,dtype=float)
        def delta(a,b):
            v=abs(a-b);return min(v,1-v)
        sep=min(max(delta(a[0],b[0]),delta(a[1],b[1])) for i,a in enumerate(z) for b in z[i+1:])
        h=F(1,16)
        while 2*h>=sep:h/=2
        self.hq=h;self.h=float(h);self.sparse=[]
        for x,y in z:
            self.sparse.append([(i*grid[1]+j,a*b) for i,a in spline(x,grid[0]) for j,b in spline(y,grid[1]) if a*b])
        self.at=np.zeros((len(z),self.n))
        for k,data in enumerate(self.sparse):
            for j,v in data:self.at[k,j]=float(v)

    def table(self,q):
        q=np.asarray(q).reshape(-1,2)
        b=E.Basis(q,*self.shape,1)
        base=np.stack([m.toarray() for m in b.b],axis=1)
        for p,values in zip(self.q,self.at):
            z=(q-p+.5)%1.-.5;u=1.-np.sum(z*z,axis=1)/self.h**2
            i=np.flatnonzero(u>0)
            if len(i):
                grad=-8*u[i,None]**3*z[i]/self.h**2
                coeff=np.column_stack((u[i]**4,grad))
                base[i]-=coeff[:,:,None]*values
        return base

    def warp(self,q,c):
        q=np.asarray(q).reshape(-1,2);c=np.asarray(c).reshape(2,self.n)
        B=self.table(q);u=B@c[0]
        x=q.copy();x[:,0]+=u[:,0]
        A=np.broadcast_to(np.eye(2),(len(q),2,2)).copy();A[:,:,0]+=u[:,1:3]
        C=self.table(x);v=C@c[1]
        x[:,1]+=v[:,0];J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy();J[:,:,1]+=v[:,1:3]
        return x%1.,A@J

    def certify(self,cn):
        cp=np.asarray(cn,np.int64)
        low=[F(1),F(1)]
        for row in cp:
            for i in range(2):
                data=row[i].reshape(-1);w=data.reshape(self.shape)
                dv=int((w-np.roll(w,1,axis=i)).min())
                residual=max(abs(sum(F(int(data[j]),DEN)*v for j,v in weights)) for weights in self.sparse)
                bound=1+F(dv*self.shape[i],DEN)-2*residual/self.hq
                low[i]=min(low[i],bound)
        return [float(np.nextafter(float(k),-np.inf)) for k in low]


def left_material_rows(W,metric,i,k,V,basis,scale):
    """Derivative of the registered true material tangents at the identity shear."""
    frame=np.einsum('pi,pij->pj',V[i,:,k],metric[i])
    T=W[i,1:3];d=np.einsum('pi,pij->pj',frame,T)
    D2=W[i][:,[3,4,4,5]].reshape(-1,2,2,3);out=[]
    for j in range(2):
        trans=np.einsum('pi,pid,pd->p',frame,D2[:,:,j],d)[:,None]*basis[i,0]
        tang=np.einsum('pi,pik->pk',frame,basis[i,1:3])*(T[:,j]*d).sum(1)[:,None]
        out.append(2*scale**2*(trans+tang))
    return np.column_stack(out)
