"""Dual spatial transport tests for the complete half-density on a harmonic flat torus."""
import numpy as np
from scipy.optimize import minimize
from exact_periods import gradient,minusdiv
from half_density_harmonic_torus_waves import axes


class FlatFeatures:
    def __init__(self,H,side=32):
        dirs=axes(H);s=float(dirs[0][0]@H@dirs[0][0]);limit=max(9.,dirs[1][1]**2+.01)
        n=int(np.ceil(np.sqrt(limit*s/np.linalg.eigvalsh(H)[0])))
        pairs=[(i,j) for i in range(n+1) for j in range(-n,n+1) if (i or j>0) and np.array([i,j])@H@[i,j]<=limit*s]
        self.k=np.array(sorted(pairs,key=lambda k:(np.asarray(k)@H@k,k)),int)
        self.length=np.einsum('ki,ij,kj->k',self.k,H,self.k)/s
        self.weight=np.exp(-self.length/4);self.weight/=self.weight.sum()
        self.den=2*np.pi*np.sqrt(self.weight@self.length)
        self.side=side;p=np.arange(side)/side
        self.grid=np.stack(np.broadcast_arrays(p[:,None],p[None,:]),axis=-1).reshape(-1,2)
        self.exp=np.exp(-2j*np.pi*(self.grid@self.k.T))

    def moments(self,d):
        U=d.p.U.reshape(-1,2)
        return (d.u*d.v).ravel()@np.exp(2j*np.pi*(U@self.k.T))/len(U)


class Registration:
    def __init__(self,data,reference,model):
        self.model=model;self.A=model.moments(data);B=reference
        k=model.k;w=model.weight;c=w*self.A*np.conj(B)
        base=w@(abs(self.A)**2+abs(B)**2);grid=base-2*(model.exp@c).real
        def objective(beta):
            z=c*np.exp(-2j*np.pi*(k@beta))
            return float(base-2*z.real.sum()),-4*np.pi*z.imag@k
        indices=np.argpartition(grid,min(3,len(grid)-1))[:4]
        results=[minimize(objective,model.grid[i],jac=True,method='BFGS',options=dict(gtol=2e-12,maxiter=30)) for i in indices]
        the=min(results,key=lambda x:x.fun);self.shift=the.x%1
        self.residual=self.A-B*np.exp(2j*np.pi*(k@self.shift));self.norm=np.sqrt(w@abs(self.residual)**2)
        self.upper=float(self.norm/model.den)
        grad=-4*np.pi*(model.exp*c).imag@k
        hess=8*np.pi**2*np.sum(abs(c)*(k*k).sum(axis=1));rad=np.sqrt(2)/(2*model.side)
        lb=np.min(grid-rad*np.linalg.norm(grad,axis=1)-.5*hess*rad**2)
        self.lower=float(np.sqrt(max(0.,lb))/model.den)
        if self.lower>self.upper+1e-8:raise ArithmeticError('incompatible shift bounds')

    def test(self,d,load=False):
        M=self.model
        a=M.weight*np.conj(self.residual)/(max(self.norm,1e-15)*M.den)
        if not load:return float((a@M.moments(d)).real)
        p=d.p;w=d.w;U=p.U.reshape(-1,2)
        pol=np.exp(2j*np.pi*(U@M.k.T))*a;phi=pol.sum(1).real.reshape(d.u.shape)
        dphi=(-2*np.pi*pol.imag@M.k).reshape(*d.u.shape,2)
        mass=d.u*d.v;v=phi*mass;mean=v.mean();alpha=.5*(v-mean*d.u**2);b=.5*(v/d.e-mean/d.E)
        cw=(p.C@w[...,None])[...,0];S=b[...,None,None]*(w[...,None]*w[...,None,:])
        for j in range(2):
            source=mass*dphi[...,j];rhs=source-source.mean()
            if j==0:rhs=rhs+minusdiv(2*b[...,None]*cw,p.k,p.l)
            adj=gradient(p.solve(rhs),p.k,p.l);v0=p.D[...,j]
            S-=.5*(adj[...,None]*v0[...,None,:]+v0[...,None]*adj[...,None,:])
        vol=alpha+np.einsum('...ij,...ij->...',S,p.C)
        DG=.5*vol[...,None,None]*p.inverse-p.density[...,None,None]*(p.inverse@S@p.inverse)
        return 2*(DG@d.T)
