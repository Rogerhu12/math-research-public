"""Fit common-tensor and harmonic errors by a shared set of physical, compactly supported fields."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree

from compact_affine_moments import Ball,Responses,cross_covector


def generalized(E,G):
    lower=np.linalg.cholesky(G)
    inv=np.linalg.inv(lower)
    val,U=np.linalg.eigh(inv@E@inv.swapaxes(1,2))
    return val,inv.swapaxes(1,2)@U


def contact_rows(F,n,r,centers,radius):
    q=cKDTree(F)
    pairs=[]
    for s in (-1.,1.):
        js=q.query(F+s*r*n,k=min(15,len(F)))[1]
        ii=np.broadcast_to(np.arange(len(F))[:,None],js.shape)
        pairs.append(np.stack((ii[ii!=js],js[ii!=js]),axis=1))
    i,j=np.unique(np.vstack(pairs),axis=0).T
    delta=F[j]-F[i];length2=np.einsum('ni,ni->n',delta,delta)
    if length2.min()<=0:raise ArithmeticError('distinct samples coincide')
    normal=np.einsum('ni,ni->n',delta,n[i]);value=2*r*abs(normal)/length2
    # Derivatives at the strongest actual contacts suffice for a direction. The independent check uses all feet.
    ix=np.argsort(value)[-min(600,len(value)):]
    i,j,delta,length2,normal,value=(a[ix] for a in (i,j,delta,length2,normal,value))
    tangent=delta-normal[:,None]*n[i]
    row=[]
    for c in centers:
        b=Ball(F,c,radius)
        displacement=b.eta[:,None]*b.delta
        diff=displacement[j]-displacement[i]
        root=diff-np.einsum('ni,nij->nj',tangent,b.C[i])
        dnormal=cross_covector(root,n[i])
        dlength=2*cross_covector(diff,delta)
        row.append((2*r*np.sign(normal)[:,None]*dnormal-value[:,None]*dlength)/length2[:,None])
    return value,np.column_stack(row)


class Fit:
    def __init__(self,raw,H,r,centers,radius):
        F,T,n,N=raw
        self.m=len(centers)
        obj=Responses(F,T,n,N,centers,radius)
        val,vec=generalized(obj.g,H);self.metric=[]
        for side,k in ((-1.,0),(1.,1)):
            dg,_=obj.forms(vec[:,:,k])
            self.metric.append((side*(val[:,k]-1),side*dg))
        kv,kw=generalized(obj.b,obj.g);self.focal=[]
        for k in range(2):
            dg,db=obj.forms(kw[:,:,k])
            for sign in (-1.,1.):
                self.focal.append((sign*r*kv[:,k],sign*r*(db-kv[:,k,None]*dg)))
        self.feet=contact_rows(F,n,r,centers,radius)
        self.rows=self.focal+[self.feet]

    def solve(self,trust,guard,values,grad,weight):
        # The signed spectral errors share one scalar. Geometry gets its own fixed margin.
        c=np.r_[np.zeros(self.m*6),1.]
        A=[];b=[]
        def append(values,rows,epigraph,upper,indices):
            A.append(np.column_stack((rows[indices],np.full(len(indices),epigraph))))
            b.append(upper-values[indices])
        families=[(v,g,-1.,0.) for v,g in self.metric]+[(v,g,0.,guard) for v,g in self.rows]
        if weight>0.:
            for sign in (-1.,1.):families.append((sign*weight*values,sign*weight*grad,-1.,0.))
        for v,g,e,u in families:append(v,g,e,u,np.argsort(v)[-min(36,len(v)):])
        x=np.zeros(len(c));x[-1]=max(v.max() for v,g in self.metric)
        box=[(-trust,trust)]*(len(c)-1)+[(0.,5.)]
        if 3*self.m*trust>=1:raise ValueError('world derivative trust radius must be strictly smaller than one')
        for index in range(20):
            res=linprog(c,A_ub=np.vstack(A),b_ub=np.concatenate(b),bounds=box,method='highs')
            if not res.success:return np.zeros((self.m,6)),[int(res.status),index,0.,None]
            x=res.x
            worst=0.
            for v,g,e,u in families:
                err=v+g@x[:-1]+e*x[-1]-u
                ix=np.nonzero(err>1e-8)[0]
                if len(ix):append(v,g,e,u,ix[np.argsort(err[ix])[-12:]])
                worst=max(worst,err.max())
            if worst<=1e-8:break
        return x[:-1].reshape(self.m,6),[0,index+1,float(x[-1]),float(worst)]
