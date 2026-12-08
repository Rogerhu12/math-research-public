"""Actual invariants and shape derivatives of affine-return conjugation on Cartesian jets, including the spatial scale."""
import numpy as np
from covector_world import IJ,array,plus,times,product,dot,inv
from affine_prior import D
import exact_periods as hp

def jet(W):
    return {ij:W[:,j]/(2. if ij in ((2,0),(0,2)) else 1.) for j,ij in enumerate(IJ)}
def linear(j,L):
    return {k:v@L.T for k,v in j.items()}
def mob(j,b):
    rr=product(j,j,dot);bs=b@b
    den={k:bs*rr[k]-2*(x@b)[:,None] for k,x in j.items()};den[0,0]+=1.
    numer={k:x-rr[k]*b for k,x in j.items()};rec=inv(den,IJ)
    return product(numer,rec),rec
def mob_variation(Z,U,b,M,invden):
    du=product(Z,U,dot);bs=b@b
    den={k:2*bs*du[k]-2*(x@b)[:,None] for k,x in U.items()}
    num={k:x-2*du[k]*b for k,x in U.items()}
    return product(plus(num,times(product(M,den),-1)),invden)

class Retract:
    def __init__(self,Y,b,scale):
        self.b=b;self.scale=scale
        self.Z=mob(times(jet(Y),1/scale),-b)[0]
    def apply(self,coeff,directions=None):
        L=np.eye(3)+np.einsum('i,ijk->jk',coeff[:5],D)
        Z=linear(self.Z,L);M,rec=mob(Z,self.b);scale=self.scale*np.exp(coeff[5])
        Y=array(times(M,scale))
        if directions is None:return Y
        out=[]
        for q in directions.T:
            proj=np.einsum('i,ijk->jk',q[:5],D)
            U=linear(self.Z,proj)
            V=mob_variation(Z,U,self.b,M,rec)
            out.append(scale*array(V)+q[5]*Y)
        return Y,out

def variation(o,S,shape):
    rho=o.density;iG=o.inverse;T=o.T;d=S[:,1:3].reshape(*shape,2,3)
    dg=d@T.swapaxes(-1,-2)+T@d.swapaxes(-1,-2)
    dl=.5*np.sum(iG*dg,axis=(-1,-2))
    dc=rho[...,None,None]*(dl[...,None,None]*iG-iG@dg@iG)
    dh=(o.D.swapaxes(-1,-2)@dc@o.D).mean((0,1))
    return np.r_[dh[0],(rho*dl).mean()/rho.mean()]

def invariants(W,shape):
    o=hp.Periods(W[:,1:3].reshape(*shape,2,3))
    return np.r_[o.H[0],np.log(o.density.mean())],o

class PeriodAreaReturn:
    def __init__(self,W,V,b,scale,shape):
        self.shape=shape;op=Retract(W,b,scale);Y,U=op.apply(np.zeros(6),np.eye(6))
        if abs(Y-W).max()>3e-8:raise ArithmeticError('inverse Mobius two-jet reproduction')
        self.target,o=invariants(W,shape)
        J=np.column_stack([variation(o,v,shape) for v in U])
        self.condition=np.linalg.cond(J);self.smin=np.linalg.svd(J,compute_uv=False)[-1]
        self.R=J.T@np.linalg.inv(J@J.T)
        self.d0=variation(o,V,shape);self.cdir=-self.R@self.d0
        self.V=V+np.einsum('a,anij->nij',self.cdir,U)
        self.dcorrect=variation(o,self.V,shape)
        assert abs(self.dcorrect).max()<1e-8
    def return_to_target(self,Y,b,scale):
        op=Retract(Y,b,scale);a=np.zeros(3)
        for it in range(7):
            W,U=op.apply(self.R@a,self.R);v,o=invariants(W,self.shape);r=v-self.target
            if abs(r).max()<2e-11:break
            J=np.column_stack([variation(o,dx,self.shape) for dx in U])
            a-=np.linalg.solve(J,r)
        if max(abs(r))>2e-9:raise ArithmeticError('nonlinear physical period/area return')
        return self.R@a,r,it
