"""Regular spherical Dirichlet disk using real Fourier products before radial division."""
import numpy as np
from numpy.polynomial import Chebyshev,Polynomial
from scipy.linalg import solve
class PolarDisk:
    def __init__(self,P,R,K=4,nr=8,angular=None):
        self.P=P;self.R=R;self.K=K;self.nr=nr;self.a=P*P/4
        self.ell=R*(1+self.a);self.d=P/self.ell;nq=angular or max(48,12*K+5)
        self.theta=np.arange(nq)*2*np.pi/nq;self.cos=np.cos(2*np.arange(K+1)[:,None]*self.theta)
        self.proj=self.cos.copy()/nq;self.proj[1:]*=2.;self.t=(1-np.cos(np.pi*(np.arange(nr)+.5)/nr))/2
        U=Polynomial([0,1]);self.edge=[(k,U**k) for k in range(1,K+1)]
        self.basis=[(k,U**k*(1-U)*Chebyshev.basis(j,domain=[0,1]).convert(kind=Polynomial)) for k in range(K+1) for j in range(nr)]
        n=K+1;self.cc=np.zeros((n,n,n));self.ss=np.zeros_like(self.cc)
        for i in range(n):
            for j in range(n):
                self.cc[abs(i-j),i,j]+=.5;self.ss[abs(i-j),i,j]+=.5
                if i+j<n:
                    self.cc[i+j,i,j]+=.5;self.ss[i+j,i,j]-=.5
        self.low=self.packets(self.t);self.end=self.packets(np.ones(1))
    def packets(self,t):
        n=self.K+1;x=np.sqrt(t);w=-2*self.a*t/(1+self.a*t);lam=self.ell/(1+self.a*t)
        b=np.zeros((5,len(t),n));b[0,:,0]=b[2,:,0]=(1-self.a*t)/(1+self.a*t)*self.d*lam**2
        b[3,:,0]=self.d*lam**2*x
        one=Chebyshev([1],domain=[0,1]);endfactor=Chebyshev([.5,-.5],domain=[0,1])
        active=[(i,endfactor*Chebyshev.basis(j,domain=[0,1])) for i in range(n) for j in range(self.nr)]
        def pack(pairs):
            vals=np.zeros((5,len(t),n,len(pairs)))
            for idx,(k,Q) in enumerate(pairs):
                m=2*k;a=Q(t);ap=Q.deriv()(t);app=Q.deriv(2)(t)
                first=k*a+t*ap;second=k*(k-1)*a+2*k*t*ap+t*t*app;fac=t**(k-1)
                vals[:,:,k,idx]=np.array([(2-2*w)*first+4*second,m*((1+w)*a-2*first),(2+2*w)*first-m*m*a,2*x*first,-m*x*a])*fac
            return vals
        return b,pack(active),pack([(i,one) for i in range(1,n)]),lam
    def solve(self,height,start=None,jacobian=False):
        T,A,E,l=self.low;fixed=T+E@height;u=np.zeros(A.shape[-1]) if start is None else start.copy()
        K0=self.d**2;weight=self.t[:,None]**np.maximum(0,np.arange(self.K+1)-1)[None,:]
        def mul(t,a,b):
            return np.einsum('kij,ni,nj->nk',t,a,b,optimize=True)
        def lin(t,a,b):
            return np.einsum('kij,ni,njm->nkm',t,a,b,optimize=True)
        def field(u,diff=False,variations=A):
            a,b,c,g,h=fixed+A@u;cc=self.cc;ss=self.ss;la=K0*l[:,None]**2
            f=mul(cc,a,c)-mul(ss,b,b)+la*(mul(cc,g,g)+mul(ss,h,h));f[:,0]-=K0*l**4
            f=(f/weight).ravel()
            if not diff:return f
            V=variations;jac=lin(cc,a,V[2])+lin(cc,c,V[0])-2*lin(ss,b,V[1])+2*la[:,:,None]*(lin(cc,g,V[3])+lin(ss,h,V[4]))
            return f,(jac/weight[:,:,None]).reshape(len(f),-1)
        for _ in range(18):
            f,J=field(u,True)
            if max(abs(f))<4e-15:break
            delta=solve(J,-f);step=1.;old=np.linalg.norm(f)
            while step>=1/4096 and np.linalg.norm(field(u+step*delta))>=old:step/=2
            if step<1/4096:break
            u+=step*delta
        final_residual=float(max(abs(field(u))))
        if jacobian:
            _,Ju=field(u,True);_,Je=field(u,True,E);du=solve(Ju,-Je)
        b,A,E,l=self.end;v=(b+A@u+E@height)[:,0];s=np.sin(2*np.arange(self.K+1)[:,None]*self.theta)
        a,c,g=v[[0,2,3]]@self.cos;b,h=v[[1,4]]@s
        nz=np.sqrt(1-(g*g+h*h)/l[0]**2);M=-b/(l[0]*nz);N=c/nz
        result=dict(u=u,residual=final_residual,M=2*s[1:]@M/len(nz),N=self.proj@N,min_nz=nz.min(),slope=(1-self.a)/(1+self.a),rr=-self.d**2*self.R)
        if jacobian:
            V=(E+A@du)[:,0];db=s.T@V[1];dc=self.cos.T@V[2];dg=self.cos.T@V[3];dh=s.T@V[4]
            dnz=-(g[:,None]*dg+h[:,None]*dh)/(l[0]**2*nz[:,None]);dM=(-db/l[0]-M[:,None]*dnz)/nz[:,None];dN=(dc-N[:,None]*dnz)/nz[:,None]
            result.update(du=du,dM=2*s[1:]@dM/len(nz),dN=self.proj@dN)
        return result
