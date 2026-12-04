"""A positive cylindrical radius on an ordered physical-height strip between the true Smyth rims."""
import numpy as np
from scipy.interpolate import CubicSpline
from r938_build_a_quarter_symmetric_radial_annulus_from_both_archived_negative_smyth_rims import periodic,dot


def const(x):
    x=np.asarray(x);z=0*x
    return (x,z,z,z,z,z)


def add(*vs):
    return tuple(sum(w[i] for w in vs) for i in range(6))


def scale(a,v):
    return tuple(a*w for w in v)


def mul(a,b):
    x,xt,xu,xtt,xtu,xuu=a;y,yt,yu,ytt,ytu,yuu=b
    return (x*y,xt*y+x*yt,xu*y+x*yu,xtt*y+2*xt*yt+x*ytt,
            xtu*y+xt*yu+xu*yt+x*ytu,xuu*y+2*xu*yu+x*yuu)


def fun(v,f,g,h):
    x,xt,xu,xtt,xtu,xuu=v;a,b,c=f(x),g(x),h(x)
    return (a,b*xt,b*xu,b*xtt+c*xt*xt,b*xtu+c*xt*xu,b*xuu+c*xu*xu)


def exp(v):return fun(v,np.exp,np.exp,np.exp)
def tanh(v):return fun(v,np.tanh,lambda x:1-np.tanh(x)**2,lambda x:-2*np.tanh(x)*(1-np.tanh(x)**2))
def powj(v,k):return fun(v,lambda x:x**k,lambda x:k*x**(k-1),lambda x:k*(k-1)*x**(k-2))
def sine(v):return fun(v,np.sin,np.cos,lambda x:-np.sin(x))
def cosine(v):return fun(v,np.cos,lambda x:-np.sin(x),lambda x:-np.cos(x))


def smooth(v):
    def P(x):return x**3*(10-15*x+6*x*x)
    def D(x):return 30*x*x*(1-x)**2
    def DD(x):return 60*x*(1-x)*(1-2*x)
    return fun(v,lambda x:P(np.clip(x,0,1)),
        lambda x:np.where((x>0)&(x<1),D(np.clip(x,0,1)),0.),
        lambda x:np.where((x>0)&(x<1),DD(np.clip(x,0,1)),0.))


def as_angle(f,u):
    a,b,c=[f(u,nu=i) for i in range(3)]
    z=0*a
    return (a,z,b,z,z,c)


class Strip:
    def __init__(self,r,eta_power,floor):
        self.r=r;self.source=r.source;self.lam=eta_power;self.floor=floor
        for n in ('xfun','tfun','afun','tau','angles','vp','ap'):
            setattr(self,n,getattr(r,n))
        so=r.source;u=so['u'];th=r.theta
        X=so['X'];T=so['F'][:,:,0];A=-so['n'][:,None]*so['F'][:,:,2]
        R=np.linalg.norm(X[:,:2],axis=1);Z=X[:,2];Rs=dot(X[:,:2],T[:,:2])/R
        Rss=(dot(T[:,:2],T[:,:2])+dot(X[:,:2],A[:,:2])-Rs**2)/R
        Zs=T[:,2];Zss=A[:,2];k=eta_power
        Y=Z/R**k;Ys=(Zs-k*Z*Rs/R)/R**k
        Yss=(Zss-2*k*Zs*Rs/R-k*Z*Rss/R+k*(k+1)*Z*(Rs/R)**2)/R**k
        self.Y=periodic(th,Y);width=self.Y(th)+self.Y(th+np.pi/2)
        du=r.vp(u);ddu=r.ap(u)
        tx=(self.Y(th,1)*du-Ys)/width
        txx=(self.Y(th,2)*du**2+self.Y(th,1)*ddu-Yss
             -2*(self.Y(th,1)+self.Y(th+np.pi/2,1))*du*tx)/width
        if min(tx)<=0 or min(R)<=floor:raise ValueError('This height and radius do not form an oriented rim chart')
        self.vz=periodic(u,tx);self.az=periodic(u,txx)
        self.i0=periodic(th,tx)
        self.i1=periodic(th,txx-2*self.i0(th,1)*du)
        f=np.log(R-floor);fs=Rs/(R-floor);fss=Rss/(R-floor)-fs**2
        self.f=periodic(th,f)
        self.b=periodic(th,(fs-self.f(th,1)*du)/tx)
        self.c=periodic(th,(fss-self.f(th,2)*du**2-self.f(th,1)*ddu-
              2*self.b(th,1)*tx*du-self.b(th)*txx)/tx**2)
        self.diagnostics=dict(power=k,floor=floor,min_rate=float(min(tx)),max_rate=float(max(tx)),
          peak_f1=float(max(abs(self.b(th)))),peak_f2=float(max(abs(self.c(th)))),min_gap=float(min(width)))

    def cartesian(self,time,angle,par):
        # Equal-weight tensor axes and arbitrary scattered pairs use the same jets.
        v,w=np.broadcast_arrays(time,angle);z=0.*v;one=z+1
        t=(v,one,z,z,z,z);u=(w,z,one,z,z,z)
        rev=add(const(1.),scale(-1,t));W=smooth(t);Wc=add(const(1.),scale(-1,W))
        ll,delay,b00,b02,b12,b04,b14,b22=par
        gamma=np.exp(ll)
        logR=add(mul(Wc,as_angle(self.f,w)),mul(W,as_angle(self.f,w+np.pi/2)))
        for phi,x in [(w,t),(w+np.pi/2,rev)]:
            raw=add(mul(as_angle(self.b,phi),x),scale(.5,mul(as_angle(self.c,phi),mul(x,x))))
            win=add(const(1.),scale(-1,smooth(scale(1/delay,x))))
            logR=add(logR,scale(gamma,mul(win,tanh(scale(1/gamma,raw)))))
        # Each control has a third-order zero at the true rims and the registered Q parity.
        s=scale(np.pi,t);ch=sine(s);env=mul(mul(ch,ch),ch)
        c2=cosine(scale(2,u));c4=cosine(scale(4,u));rad=cosine(s)
        C=add(const(b00),scale(b02,cosine(scale(2,s))),scale(b12,mul(rad,c2)),
              scale(b04,c4),scale(b14,mul(cosine(scale(2,s)),c4)),scale(b22,mul(cosine(scale(3,s)),c2)))
        logR=add(logR,mul(env,C))
        R=add(const(self.floor),exp(logR))
        Y=add(mul(rev,as_angle(self.Y,w)),scale(-1,mul(t,as_angle(self.Y,w+np.pi/2))))
        Z=mul(powj(R,self.lam),Y) if self.lam!=0 else Y
        xyz=[mul(R,cosine(u)),mul(R,sine(u)),Z]
        return [np.stack([a[i] for a in xyz],axis=-1) for i in range(6)]

    def geometry(self,t,n,par):
        phi=2*np.pi*np.arange(n)/n
        X,T,U,XX,XU,UU=self.cartesian(t[:,None],phi[None,:],par)
        aa=dot(T,T);bb=dot(T,U);cc=dot(U,U)
        nrm=np.cross(T,U);area=np.linalg.norm(nrm,axis=2)
        N=nrm/area[:,:,None];a=-dot(N,XX);b=-dot(N,XU);c=-dot(N,UU);det=area**2
        tr=(a*cc+c*aa-2*b*bb)/det;K=(a*c-b*b)/det
        kap=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*K)))/2
        G=[]
        for V in [XX,XU,UU]:
            l,m=dot(V,T),dot(V,U);G.extend([(l*cc-bb*m)/det,(aa*m-bb*l)/det])
        return dict(X=X,N=N,Xx=T,Xu=U,XX=XX,XU=XU,UU=UU,A=aa,B=bb,C=cc,G=np.stack(G,axis=-1),
          K=K,kap=kap,support=dot(X,N),min_radius=float(np.min(np.linalg.norm(X[:,:,:2],axis=-1))),
          min_area=float(area.min()),min_k=float(1/np.linalg.norm(X,axis=2).max()))
