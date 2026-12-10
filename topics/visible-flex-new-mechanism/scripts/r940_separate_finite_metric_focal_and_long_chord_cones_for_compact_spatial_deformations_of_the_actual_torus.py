"""Finite tensor, signed focal and chord constraints on actual physical update directions."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree

from compact_affine_moments import Ball,cross_covector
from fit_compact_physical_fields import generalized


def vector_map(a):
    x,y,z=a.T;o=np.zeros_like(x)
    return np.stack((np.column_stack((x,o,o,y,z,o)),np.column_stack((o,y,o,x,o,z)),
                     np.column_stack((o,o,z,o,x,y))),axis=1)


def many_map(bases):
    return np.concatenate([vector_map(c) for c in bases],axis=-1)


def draw(a,g,b,lo,x,r):
    # The true residual equals r*|a+g x| - lo - b x, a convex function of the physical coefficients.
    u=a+np.einsum('nik,k->ni',g,x);n=np.linalg.norm(u,axis=1)
    norm=u/np.maximum(1e-28,n[:,None])
    row=r*np.einsum('ni,nik->nk',norm,g)-b
    residual=r*n-lo-b@x
    return residual,row


class Finite:
    def __init__(self,raw,H,r,centers,radius):
        self.F,T,n,N=raw
        F=self.F
        self.T=T;self.H=H;self.r=r;self.G=T@T.swapaxes(1,2)
        self.B=-.5*(T@N.swapaxes(1,2)+N@T.swapaxes(1,2))
        self.balls=[Ball(F,c,radius) for c in centers];self.m=len(self.balls)
        self.dT=np.stack([many_map([np.einsum('ni,nij->nj',T[:,i],b.C) for b in self.balls]) for i in range(2)],axis=1)
        _,vec=generalized(self.B,self.G);self.focal=[]
        for theta in np.arange(8)*np.pi/8:
            v=vec[:,:,0]*np.cos(theta)+vec[:,:,1]*np.sin(theta)
            a=np.einsum('ni,nia->na',v,T);b=np.einsum('ni,nij,nj->n',v,self.B,v)
            D=np.einsum('ni,niak->nak',v,self.dT)
            diff=[]
            for ball in self.balls:
                Cn=np.einsum('ni,nij->nj',n,ball.C)
                diff.append(b[:,None]*Cn+2*np.sum(a*ball.grad,axis=1)[:,None]*a
                            +np.einsum('ni,nij,nj->n',a,ball.hessian,a)[:,None]*ball.delta)
            self.focal.append((b[:,None]*n,many_map(diff),2*np.einsum('ni,nik->nk',a,D),np.sum(a*a,axis=1)))
        tree=cKDTree(F);pairs=[]
        for sign in (-1.,1.):
            js=tree.query(F+sign*r*n,k=min(15,len(F)))[1]
            ii=np.broadcast_to(np.arange(len(F))[:,None],js.shape)
            pairs.append(np.stack((ii[ii!=js],js[ii!=js]),axis=1))
        i,j=np.unique(np.vstack(pairs),axis=0).T;d=F[j]-F[i];d2=np.sum(d*d,axis=1)
        if d2.min()<=0:raise ArithmeticError('coincident distinct material feet')
        normal=np.sum(d*n[i],axis=1);idx=np.argsort(abs(normal)/d2)[-min(len(d2),650):]
        i,j,d,d2,normal=(z[idx] for z in (i,j,d,d2,normal))
        nt=normal[:,None]*n[i];tan=d-nt
        diff=[];rem=[]
        for ball in self.balls:
            push=ball.eta[:,None]*ball.delta
            dd=push[j]-push[i];diff.append(dd)
            rem.append(dd-np.einsum('ni,nij->nj',tan,ball.C[i]))
        self.chord=(nt,many_map(rem),2*np.einsum('ni,nik->nk',d,many_map(diff)),d2)

    def separate(self,x,guard,values,grad,weight,phase_tensor=None):
        p=x[:-1];inc=np.einsum('niak,k->nia',self.dT,p);T=self.T;new=T+inc
        delta=T@inc.swapaxes(1,2);linear=self.G+delta+delta.swapaxes(1,2)
        rows=[];rhs=[];worst=0.
        def add(err,dG,tau):
            nonlocal worst
            err=np.atleast_1d(err);dG=np.atleast_2d(dG)
            ix=np.argsort(err)[-min(len(err),10):]
            A=np.column_stack((dG[ix],np.full(len(ix),tau)))
            rows.append(A);rhs.append(A@x-err[ix]);worst=max(worst,err[ix[-1]])
        for upper,M in ((True,new@new.swapaxes(1,2)),(False,linear)):
            ev,vec=generalized(M,self.H);k=1 if upper else 0;sign=1. if upper else -1.
            v=vec[:,:,k];u=np.einsum('ni,nia->na',v,new if upper else T)
            derivative=2*np.einsum('na,niak,ni->nk',u,self.dT,v)
            if phase_tensor is None:add(sign*(ev[:,k]-1)-x[-1],sign*derivative,-1.)
            else:add(sign*(ev[:,k]-1)-phase_tensor,sign*derivative,0.)
        for a,A,b,c in self.focal:
            val,J=draw(a,A,guard*b,guard*c,p,self.r)
            if phase_tensor is None:add(val,J,0.)
            else:add(val/c-x[-1],J/c[:,None],-1.)
        a,A,b,c=self.chord;val,J=draw(a,A,guard*b,guard*c,p,2*self.r)
        if phase_tensor is None:add(val,J,0.)
        else:add(val/c-x[-1],J/c[:,None],-1.)
        if weight:
            for sign in (-1.,1.):
                if phase_tensor is None:add(sign*weight*(values+grad@p)-x[-1],sign*weight*grad,-1.)
                else:add(sign*weight*(values+grad@p)-phase_tensor,sign*weight*grad,0.)
        return np.vstack(rows),np.concatenate(rhs),float(worst)

    def solve(self,trust,guard,values,grad,weight,iterations=18,phase_tensor=None):
        n=6*self.m;c=np.r_[np.zeros(n),1.];box=[(-trust,trust)]*n+[((0. if phase_tensor is None else -1.),5.)]
        if 3*self.m*trust>=1:raise ValueError('invalid physical trust box')
        A,b,_=self.separate(np.zeros(n+1),guard,values,grad,weight,phase_tensor)
        for j in range(iterations):
            z=linprog(c,A_ub=A,b_ub=b,bounds=box,method='highs')
            if not z.success:return np.zeros((self.m,6)),[int(z.status),j,0.,None]
            cut,h,err=self.separate(z.x,guard,values,grad,weight,phase_tensor)
            if err<1e-7:break
            A=np.vstack((A,cut));b=np.r_[b,h]
        return z.x[:-1].reshape(self.m,6),[0,j+1,float(z.x[-1]),err]
