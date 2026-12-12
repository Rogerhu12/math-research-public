"""Readjust actual orthogonal coframes and integrate a periodic Cartesian correction at a fixed torus metric."""
import numpy as np
from scipy.sparse.linalg import cg,LinearOperator
from scipy.spatial.transform import Rotation
DEN=2**27


class Grid:
    def __init__(self,shape):
        self.sh=shape;self.q=np.stack(np.meshgrid(*[np.arange(n)/n for n in shape],indexing='ij'),axis=-1).reshape(-1,2)
        k=np.stack(np.meshgrid(*[np.fft.fftfreq(n,d=1/n) for n in shape],indexing='ij'),axis=-1)
        self.k=k;self.reg=(1+.10*(k*k).sum(-1))**2
        self.n2=(k*k).sum(-1);self.n2[0,0]=1.
        self.mask=(np.abs(k[...,0])<=6)&(np.abs(k[...,1])<=8)
    def fft(self,z):return np.fft.fft2(z,axes=(0,1))
    def ifft(self,z):return np.fft.ifft2(z,axes=(0,1)).real
    def perp(self,A):
        a=self.fft(A);along=np.einsum('...i,...ic->...c',self.k,a)/self.n2[...,None]
        return self.ifft(a-self.k[...,None]*along[...,None,:])
    def filt(self,x):return self.ifft(self.mask[...,None]*self.fft(x))
    def curl(self,A):
        a=self.fft(A)
        return self.ifft((2j*np.pi)*(self.k[...,0,None]*a[...,1,:]-self.k[...,1,None]*a[...,0,:]))
    def coeff(self,T,A,modes,method):
        d=self.fft(A-T)/np.prod(self.sh);kx,ky=modes.T
        a=d[kx%self.sh[0],ky%self.sh[1]]
        if method=='orthogonal':
            h=(kx[:,None]*a[:,0]+ky[:,None]*a[:,1])/(2j*np.pi*(kx*kx+ky*ky)[:,None])
        else:
            x=kx!=0;h=np.empty_like(a[:,0]);h[x]=a[x,0]/(2j*np.pi*kx[x,None]);h[~x]=a[~x,1]/(2j*np.pi*ky[~x,None])
        return np.rint(DEN*np.stack((2*h.real,-2*h.imag),axis=1)).astype(np.int64)


def normalized_target(g,T):
    L=np.linalg.cholesky(g);Z=np.linalg.solve(L,T)
    e,E=np.linalg.eigh(Z@Z.swapaxes(-1,-2))
    if e.min()<=0:raise ArithmeticError('degenerate registered Gram')
    U=(E*(1/np.sqrt(e))[...,None,:])@E.swapaxes(-1,-2)@Z
    return L@U


def rotate_fields(grid,A,loops=3):
    original=A.copy();rec=[];s=grid.sh;n=np.prod(s)
    for it in range(loops+1):
        r=grid.perp(A);cur=grid.curl(A);mean=A.mean(axis=(0,1))
        size=np.linalg.norm(r,axis=(-1,-2));wt=.08+(size/max(size.max(),1.e-8))**3
        record=dict(projected_rms=float(np.sqrt(np.mean(size**2))),largest=float(size.max()),
                    curl=float(np.linalg.norm(cur,axis=-1).max()),periods=np.linalg.norm(mean,axis=-1).tolist())
        rec.append(record)
        if it==loops:break
        A0=A
        def adjoint(x):
            return grid.filt(np.cross(A0,grid.perp(x)).sum(axis=2))
        def apply(z):
            om=grid.filt(z.reshape(*s,3));dr=grid.perp(np.cross(om[...,None,:],A0))
            # The positive Fourier penalty fixes the rigid gauge and controls changes of the true direction field.
            return (adjoint(wt[...,None,None]*dr)+.0008*grid.ifft(grid.reg[...,None]*grid.fft(z.reshape(*s,3)))).ravel()
        rhs=-adjoint(wt[...,None,None]*r).ravel()
        pre=lambda z:grid.ifft(grid.fft(z.reshape(*s,3))/(2.+.0008*grid.reg)[...,None]).ravel()
        op=LinearOperator((3*n,3*n),matvec=apply,dtype=float);pc=LinearOperator(op.shape,matvec=pre,dtype=float)
        om,code=cg(op,rhs,M=pc,rtol=1.e-4,atol=1.e-10,maxiter=90)
        if not np.isfinite(om).all():raise ArithmeticError('nonfinite rotation increment')
        om=grid.filt(om.reshape(*s,3));om*=min(1.,.22/max(1.e-12,float(np.linalg.norm(om,axis=-1).max())))
        base=np.mean(wt*size**2);best=A0;bestprice=base
        for gain in (1.,.5,.25,.125):
            R=Rotation.from_rotvec((gain*om).reshape(-1,3)).as_matrix().reshape(*s,3,3)
            candidate=A0@R.swapaxes(-1,-2)
            delta=grid.perp(candidate);value=np.mean(wt*np.sum(delta**2,axis=(-1,-2)))
            if value<bestprice:best=candidate;bestprice=value
        A=best;record.update(linear_code=int(code),recomputed=float(bestprice))
        if best is A0:break
    gg=original@original.swapaxes(-1,-2);after=A@A.swapaxes(-1,-2)
    if np.max(abs(after-gg))>4.e-12*max(1.,np.max(abs(gg))):raise ArithmeticError('rotated target metric changed')
    return A,rec


def modes():
    return np.array([(i,j) for i in range(8) for j in range(-9,10) if i>0 or j>0],dtype=int)


class Evaluation:
    def __init__(self,q,k,anchors):
        self.q=q;self.k=k;self.E=np.exp(2j*np.pi*(q@k.T));self.anchor=np.exp(2j*np.pi*(anchors@k.T))
        dd=(anchors[None]-anchors[:,None]+.5)%1-.5
        dist=np.linalg.norm(dd,axis=2);np.fill_diagonal(dist,np.inf);hh=min(.038,float(dist.min())/3.)**-2
        z=(q[:,None]-anchors[None]+.5)%1-.5;r=np.maximum(0.,1.-hh*np.sum(z*z,axis=2));x=z[...,0];y=z[...,1]
        self.b=[r**4,-8*hh*x*r**3,-8*hh*y*r**3,48*hh**2*x*x*r*r-8*hh*r**3,
                48*hh**2*x*y*r*r,48*hh**2*y*y*r*r-8*hh*r**3]
        p=2j*np.pi*k
        self.mult=np.stack((np.ones(len(k)),p[:,0],p[:,1],p[:,0]**2,p[:,0]*p[:,1],p[:,1]**2),axis=-1)

    def jets(self,t,c,orders):
        v=c[:,0]-1j*c[:,1];a=(self.anchor@v).real
        m=self.mult[:,orders];d=(self.E@(m[:,:,None]*v[:,None,:]).reshape(len(v),-1)).real.reshape(len(self.q),len(orders),3)
        return d-t**4*np.stack([self.b[i]@a for i in orders],axis=1)
