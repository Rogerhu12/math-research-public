"""A finite spatial test for the centered harmonic half-density and both adjoint periodic equations."""
import numpy as np
from exact_periods import gradient,minusdiv


class JacksonChart:
    def __init__(self,order=5,side=48):
        m=order
        if m<1 or side<=4*(m-1):raise ValueError('a grid resolving the full product polynomial is required')
        tri=m-np.abs(np.arange(1-m,m))
        self.k=np.arange(2-2*m,2*m-1)
        self.weight=np.convolve(tri,tri).astype(float)/(tri@tri)
        self.side=side;self.zero=2*m-2
        self.width=(2*m*m-1)/(4.*(tri@tri))
        self.norm_bound=(np.abs(self.k)[:,None]+np.abs(self.k)[None,:])**2

    def moments(self,d):
        uv=d.p.U.reshape(-1,2)
        # The material grid's first node is the same anchor at each time.
        uv=uv-uv[0];mass=(d.u*d.v).ravel()
        ex=np.exp(2j*np.pi*np.outer(uv[:,0],self.k));ey=np.exp(2j*np.pi*np.outer(uv[:,1],self.k))
        z=ex.T@(mass[:,None]*ey)/len(mass)
        z*=self.weight[:,None]*self.weight[None,:];z[self.zero,self.zero]=0
        return z

    def residual(self,d,ref):
        c=self.moments(d)-ref;arr=np.zeros((self.side,self.side),complex)
        ix=self.k%self.side;arr[np.ix_(ix,ix)]=c
        poly=np.fft.fft2(arr);imag=float(abs(poly.imag).max())
        if imag>1.e-9*(1+abs(poly).max()):raise ArithmeticError('nonreal Jackson polynomial')
        pos=np.unravel_index(np.argmax(abs(poly.real)),poly.shape);val=float(poly.real[pos])
        upper=abs(val)+np.pi**2/(2*self.side**2)*np.sum(self.norm_bound*abs(c))
        return abs(val),float(upper),np.asarray(pos)/self.side,float(np.sign(val))

    def test(self,d,z,sign=1.,need_load=False):
        p=d.p;uv=p.U-p.U[0,0]-z
        ex=np.exp(2j*np.pi*uv[...,None]*self.k)
        K=np.einsum('...ij,j->...i',ex,self.weight).real
        P=np.einsum('...ij,j->...i',ex,2j*np.pi*self.k*self.weight).real
        phi=sign*(K[...,0]*K[...,1]-1.);mass=d.u*d.v;value=mass*phi
        if not need_load:return float(value.mean())
        gradphi=sign*np.stack((P[...,0]*K[...,1],K[...,0]*P[...,1]),axis=-1)
        mean=value.mean();alpha=.5*(value-mean*d.u**2);beta=.5*(value/d.e-mean/d.E)
        w=d.w;cw=(p.C@w[...,None])[...,0];S=beta[...,None,None]*(w[...,None]*w[...,None,:])
        for j in range(2):
            source=mass*gradphi[...,j]
            # The variation of U(anchor) is a point load with the opposite total mass.
            rhs=source.copy();rhs[0,0]-=source.sum()
            if j==0:rhs+=minusdiv(2*beta[...,None]*cw,p.k,p.l)
            adj=gradient(p.solve(rhs),p.k,p.l);w0=p.D[...,j]
            S-=.5*(adj[...,None]*w0[...,None,:]+w0[...,None]*adj[...,None,:])
        vol=alpha+np.einsum('...ij,...ij->...',S,p.C)
        DG=.5*vol[...,None,None]*p.inverse-p.density[...,None,None]*(p.inverse@S@p.inverse)
        return 2*(DG@d.T)
