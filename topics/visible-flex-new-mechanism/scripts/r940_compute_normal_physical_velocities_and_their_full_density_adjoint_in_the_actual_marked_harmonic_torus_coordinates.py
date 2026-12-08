"""Normal displacements, their compensating tangential velocity, and the exact first variation of area density."""
import numpy as np


class NormalResponse:
    def __init__(self, jets, metric, harmonic_differential=None):
        self.shape=jets.shape[:2]
        if any(n%2==0 for n in self.shape):
            raise ValueError('two odd periodic grid dimensions are required')
        self.X=jets[...,0,:];self.T=jets[...,1:3,:]
        self.d2=jets[...,[3,4,4,5],:].reshape(*self.shape,2,2,3)
        G=self.T@self.T.swapaxes(-1,-2)
        self.G=G;self.iG=np.linalg.inv(G);self.rho=np.sqrt(np.linalg.det(G))
        self.N=np.cross(self.T[...,0,:],self.T[...,1,:])/self.rho[...,None]
        self.B=np.einsum('...abc,...c->...ab',self.d2,self.N)
        self.trace=np.einsum('...ab,...ba->...',self.iG,self.B)
        self.dN=-(self.B@self.iG)@self.T
        grad=np.einsum('...jk,...jc,...kic->...i',self.iG,self.T,self.d2)
        metric=metric/np.sqrt(np.linalg.det(metric))
        self.Linv=np.linalg.inv(np.linalg.cholesky(metric))
        self.grady=grad@self.Linv.T
        S=(self.Linv@self.B@self.Linv.T)/self.rho[...,None,None]
        self.symbol=S[...,0,0]-S[...,1,1]+2j*S[...,0,1]
        frames=self.Linv@G@self.Linv.T/self.rho[...,None,None]
        self.conformal_error=float(np.max(abs(frames-np.eye(2))))
        self.kz=np.stack(np.meshgrid(*[np.fft.fftfreq(n)*n for n in self.shape],indexing='ij'),axis=-1)
        self.ky=self.kz@self.Linv.T
        den=2j*np.pi*(self.ky[...,0]+1j*self.ky[...,1])
        self.mult=np.zeros(self.shape,complex)
        self.mult[abs(den)>0]=1/den[abs(den)>0]
        self.preconditions=[self.symbol.real,self.symbol.imag,self.rho*self.trace]
        if harmonic_differential is not None:
            D=harmonic_differential.reshape(*self.shape,2,2)
            V=self.iG@D
            dH=self.rho[...,None,None]*(2*(V.swapaxes(-1,-2)@self.B@V)-
                    self.trace[...,None,None]*(D.swapaxes(-1,-2)@V))
            self.preconditions=[dH[...,0,0],dH[...,0,1],self.rho*self.trace]
        self.set_constraints([])

    def set_constraints(self,extra):
        A=np.array(self.preconditions+list(extra)).reshape(-1,np.prod(self.shape))
        size=np.linalg.norm(A,axis=1)
        valid=size>max(1e-14,1e-12*max(size))
        if not np.any(valid):
            self.proj=np.empty((0,A.shape[1]));self.rank=0;return
        _,s,V=np.linalg.svd(A[valid]/size[valid,None],full_matrices=False)
        self.proj=V[s>s[0]*1e-10];self.rank=len(self.proj)

    def project(self,f):
        v=f.ravel()
        return (v-self.proj.T@(self.proj@v)).reshape(self.shape)

    def velocity(self,h):
        return np.fft.ifft2(self.mult*np.fft.fft2(self.symbol*h))

    def velocity_adjoint(self,f):
        g=np.fft.ifft2(self.mult.conj()*np.fft.fft2(f))
        return np.real(self.symbol.conj()*g)

    def derivative(self,f,k):
        ans=np.fft.ifft2((2j*np.pi*k)*np.fft.fft2(f))
        return ans.real if not np.iscomplexobj(f) else ans

    def apply(self,h,physical=False):
        h=self.project(h)
        w=self.velocity(h);a=w.real;b=w.imag
        dr=self.derivative(a,self.ky[...,0])+self.derivative(b,self.ky[...,1])
        dr+=self.grady[...,0]*a+self.grady[...,1]*b-self.trace*h
        if not physical:return dr
        u=np.stack([a,b],axis=-1)@self.Linv
        V=h[...,None]*self.N+np.einsum('...i,...ia->...a',u,self.T)
        dV=[]
        for j in (0,1):
            k=self.kz[...,j];wj=self.derivative(w,k)
            uj=np.stack([wj.real,wj.imag],axis=-1)@self.Linv
            dV.append(self.derivative(h,k)[...,None]*self.N+h[...,None]*self.dN[...,j,:]+
                      np.einsum('...i,...ia->...a',uj,self.T)+
                      np.einsum('...i,...ia->...a',u,self.d2[...,j,:,:]))
        dV=np.stack(dV,-2)
        A=dV@self.T.swapaxes(-1,-2)
        dG=A+A.swapaxes(-1,-2)
        direct=.5*np.einsum('...ab,...ba->...',self.iG,dG)
        defect=float(np.max(abs(dr-direct)))
        if defect>2e-9*(1+np.max(abs(direct))):
            raise ArithmeticError(('Cartesian change of both tangents versus log density',defect))
        return dr,V,dV,dG

    def adjoint(self,p):
        loss=p*(self.grady[...,0]+1j*self.grady[...,1])
        loss-=self.derivative(p,self.ky[...,0])+1j*self.derivative(p,self.ky[...,1])
        return self.project(self.velocity_adjoint(loss)-p*self.trace)

    def check(self,seed):
        rng=np.random.default_rng(seed);p=rng.normal(size=self.shape);h=rng.normal(size=self.shape)
        dr,V,dV,G=self.apply(h,True);a=np.vdot(dr,p).real;b=np.vdot(h,self.adjoint(p)).real
        return dict(adjoint=float(abs(a-b)/max(1.,abs(a),abs(b))),
                    curvature_rows=self.rank,chart_anisotropy=self.conformal_error,
                    removed_zero_mode=float(abs((self.symbol*self.project(h)).mean())),
                    area=float(abs((self.rho*dr).mean())/max(1.,abs(self.rho*dr).mean())))
