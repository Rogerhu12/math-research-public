"""Fit a pair of genuinely monotone, anchor-preserving material shears to the complete harmonic coordinate change."""
import numpy as np
from scipy.sparse import csc_matrix,eye,vstack
import osqp
from harmonic_world import grid,wrapcoef,pull
import exact_periods as hp
import geometry as E
import anchored_positive_quartic_material_shears as mat


def coordinates(T,shape):
    d=hp.Periods(T.reshape(*shape,2,3));q=grid(*shape).reshape(-1,2)
    coeff=wrapcoef(d.U.reshape(-1,2)-q-1/8,*shape)
    return coeff,d


def map_at(C,x):
    return x+E.Basis(x,*C.shape[:2],0).jets(C)[:,0]


def amplitude_rows(mk,q):
    return mk.table(q)[:,0]


class Fit:
    def __init__(self,mk,q):
        self.mk=mk;self.q=q;arr=np.arange(mk.n).reshape(mk.shape)
        self.D=[];self.reg=0.
        for ax in (0,1):
            prior=np.roll(arr,1,axis=ax).ravel()
            A=np.eye(mk.n)-np.eye(mk.n)[prior];self.D.append(mk.shape[ax]*A)
            self.reg+=A.T@A@A.T@A
        self.B=amplitude_rows(mk,q)

    def solve(self,axis,B,shift,smooth):
        m=self.mk.n;G=B.T@B/len(B)+smooth*self.reg+1e-9*np.eye(m)
        # All cardinal corrections are tiny after the exact real constraints and dyadic rounding.
        cons=np.vstack((self.mk.at,self.D[axis]))
        lo=np.r_[np.zeros(len(self.mk.q)),-.82*np.ones(m)]
        hi=np.r_[np.zeros(len(self.mk.q)),np.full(m,np.inf)]
        prog=osqp.OSQP();prog.setup(P=csc_matrix(np.triu(G)),q=-(B.T@shift)/len(B),A=csc_matrix(cons),l=lo,u=hi,
                                   eps_abs=1e-9,eps_rel=1e-9,max_iter=35000,polishing=True,verbose=False)
        sol=prog.solve()
        if sol.info.status_val not in (1,2):raise ArithmeticError(('positive material interpolation',sol.info.status))
        return np.rint(mat.DEN*sol.x).astype(np.int64)

    def step(self,source,target,shift,smooth):
        z=map_at(target,self.q)+shift
        x,J=pull(source,z)
        dst=x-self.q
        for i in range(2):dst[:,i]-=round(float(np.median(dst[:,i])))
        first=self.solve(0,self.B,dst[:,0],smooth)
        p=self.q.copy();p[:,0]+=self.B@(first/mat.DEN)
        second=self.solve(1,amplitude_rows(self.mk,p),dst[:,1],smooth)
        C=np.stack((first,second))
        if min(self.mk.certify(C[None]))<=0:raise ArithmeticError('directed pointwise monotonicity after rounding')
        pred,_=self.mk.warp(self.q,C/mat.DEN)
        residual=(pred-x+.5)%1.-.5
        return C,[float(abs(residual).max()),float(np.sqrt(np.mean(residual**2))),float(np.linalg.det(J).min())]
