"""Strictly positive physical height speeds with an exact primitive and a scalar area derivative."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import brentq

def tables(z,grid):
    k=np.r_[[grid[0]]*5,grid,[grid[-1]]*5]
    spl=BSpline(k,np.eye(len(k)-6),5,extrapolate=False)
    anti=spl.antiderivative()
    zz=np.clip(z,grid[0],grid[-1]);inside=(z>grid[0])&(z<grid[-1])
    B=spl(zz)[:,3:-3];D=spl(zz,1)[:,3:-3]
    B[~inside]=0;D[~inside]=0
    integrals=(anti(zz)-anti(grid[0]))[:,3:-3]
    masses=(anti(grid[-1])-anti(grid[0]))[3:-3]
    return B,D,integrals,masses


class PositiveHeight:
    def __init__(self,z,grid):
        self.B,self.D,self.P,self.m=tables(z,grid)

    def coefficients(self,F,q,weights,target):
        T=F['T'];G=T@T.transpose(0,2,1);d=np.sqrt(np.linalg.det(G));inv=np.linalg.inv(G)
        tz=T[:,:,2];slope=np.einsum('ni,nij,nj->n',tz,inv,tz);mass=weights*d
        eq=np.exp(q);base=1-self.B.sum(axis=1);pos=self.B@eq
        def area(c):
            g=base+np.exp(c)*pos
            return mass@np.sqrt(1+(g*g-1)*slope)
        lo,hi=-.6,.6
        if not area(lo)<=target<=area(hi):raise ArithmeticError('Physical area root outside broad positive-speed interval')
        c=brentq(lambda cc:area(cc)-target,lo,hi,xtol=7e-14)
        return c,eq*np.exp(c)

    def apply(self,F,positive):
        a=positive-1;rate=1+self.B@a;slope=self.D@a
        X=F['X'].copy();X[:,2]+=self.P@a
        T=F['T'].copy();T[:,:,2]*=rate[:,None]
        H=F['acc'].copy();tz=F['T'][:,:,2]
        H[:,:,:,2]=rate[:,None,None]*H[:,:,:,2]+slope[:,None,None]*tz[:,:,None]*tz[:,None,:]
        N=np.cross(T[:,0],T[:,1])
        orient=np.sign(np.einsum('ni,ni->n',np.cross(F['T'][:,0],F['T'][:,1]),F['N']))
        N*=orient[:,None]/np.linalg.norm(N,axis=1)[:,None]
        G=T@T.transpose(0,2,1);II=-np.einsum('nijk,nk->nij',H,N)
        L=np.linalg.inv(np.linalg.cholesky(G));K,Q=np.linalg.eigh(L@II@L.transpose(0,2,1))
        return dict(X=X,T=T,acc=H,N=N,G=G,I=G,II=II,inv=np.linalg.inv(G),K=K,V=L.transpose(0,2,1)@Q)

    def pull(self,S,tz,positive):
        return positive*(self.B.T@np.einsum('ni,ni->n',S[:,:,2],tz))

    def bend(self,Y,F,index,k,positive):
        v=Y['V'][index,:,k];T=Y['T'][index];N=Y['N'][index];kap=Y['K'][index,k]
        A=np.einsum('i,j,ijd->d',v,v,Y['acc'][index])
        dual=Y['inv'][index]@(T@A);tz=F['T'][index,:,2]
        t=v@tz;az=v@F['acc'][index,:,:,2]@v
        b=positive*self.B[index];bp=positive*self.D[index]
        return b*(N[2]*(dual@tz-az)-2*kap*(v@T[:,2])*t)-bp*N[2]*t*t
