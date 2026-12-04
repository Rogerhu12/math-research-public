"""The actual radial surface between two archived, quarter-swapped polar rims."""
import numpy as np
from scipy.interpolate import CubicSpline


def periodic(u,values):
    return CubicSpline(np.r_[u,u[0]+2*np.pi],np.concatenate([values,values[:1]]),
                       axis=0,bc_type="periodic",extrapolate="periodic")


def dot(a,b):
    return np.einsum("...i,...i->...",a,b)


class Rim:
    def __init__(self,source,nu):
        self.source=source
        u=source["u"]; X=source["X"]; T=source["F"][:,:,0]; N=source["F"][:,:,2]
        A=-source["n"][:,None]*N
        theta=np.unwrap(np.arctan2(X[:,1],X[:,0])); self.theta=theta
        th_s=np.cross(X[:,:2],T[:,:2])/dot(X[:,:2],X[:,:2])
        r=np.linalg.norm(X[:,:2],axis=-1)
        rs=dot(X[:,:2],T[:,:2])/r
        rss=(dot(T[:,:2],T[:,:2])+dot(X[:,:2],A[:,:2])-rs**2)/r
        th_ss=np.cross(X[:,:2],A[:,:2])/r**2-2*th_s*rs/r
        R=np.linalg.norm(X,axis=-1)
        Rs=dot(X,T)/R
        Rss=(dot(T,T)+dot(X,A)-Rs**2)/R
        beta=np.arctan2(X[:,2],r)
        bs=(r*T[:,2]-X[:,2]*rs)/R**2
        bss=(r*A[:,2]-X[:,2]*rss)/R**2-2*Rs*bs/R
        if min(np.diff(theta))<=0 or theta[-1]>=theta[0]+2*np.pi:
            raise ValueError("the hard azimuth is not monotone")
        self.b=periodic(theta,beta)
        gap=self.b(theta)+self.b(theta+np.pi/2)
        gap1=self.b(theta,1)+self.b(theta+np.pi/2,1)
        self.tau=periodic(u,theta-u)
        s1=(self.b(theta,1)*th_s-bs)/gap
        s2=(self.b(theta,2)*th_s**2+self.b(theta,1)*th_ss-bss-2*gap1*th_s*s1)/gap
        if min(s1)<=0: raise ValueError("hard outgoing rays do not enter this chart")
        k=1/R;ks=-Rs/R**2;kss=2*Rs**2/R**3-Rss/R**2
        k0=periodic(theta,k)
        k1=periodic(theta,(ks-k0(theta,1)*th_s)/s1)
        k2=periodic(theta,(kss-k0(theta,2)*th_s**2-2*k1(theta,1)*s1*th_s-
                    k0(theta,1)*th_ss-k1(theta)*s2)/s1**2)
        self.nu=nu; self.ph=2*np.pi*np.arange(nu)/nu
        self.ends=np.stack([f(self.ph) for f in (k0,k1,k2)])
        self.vz=periodic(u,s1); self.vp=periodic(u,th_s)
        self.az=periodic(u,s2); self.ap=periodic(u,th_ss)
        self.tfun=periodic(u,T); self.xfun=periodic(u,X); self.afun=periodic(u,A)
        self.diag=dict(min_inward_speed=float(min(s1)),max_inward_speed=float(max(s1)),
                       min_rim_gap=float(min(gap)),max_rim_gap=float(max(gap)),
                       k_jets=np.max(abs(self.ends),axis=1).tolist(),
                       origin_support=float(min(dot(X,N))))

    def angles(self,u): return u+self.tau(u)


def tap(t,width):
    q=np.clip(t/width,0,1); inside=(t<width)
    return (1-(q**3*(10+q*(-15+6*q))),
            np.where(inside,-30*q**2*(1-q)**2/width,0.),
            np.where(inside,-60*q*(1-q)*(1-2*q)/width**2,0.))


class Surface:
    def __init__(self,rim,degree,angular,width=.78,damping=.9):
        self.rim=rim; self.width=width; self.damping=damping
        self.basis=[(j,k) for j in range(degree+1) for k in range(0,angular+1,2)
                    if (j-k//2)%2==0]
        self.n=len(self.basis)+1
        self.ends=np.fft.rfft(rim.ends,axis=1)/rim.nu
        self.freq=np.arange(self.ends.shape[1])
        # Symmetrize only numerical roundoff in the registered half-turn.
        self.ends[:,1::2]=0.
        self.ends[:,-1]*=.5

    def top(self,x,j,center):
        k=self.freq[None,:];t=x[:,None]
        l=self.damping*k
        a=self.ends[0].copy();a[0]-=center
        b=self.ends[1]+l[0]*a; c=.5*(self.ends[2]+2*l[0]*self.ends[1]+l[0]**2*a)
        H=a+b*t+c*t*t; H1=b+2*c*t; H2=2*c
        w,w1,w2=[v[:,None] for v in tap(x,self.width)]
        E=np.exp(-l*t)
        if j==0: return w*H*E
        if j==1: return (w1*H+w*(H1-l*H))*E
        return (w2*H+2*w1*(H1-l*H)+w*(H2-2*l*H1+l*l*H))*E

    def coeff(self,x,z,j):
        c=self.top(x,j,z[0])+(-1)**j*self.top(1.-x,j,z[0])*np.exp(.5j*np.pi*self.freq)[None,:]
        if j==0:c[:,0]+=z[0]
        for (a,k),val in zip(self.basis,z[1:]):
            # sin(pi*x)^3 cos(a*pi*x) is C2-clamped and has the
            # required quarter/reflection parity.
            f=np.zeros_like(x)
            for scale,l in [(3/8,1+a),(3/8,1-a),(-1/8,3+a),(-1/8,3-a)]:
                f+=scale*(np.pi*l)**j*np.sin(np.pi*l*x+j*np.pi/2)
            c[:,k]+=val*f*(.5 if k else 1.)
        return c

    def spec(self,c,n,der):
        # Alias the full spectrum onto the physical evaluation grid.
        # Derivatives are applied first, even when n is much smaller.
        f=c*(1j*self.freq[None,:])**der
        g=np.zeros((len(c),n),complex)
        for start in range(0,len(self.freq),n):
            end=min(start+n,len(self.freq))
            g[:,:end-start]+=f[:,start:end]
        g*=n
        val=2*np.fft.ifft(g,axis=1).real-f[:,0].real[:,None]
        return val

    def geometry(self,x,n,z):
        ph=np.arange(n)*2*np.pi/n; r=self.rim
        c0=self.coeff(x,z,0);c1=self.coeff(x,z,1);c2=self.coeff(x,z,2)
        k=self.spec(c0,n,0); kx=self.spec(c1,n,0);ku=self.spec(c0,n,1)
        kxx=self.spec(c2,n,0);kxu=self.spec(c1,n,1);kuu=self.spec(c0,n,2)
        rawmin=float(np.min(k));k=np.maximum(k,.16)
        g0=r.b(ph);g1=r.b(ph+np.pi/2)
        bx=-g0-g1; bu=r.b(ph,1)[None,:]+x[:,None]*(-r.b(ph,1)-r.b(ph+np.pi/2,1))[None,:]
        bxu=-r.b(ph,1)-r.b(ph+np.pi/2,1)
        buu=r.b(ph,2)[None,:]+x[:,None]*(-r.b(ph,2)-r.b(ph+np.pi/2,2))[None,:]
        b=g0[None,:]+x[:,None]*bx
        H=np.stack((np.cos(ph),np.sin(ph),np.zeros(n)),axis=-1)[None,:,:]
        E=np.stack((-np.sin(ph),np.cos(ph),np.zeros(n)),axis=-1)[None,:,:]
        ez=np.array([0.,0.,1.]); co=np.cos(b)[:,:,None];si=np.sin(b)[:,:,None]
        w=co*H+si*ez; wb=-si*H+co*ez
        bx=bx[None,:,None]; bu=bu[:,:,None]
        wx=bx*wb; wu=co*E+bu*wb
        wxx=-bx**2*w; wxu=bxu[None,:,None]*wb-bx*si*E-bx*bu*w
        wuu= -co*H-2*bu*si*E-bu**2*w+buu[:,:,None]*wb
        K0=k[:,:,None]; vx=kx[:,:,None]/K0;vu=ku[:,:,None]/K0
        X=w/K0;Xx=(wx-vx*w)/K0;Xu=(wu-vu*w)/K0
        XX=(wxx-2*vx*wx+(2*vx**2-kxx[:,:,None]/K0)*w)/K0
        XU=(wxu-vx*wu-vu*wx+(2*vx*vu-kxu[:,:,None]/K0)*w)/K0
        UU=(wuu-2*vu*wu+(2*vu**2-kuu[:,:,None]/K0)*w)/K0
        A=dot(Xx,Xx);B=dot(Xx,Xu);C=dot(Xu,Xu)
        N=np.cross(Xx,Xu);area=np.linalg.norm(N,axis=-1);N=N/area[:,:,None]
        det=area**2
        nxx=-dot(N,XX);nxu=-dot(N,XU);nuu=-dot(N,UU)
        gauss=(nxx*nuu-nxu**2)/det
        tr=(C*nxx-2*B*nxu+A*nuu)/det
        kap=(abs(tr)+np.sqrt(np.maximum(0,tr**2-4*gauss)))/2
        G=[]
        for Y in [XX,XU,UU]:
            a,b=dot(Y,Xx),dot(Y,Xu)
            G.extend([(C*a-B*b)/det,(A*b-B*a)/det])
        return dict(X=X,N=N,Xx=Xx,Xu=Xu,XX=XX,XU=XU,UU=UU,A=A,B=B,C=C,
                    G=np.stack(G,axis=-1),K=gauss,kap=kap,support=dot(N,X),min_k=rawmin)
