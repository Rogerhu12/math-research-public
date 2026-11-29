"""One frozen two-chart annulus. All six Cartesian jets differentiate the same position."""
import hashlib
import numpy as np
from scipy.interpolate import BSpline,PPoly

TAU=2*np.pi
A=1.0
B=1.90
LOG=np.log(B/A)
GATE=np.sqrt(A*B)
FAMILIES={
    "flux-gate":dict(theta=.148,ramp=.22,warp=.15,incidence=1.4,curvature=.045),
    "balanced-disk":dict(theta=.155,ramp=.27,warp=-.21,incidence=1.0,curvature=.062),
    "normal-budget":dict(theta=.163,ramp=.33,warp=.26,incidence=1.2,curvature=.095),
}
LEVELS=((5,6),(7,10),(9,15),(12,21))
# Twice-integrated continuous curvature on the first half, reflected at its crest.
ARCH_HEIGHT=.130
ARCH_T=np.array([0.,.010,.240,.260,.490,.5])
ARCH_CURV=np.array([0.,1.,1.,-1.,-1.,0.])
_ARCH=PPoly(np.stack((np.diff(ARCH_CURV)/np.diff(ARCH_T),ARCH_CURV[:-1])),ARCH_T,extrapolate=False)
_ARCH_V=_ARCH.antiderivative()
_ARCH_H=_ARCH_V.antiderivative()
_ARCH_SCALE=ARCH_HEIGHT/float(_ARCH_H(.5))


def arch(r):
    t=np.clip((np.asarray(r)-A)/(B-A),0.,1.);u=np.minimum(t,1-t)
    h=_ARCH_SCALE*_ARCH_H(u)
    v=_ARCH_SCALE*np.where(t<.5,1.,-1.)*_ARCH_V(u)/(B-A)
    a=_ARCH_SCALE*_ARCH(u)/(B-A)**2
    v=np.where((t==.5)|(t==0)|(t==1),0.,v)
    return h,v,a


def physical_breaks():
    return A+(B-A)*np.unique(np.r_[ARCH_T,1-ARCH_T])


def end_chord(theta):
    return float(np.sqrt((B-A)**2+4*A*B*np.sin(theta/2)**2))


ORDER=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def rot_y(a):
    c=np.cos(a);s=np.sin(a)
    return np.array([[c,0.,-s],[0.,1.,0.],[s,0.,c]])


def rot_z(a):
    c=np.cos(a);s=np.sin(a)
    return np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])


def ramp(x,d):
    """Integral of a clipped cubic speed, plus its first two derivatives."""
    x=np.asarray(x,float)
    u=np.clip(x/d,0.,1.)
    h=u*u*(3.-2.*u)
    dh=6.*u*(1.-u)/d
    integ=d*(u**3-.5*u**4)+np.maximum(x-d,0.)
    return integ,h,dh


def clock(r,d):
    x=np.clip(np.log(r/A)/LOG,0.,1.)
    y=np.minimum(x,1-x)
    integral,h,dh=ramp(y,d)
    sign=np.where(x<.5,1.,-1.)
    value=np.where(x<.5,1-integral/(1-d),integral/(1-d))
    fx=-h/(1-d)
    fxx=-sign*dh/(1-d)
    return value,fx/(r*LOG),(fxx/LOG**2-fx/LOG)/r**2


def seed(r,q,spec):
    r=np.asarray(r,float).reshape(-1,1)
    q=np.asarray(q,float).reshape(1,-1)
    a,ar,arr=clock(r,spec["ramp"])
    a=a*spec["theta"];ar=ar*spec["theta"];arr=arr*spec["theta"]
    c=np.cos(a);s=np.sin(a);v=np.cos(q);w=np.sin(q)
    stack=lambda x,y,z:np.stack(np.broadcast_arrays(x,y,z),axis=-1)
    e=stack(c*v,w,s*v);ep=stack(-c*w,v,-s*w)
    n=stack(-s,0*r,c);erot=stack(c,0*r,s)
    e1=ar[...,None]*v[...,None]*n
    ep1=-ar[...,None]*w[...,None]*n
    e2=arr[...,None]*v[...,None]*n-ar[...,None]**2*v[...,None]*erot
    H,V,K=arch(r);axis=rot_y(spec["theta"]/2)[:,2]
    return np.stack((r[...,None]*e+H[...,None]*axis,e+r[...,None]*e1+V[...,None]*axis,r[...,None]*ep,
                     2*e1+r[...,None]*e2+K[...,None]*axis,ep+r[...,None]*ep1,-r[...,None]*e),axis=-2)


class Dictionary:
    def __init__(self,family,nrad,modes):
        self.family=family;self.spec=FAMILIES[family];self.nrad=int(nrad);self.modes=int(modes)
        # Multiplicity three at the real gate makes the quintic C2 there.
        knots=np.unique(np.r_[np.linspace(0.,1.,self.nrad+1),.5])
        self.knots=np.sort(np.r_[np.zeros(5),knots,np.ones(5),.5,.5])
        count=len(self.knots)-6
        self.keep=np.arange(3,count-3)
        self.spline=BSpline(self.knots,np.eye(count)[:,self.keep],5,extrapolate=False)
        self.left=self.knots[self.keep+6]<=.5
        self.freq=np.arange(self.modes+1)
        # Tangential sine zero has no coefficient.
        self.active=np.ones((len(self.keep),3,self.modes+1),bool)
        self.active[:,1,0]=False
        self.nshape=int(self.active.sum())
        self.sz=self.nshape+len(self.keep)
        self.theta=float(self.spec["theta"])

    def split(self,z):
        z=np.asarray(z,dtype=float)
        a=np.zeros(self.active.shape)
        a[self.active]=z[:self.nshape]
        return a,z[self.nshape:]

    def pack(self,a,b):
        return np.r_[a[self.active],b]

    def radial(self,r):
        r=np.asarray(r,dtype=float)
        x=np.clip(np.log(r/A)/LOG,0.,1.)
        g=self.spline(x);gx=self.spline(x,1);gxx=self.spline(x,2)
        return g,gx/(r*LOG)[:,None],(gxx/LOG**2-gx/LOG)/r[:,None]**2

    def angles(self,q,left):
        q=np.asarray(q,float)
        w=self.spec["warp"];u=q+w*np.sin(2*q)/2
        du=1+w*np.cos(2*q);ddu=-2*w*np.sin(2*q)
        k=self.freq[None,:];argument=u[:,None]*k
        c=np.cos(argument);s=np.sin(argument)
        cp=-s*k*du[:,None];sp=c*k*du[:,None]
        cpp=-c*(k*du[:,None])**2-s*k*ddu[:,None]
        spp=-s*(k*du[:,None])**2+c*k*ddu[:,None]
        er=np.column_stack((np.cos(q),np.sin(q),0*q))
        ep=np.column_stack((-np.sin(q),np.cos(q),0*q))
        ez=np.column_stack((0*q,0*q,np.ones_like(q)))
        zero=0*ez
        frames=((er,ep,-er,c,cp,cpp),(ep,-er,-ep,s,sp,spp),(ez,zero,zero,c,cp,cpp))
        out=[[] for _ in range(3)]
        for v,v1,v2,t,t1,t2 in frames:
            out[0].append(v[:,None]*t[...,None])
            out[1].append(v1[:,None]*t[...,None]+v[:,None]*t1[...,None])
            out[2].append(v2[:,None]*t[...,None]+2*v1[:,None]*t1[...,None]+v[:,None]*t2[...,None])
        turn=rot_y(self.theta if left else 0.)
        return [np.stack(part,axis=1)@turn.T for part in out]

    def profile(self,r,z):
        if hasattr(self,"frozen_metric"):
            donor,point=self.frozen_metric
            return donor.profile(np.asarray(r),point)
        _,w=self.split(z);b,br=self.radial(r)[:2]
        _,a1,a2=clock(r,self.spec["ramp"]);th=self.theta
        f=-r*th*a1/np.sqrt(2);fp=-th*(a1+r*a2)/np.sqrt(2)
        _,v0,a0=arch(r)
        amp=np.hypot(f,v0)
        fp=np.divide(f*fp+v0*a0,amp,out=np.zeros_like(amp),where=amp>0.)
        f=amp
        v=b@w
        if np.max(np.abs(v),initial=0.)>35:raise ValueError("radial log-slope outside finite representation")
        ev=np.exp(v);p=f*ev;pr=ev*(fp+f*(br@w))
        return p,pr,1+p*p

    def tile(self,r,q):
        return Tile(self,r,q)

    def lift(self,z,new):
        """Least-squares radial projection of one already trained physical word, including the axial metric."""
        if new.family!=self.family:raise ValueError("cannot transfer an incumbent across physical families")
        x=np.unique(np.r_[np.linspace(0,1,6*(new.nrad+self.nrad)+1),.5])
        r=A*np.exp(LOG*x);_,rate=self.split(z)
        prev=self.radial(r)[0];cur=new.radial(r)[0]
        # Anchor both constant axes when a support crosses the cut after refinement.
        # Project actual Cartesian words on tensor samples, using the new physical dictionary.
        from scipy.sparse.linalg import LinearOperator,lsmr
        q=np.arange(2*(new.modes+self.modes)+5)*TAU/(2*(new.modes+self.modes)+5)
        t1=self.tile(r,q);t2=new.tile(r,q);target=t1.linear(z,(0,))[:,: ,0].ravel()
        def mat(v):
            return t2.linear(np.r_[v,np.zeros(len(new.keep))],(0,)).ravel()
        def adj(y):
            f=np.asarray(y).reshape(len(r),len(q),1,3)
            return t2.adjoint(f,(0,))[:new.nshape]
        op=LinearOperator((len(target),new.nshape),matvec=mat,rmatvec=adj,dtype=float)
        v=lsmr(op,target,atol=1e-9,btol=1e-9,maxiter=120)[0]
        rr=np.linalg.lstsq(cur,prev@rate,rcond=1e-12)[0]
        return np.r_[v,rr]


class Tile:
    def __init__(self,d,r,q):
        self.d=d;self.r=np.asarray(r,float).ravel();self.q=np.asarray(q,float).ravel()
        self.rad=d.radial(self.r)
        self.groups=[(ix,d.angles(self.q,left)) for left in (True,False)
                     if len(ix:=np.flatnonzero(d.left==left))]
        self.base=seed(self.r,self.q,d.spec)

    def linear(self,z,which=range(6)):
        word,_=self.d.split(z)
        out=np.zeros((len(self.r),len(self.q),len(which),3))
        for ix,ang in self.groups:
            for k,j in enumerate(which):
                dr,dq=ORDER[j];m=np.einsum("ri,iak->rak",self.rad[dr][:,ix],word[ix],optimize=True)
                out[:,:,k]+=np.einsum("rak,sakv->rsv",m,ang[dq],optimize=True)
        return out

    def adjoint(self,w,which=range(6)):
        raw=np.zeros(self.d.active.shape)
        for ix,ang in self.groups:
            for k,j in enumerate(which):
                dr,dq=ORDER[j];m=np.einsum("rsv,sakv->rak",w[:,:,k],ang[dq],optimize=True)
                raw[ix]+=np.einsum("ri,rak->iak",self.rad[dr][:,ix],m,optimize=True)
        return self.d.pack(raw,np.zeros(len(self.d.keep)))

    def jets(self,z):
        return self.base+self.linear(z)

    def profile(self,z):
        return self.d.profile(self.r,z)

    def phase_jets(self,z,alpha):
        q=self.q-alpha
        return self.d.tile(self.r,q).jets(z)@rot_z(alpha).T


def coefficient_hash(z):
    return hashlib.sha256(np.asarray(z,dtype="<f8").tobytes()).hexdigest()
