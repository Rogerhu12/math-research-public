"""New analytic Smyth disks and a short negative-curvature Cauchy collar."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def step(q):
    q = np.clip(q, 0., 1.)
    return q**3*(10.+q*(-15.+6.*q))


def skew(v):
    m = np.zeros(v.shape[:-1]+(3,3))
    m[...,0,1],m[...,0,2],m[...,1,0] = -v[...,2],v[...,1],v[...,2]
    m[...,1,2],m[...,2,0],m[...,2,1] = -v[...,0],-v[...,1],v[...,0]
    return m


def rotations(v):
    a = np.linalg.norm(v,axis=-1)
    m = skew(v)
    return (np.eye(3)+np.sinc(a/np.pi)[...,None,None]*m+
            (.5*np.sinc(a/(2*np.pi))**2)[...,None,None]*(m@m))


def du(f,k=1):
    n = f.shape[0]
    modes = np.fft.rfftfreq(n)*n
    c = np.fft.rfft(f,axis=0)
    z = (1j*modes)**k
    if n%2==0 and k%2: z[-1]=0
    return np.fft.irfft(c*z.reshape((-1,)+(1,)*(f.ndim-1)),n=n,axis=0)


def march(F,X,n,m,length):
    v=length*np.stack((-m,n,np.zeros_like(n)),axis=-1)
    mid=F@rotations(.5*v)
    return F@rotations(v),X+length*mid[...,0]


class Donor:
    """Raw field sampled in the same polar label. dN=dX S, F=[T,e,N]."""
    def __init__(self,nu,rad,collar_steps,width):
        self.u=2*np.pi*np.arange(nu)/nu
        self.width=width
        W=.001
        h=.99
        q0=1.e-7
        def rhs(q,Y):
            w,dw,a=Y
            return [dw,-dw/q-np.sinh(w),np.exp(w/2)/(2*h)]
        sol=solve_ivp(rhs,(q0,2.1),
                      [W-q0*q0*np.sinh(W)/4,-q0*np.sinh(W)/2,q0*np.exp(W/2)/(2*h)],
                      rtol=2e-13,atol=3e-15,dense_output=True,method="DOP853",max_step=.05)
        if not sol.success: raise RuntimeError(sol.message)
        qe=brentq(lambda q:sol.sol(q)[2]-1.,1.8,2.1,xtol=5e-15)
        self.qe=float(qe)
        self.qrad=np.linspace(0.,qe,rad+1)
        self.arad=np.r_[0.,sol.sol(self.qrad[1:])[2]]
        c,s=np.cos(self.u),np.sin(self.u)
        Z=np.zeros(nu)
        T=np.stack((c,s,Z),axis=-1); e=np.stack((-s,c,Z),axis=-1)
        F=np.stack((T,e,np.cross(T,e)),axis=-1)
        X=np.zeros((nu,3)); X[:,2]=1.02
        self.cloud_X=[X[:1].copy()];self.cloud_N=[F[:1,:,2].copy()]
        az=np.arange(0,nu,max(1,nu//96))
        def entries(w):
            d=np.exp(-w)
            return (h*(1+d*np.cos(2*self.u)),-h*d*np.sin(2*self.u),h*(1-d*np.cos(2*self.u)))
        for i,(a,b) in enumerate(zip(self.qrad[:-1],self.qrad[1:])):
            w=sol.sol((a+b)/2)[0]
            n,m,_=entries(w)
            F,X=march(F,X,n,m,self.arad[i+1]-self.arad[i])
            if (i+1)%max(1,rad//16)==0 or i+2==len(self.qrad):
                self.cloud_X.append(X[az].copy());self.cloud_N.append(F[az,:,2].copy())
        we,wq,_=sol.sol(qe)
        P=qe*np.exp(we/2)/(2*h)
        v=1+qe*wq/2
        n,m,ell=entries(we)
        Kpos=h*h*(-np.expm1(-2*we))
        Kneg=-np.min(ell)/4
        def K(x):
            return Kpos+(Kneg-Kpos)*step((x-.25)/.25)
        # The numerical taper uses the value Kpos on its first quarter.
        # K, P and its first two traces match at a=1; a short segment of
        # analytic Smyth continuation is not assumed for this finite clock.
        def c_rhs(x,S):
            ell,m,P,v=S
            n=(K(x)+m*m)/ell
            return (width*(du(m)+v*(n-ell))/P,
                    width*(du(n)-2*v*m)/P,width*v,-width*K(x)*P)
        def add(A,D,fact):
            return tuple(a+fact*b for a,b in zip(A,D))
        d=1/collar_steps; init=(ell.copy(),m.copy(),P,v)
        S=init
        for i in range(collar_steps):
            x=i*d; k1=c_rhs(x,S)
            T=add(S,k1,d/2);k2=c_rhs(x+d/2,T)
            U=add(S,k2,d/2);k3=c_rhs(x+d/2,U)
            E=add(S,k3,d);k4=c_rhs(x+d,E)
            em,mm,_,_=U
            F,X=march(F,X,(K(x+d/2)+mm*mm)/em,mm,d*width)
            S=tuple(a+d*(a1+2*a2+2*a3+a4)/6 for a,a1,a2,a3,a4 in zip(S,k1,k2,k3,k4))
        self.ell,self.m,self.P,self.v=S
        self.K=float(Kneg); self.n=(Kneg+self.m**2)/self.ell
        self.X,self.F=X,F
        self.cloud_X.append(X[az].copy());self.cloud_N.append(F[az,:,2].copy())
        self.cloud_X=np.concatenate(self.cloud_X);self.cloud_N=np.concatenate(self.cloud_N)
        self.diagnosis=dict(nu=nu,rad=rad,width=width,Kpos=float(Kpos),Kneg=self.K,
                            P=float(self.P),v=float(self.v),min_ell=float(min(self.ell)),
                            max_shape=float(np.max((abs(self.ell+self.n)+
                                  np.sqrt((self.ell-self.n)**2+4*self.m**2))/2)),
                            rim_angular=float(np.max(np.linalg.norm(du(X)-self.P*F[:,:,1],axis=-1))),
                            core_rim_frame=float(np.max(abs(F.transpose(0,2,1)@F-np.eye(3)))))

    def coefficients(self,field,modes,part):
        c=np.fft.rfft(field,axis=0)/len(field)
        ids=2*np.arange(modes+1)
        if ids[-1]>=len(c)-1: raise ValueError("full positive harmonic must precede Nyquist")
        y=(2*c[ids].real if part=="cos" else -2*c[ids].imag)
        y[0]*=.5
        return y

    def sample(self,values,u,der=0):
        # Evaluate every retained real mode of the periodic source, with
        # a single Nyquist cosine. Never interpret an array index as angle.
        n=len(values); c=np.fft.rfft(values,axis=0)/n
        ids=np.arange(len(c)); phase=np.exp(1j*np.outer(np.asarray(u),ids))
        phase*=((1j*ids)**der)[None,:];phase[:,0]*=.5;phase[:,-1]*=.5
        return (2*(phase@c.reshape(len(c),-1)).real).reshape((len(u),)+values.shape[1:])
