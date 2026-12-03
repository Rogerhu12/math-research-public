"""One marked positive disk, a fixed 2^-38 taper, and a representation that retains its small position corrections."""
import math
import numpy as np
from scipy.interpolate import BPoly
from scipy.special import expit,ellipeinc
import r938_design_one_hairpin_receiver_with_distinct_isometric_spindle_caps as physical


def dot(A,B):return np.sum(A*B,axis=-1)


def cutoff(t):
    if t<=0:return 0.
    if t>=1:return 1.
    return expit(1/(1-t)-1/t)


def fourier(values):
    """Coefficients along the complete material angle, in the two-sided real-series convention."""
    return np.fft.rfft(values,axis=0,norm='forward')


def eval_series(cf,x,order):
    k=np.arange(len(cf));weights=np.full(len(cf),2.);weights[[0,-1]]=1
    E=np.exp(1j*x[:,None]*k)*weights
    scalar=cf.ndim==1
    C=cf[:,None] if scalar else cf
    result=np.stack([((E*(1j*k)**j)@C).real/math.factorial(j) for j in range(order+1)])
    return result[...,0] if scalar else result


def one(value,n):
    a=np.broadcast_to(value,(n,)).copy();return a


def lift(x,j):
    x=np.asarray(x);out=np.zeros((j+1,*x.shape),dtype=x.dtype);out[0]=x;return out


def mul(A,B):
    return np.stack([sum(A[k]*B[j-k] for k in range(j+1)) for j in range(len(A))])


def inv(A):
    B=np.zeros_like(A);B[0]=1/A[0]
    for j in range(1,len(A)):
        B[j]=-sum(A[k]*B[j-k] for k in range(1,j+1))/A[0]
    return B


def root(A):
    B=np.zeros_like(A);B[0]=np.sqrt(A[0])
    for j in range(1,len(A)):
        B[j]=(A[j]-sum(B[k]*B[j-k] for k in range(1,j)))/(2*B[0])
    return B


def logarithm(A):
    B=np.zeros_like(A);B[0]=np.log(A[0]);I=inv(A)
    for j in range(1,len(A)):
        B[j]=sum(k*A[k]*I[j-k] for k in range(1,j+1))/j
    return B


def exponential(A):
    B=np.zeros_like(A);B[0]=np.exp(A[0])
    for j in range(1,len(A)):
        B[j]=sum(k*A[k]*B[j-k] for k in range(1,j+1))/j
    return B


def original(cap,u,H,order):
    """Normalized angular Taylor coefficients at the true spindle rim, without differentiating its discrete samples."""
    S,h=cap.S,cap.h;a=cap.P/S;v=np.sqrt(1-a*a);n=len(u)
    E=lift(one(1.,n),order);sn=np.stack([np.sin(u+i*np.pi/2)/math.factorial(i) for i in range(order+1)])
    cs=np.stack([np.cos(u+i*np.pi/2)/math.factorial(i) for i in range(order+1)])
    z=a*sn;d2=E-mul(z,z);d=root(d2);b=root(E-h*h*mul(z,z));iz=inv(d)
    ph=logarithm(v*E+1j*a*cs).imag;az=exponential(1j*ph/h)
    ss,cc=az.imag,az.real
    Z=np.zeros_like(z);Z[0]=ellipeinc(np.arcsin(z[0]),h*h)
    Zd=mul(b,iz)
    for j in range(1,order+1):
        Z[j]=sum(Zd[j-k]*k*z[k] for k in range(1,j+1))/j
    X=S*np.stack((h*mul(d,ss),Z,h*(mul(d,cc)-E)),axis=-1);X[0,:,2]+=H
    minus=-h*mul(z,iz)
    Xz=(mul(minus,ss),Zd,mul(minus,cc));Xp=(mul(d,cc),0*E,-mul(d,ss))
    pr=mul(cs,inv(d2))
    T=np.stack([mul(v*sn,z1)+mul(pr,p1) for z1,p1 in zip(Xz,Xp,strict=True)],axis=-1)
    N=np.stack((mul(b,ss),h*z,mul(b,cc)),axis=-1)
    D=h*h*mul(d2,d2)+v*v*(1-h*h)*mul(sn,sn)
    A=S*h*mul(mul(b,mul(d,d2)),inv(D))
    B=-(1-h*h)*v*mul(mul(sn,cs),inv(D))
    return X,T,N,A,B


class Taper:
    def __init__(self,n,steps,stations,height,delta=2.**-38):
        if n%4 or steps%stations:raise ValueError('Even mirrored angular grid with nested radial stations required')
        self.n,self.H,self.delta=n,height,delta;self.cap=physical.Spindle(.35,.21,.94)
        self.u=np.arange(n)*2*np.pi/n;self.k=np.fft.rfftfreq(n,d=1/n);self.k[-1]=0
        X,T,N,A,B=original(self.cap,self.u,height,1);self.X0=X[0];self.T0=T[0];self.E0=X[1]/self.cap.P
        self.N0=N[0];self.A0=A[0];self.B0=B[0];self.p0=self.cap.P;self.v0=self.cap.v
        self.Au=A[1];self.Bu=B[1]
        self.state=np.zeros((18,n));self.times=[];self.jets=[];self.clocks=[]
        # The variables are (A-A0,B-B0,p-P,v-v0,T-T0,e-e0,N-N0)/delta and
        # (X-X0-delta*tau*T0)/delta^2. None of the tiny position differences is formed by subtraction.
        h=1/steps
        self.keep(0.)
        for i in range(steps):
            tau=i/steps;x=self.state
            a=self.rhs(tau,x);b=self.rhs(tau+h/2,x+h*a/2)
            c=self.rhs(tau+h/2,x+h*b/2);d=self.rhs(tau+h,x+h*c)
            self.state=x+h*(a+2*b+2*c+d)/6
            if (i+1)%(steps//stations)==0:self.keep((i+1)/steps)
        self.times=np.array(self.times);self.jets=np.array(self.jets);self.clocks=np.array(self.clocks)
        self.bpoly=BPoly.from_derivatives(self.times,self.jets)
        self.P=self.p0+delta*self.state[2,0];self.v=self.v0+delta*self.state[3,0]
        self.glast=self.jets[-1,0];self.tlast=self.jets[-1,1];self.blast=fourier(self.state[1])
        self.vf= self.v0+delta*self.state[3,0]

    def rhs(self,tau,s):
        dg=self.delta
        A=self.A0+dg*s[0];B=self.B0+dg*s[1];p=self.p0+dg*s[2];v=self.v0+dg*s[3]
        au,bu=np.fft.irfft(np.fft.rfft(s[:2],axis=1)*(1j*self.k),n=self.n,axis=1)
        au=self.Au+dg*au;bu=self.Bu+dg*bu
        K=(1-cutoff(tau))/self.cap.S**2;ell=1/A;m=B*ell;n=K*A+B*B*ell
        out=np.zeros_like(s)
        out[0]=(B*au-A*bu-v*A*(K*A*A+B*B-1))/p
        out[1]=(K*A*au+B*bu-v*B*(1+B*B+K*A*A))/p
        out[2]=v;out[3]=-K*p
        T=self.T0+dg*s[4:7].T;e=self.E0+dg*s[7:10].T;N=self.N0+dg*s[10:13].T
        out[4:7]=(-n[:,None]*N).T;out[7:10]=(-m[:,None]*N).T
        out[10:13]=(m[:,None]*e+n[:,None]*T).T;out[13:16]=s[4:7]
        return out

    def keep(self,tau):
        s=self.state;d=self.rhs(tau,s);self.times.append(tau)
        self.jets.append(np.stack([fourier(v.T) for v in (s[13:16],s[4:7],d[4:7])]))
        self.clocks.append([s[2,0],s[3,0]])
        if not(np.all(np.isfinite(s)) and self.A0.min()+self.delta*s[0].min()>0):
            raise ArithmeticError('Invalid tapered spindle Cauchy development')

    def boundary(self,alpha,order):
        """Actual marked boundary position and radial derivative, plus the actual shear in ruling coordinates."""
        X,T,N,A,B=original(self.cap,alpha,self.H,order+1)
        gamma=X+self.delta*T+self.delta**2*eval_series(self.glast,alpha,order+1)
        tt=T[:order+1]+self.delta*eval_series(self.tlast,alpha,order)
        beta=B[:order+1]+self.delta*eval_series(self.blast,alpha,order)
        e=np.stack([(k+1)*gamma[k+1]/self.P for k in range(order+1)])
        V=tt-np.stack([mul(beta,e[...,i]) for i in range(3)],axis=-1)
        return gamma[:order+1],V,beta
